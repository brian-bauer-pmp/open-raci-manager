"""Cycle-2 DB-boundary tests: signature/revision composite FK,
immutability, ownership-transfer constraints, concurrency.

All constraint tests use DIRECT DB operations (not service layer)
to prove enforcement at the database boundary. Requires migrated
Postgres: RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1 pytest ...
"""
import os
import sys
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import select, update
from sqlalchemy.exc import DBAPIError, IntegrityError
from sqlalchemy.orm import Session

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.db import SessionLocal  # noqa: E402
from app.models.tables import (  # noqa: E402
    AdminReassignment, ApprovalRequest, Assignment, OwnershipTransfer,
    Person, RaciMatrix, RaciRow, RaciVersion, Signature, SignatoryGrant,
)
from app.services.publish import PublishError, publish_matrix  # noqa: E402
from conftest import requires_db, seed  # noqa: E402,F401

pytestmark = requires_db


def _matrix_with_row(db: Session, seed) -> tuple[RaciMatrix, RaciRow]:
    m = RaciMatrix(id=uuid.uuid4(), project_id=seed["project"].id,
                   name="M", created_by=seed["admin"].id)
    db.add(m); db.flush()
    row = RaciRow(id=uuid.uuid4(), matrix_id=m.id, seq=1, name="Act")
    db.add(row); db.flush()
    db.add(Assignment(id=uuid.uuid4(), row_id=row.id,
                      person_id=seed["p1"].id, raci_value="A"))
    db.commit()
    return m, row


def _transfer(db: Session, seed, row: RaciRow) -> OwnershipTransfer:
    t = OwnershipTransfer(
        id=uuid.uuid4(), row_id=row.id,
        from_person_id=seed["p1"].id, to_person_id=seed["p2"].id,
        created_by=seed["admin"].id)
    db.add(t); db.flush()
    return t


def _request(db: Session, transfer: OwnershipTransfer,
             revision: int = 1) -> ApprovalRequest:
    r = ApprovalRequest(
        id=uuid.uuid4(), transfer_id=transfer.id, revision=revision,
        required_signatory_ids=[], routed_by=None)
    db.add(r); db.flush()
    return r


def _signature(db: Session, req: ApprovalRequest, user,
               revision: int, decision: str = "approve",
               flush: bool = True) -> Signature:
    s = Signature(id=uuid.uuid4(), approval_request_id=req.id,
                  revision=revision, signatory_user_id=user.id,
                  decision=decision)
    db.add(s)
    if flush:
        db.flush()
    return s


# ---------- T3: signature <-> exact revision (DB boundary) ----------

def test_signature_valid_revision_accepted(db, seed):
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    req = _request(db, t, revision=1)
    _signature(db, req, seed["admin"], revision=1)
    db.commit()  # must succeed


def test_signature_mismatched_revision_rejected(db, seed):
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    req = _request(db, t, revision=1)
    db.commit()
    # request exists only at revision 1; signature claims revision 2
    with pytest.raises(IntegrityError):
        _signature(db, req, seed["admin"], revision=2)
        db.commit()
    db.rollback()


def test_signature_stale_revision_after_bump_rejected(db, seed):
    """After current_revision++ a NEW request row is needed; the old
    request still exists at rev1 so a rev1 signature remains valid
    FOR THAT REQUEST — but can never bind to the new revision's
    request (composite FK makes cross-revision binding impossible).
    """
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    req1 = _request(db, t, revision=1)
    req2 = _request(db, t, revision=2)
    db.commit()
    # signature on req2 with revision=1 -> FK mismatch -> reject
    with pytest.raises(IntegrityError):
        _signature(db, req2, seed["admin"], revision=1)
        db.commit()
    db.rollback()


def test_signatures_insert_only(db, seed):
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    req = _request(db, t)
    sig = _signature(db, req, seed["admin"], 1)
    db.commit()
    with pytest.raises(DBAPIError):
        db.execute(update(Signature)
                   .where(Signature.id == sig.id)
                   .values(decision="reject"))
        db.commit()
    db.rollback()
    with pytest.raises(DBAPIError):
        db.delete(sig)
        db.commit()
    db.rollback()


# ---------- approval_requests guard ----------

def test_approval_request_status_only_update(db, seed):
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    req = _request(db, t)
    db.commit()
    req.status = "approved"
    db.commit()  # status transition allowed
    req2 = _request(db, t, revision=2)
    db.commit()
    with pytest.raises(DBAPIError):
        req2.revision = 99  # non-status column frozen
        db.commit()
    db.rollback()


def test_approval_request_delete_denied(db, seed):
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    req = _request(db, t)
    db.commit()
    with pytest.raises(DBAPIError):
        db.delete(req)
        db.commit()
    db.rollback()


def test_duplicate_request_revision_rejected(db, seed):
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    _request(db, t, revision=1)
    db.commit()
    with pytest.raises(IntegrityError):
        _request(db, t, revision=1)  # same (transfer, revision)
        db.commit()
    db.rollback()


# ---------- entity CHECK constraints ----------

def test_signatory_self_grant_rejected(db, seed):
    g = SignatoryGrant(
        id=uuid.uuid4(), user_id=seed["admin"].id,
        scope_type="global", scope_id=None,
        granted_by=seed["admin"].id,  # self-grant
        valid_until=datetime.now(timezone.utc) + timedelta(days=30))
    db.add(g)
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


def test_transfer_same_persons_rejected(db, seed):
    _, row = _matrix_with_row(db, seed)
    t = OwnershipTransfer(
        id=uuid.uuid4(), row_id=row.id,
        from_person_id=seed["p1"].id, to_person_id=seed["p1"].id,
        created_by=seed["admin"].id)
    db.add(t)
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


def test_admin_reassignment_same_actor_rejected(db, seed):
    _, row = _matrix_with_row(db, seed)
    a = AdminReassignment(
        id=uuid.uuid4(), row_id=row.id,
        from_person_id=seed["p1"].id, to_person_id=seed["p2"].id,
        initiated_by=seed["admin"].id, authorized_by=seed["admin"].id,
        reason="x")
    db.add(a)
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


# ---------- T5: concurrency & version integrity ----------

def test_concurrent_publish_single_winner(db, seed):
    """Two racing publishes with the same expected_version: exactly
    one commits; the loser gets PublishError 409 (row lock +
    lock_version re-check inside the transaction)."""
    m, _ = _matrix_with_row(db, seed)
    db.commit()
    mid = m.id
    actor = seed["admin"].id

    def attempt():
        s = SessionLocal()
        try:
            v = publish_matrix(s, mid, expected_version=1,
                               actor_id=actor)
            s.commit()
            return ("ok", v.version_no)
        except PublishError as e:
            s.rollback()
            return ("conflict", e.status_code)
        finally:
            s.close()

    with ThreadPoolExecutor(max_workers=2) as ex:
        results = list(ex.map(lambda _: attempt(), range(2)))
    oks = [r for r in results if r[0] == "ok"]
    conflicts = [r for r in results if r[0] == "conflict"]
    assert len(oks) == 1 and oks[0][1] == 1
    assert len(conflicts) == 1 and conflicts[0][1] == 409
    versions = db.scalars(select(RaciVersion).where(
        RaciVersion.matrix_id == mid)).all()
    assert len(versions) == 1  # no duplicate published version


def test_duplicate_version_no_rejected_at_db(db, seed):
    """version_no uniqueness is a DB constraint, not app-only."""
    m, _ = _matrix_with_row(db, seed)
    db.commit()
    publish_matrix(db, m.id, expected_version=1,
                   actor_id=seed["admin"].id)
    db.commit()
    dup = RaciVersion(id=uuid.uuid4(), matrix_id=m.id, version_no=1,
                      status="published", snapshot={},
                      snapshot_hash=b"x")
    db.add(dup)
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()
