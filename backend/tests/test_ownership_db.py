"""Cycle-2 DB-boundary tests: signature/revision composite FK,
immutability, ownership-transfer constraints, concurrency.

All constraint tests use DIRECT DB operations (not service layer)
to prove enforcement at the database boundary. Requires migrated
Postgres: RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1 pytest ...
"""
import os
import sys
import threading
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


def test_signature_cannot_bind_across_requests(db, seed):
    """(c) A signature row keyed to request A can never carry the
    revision of request B — the composite FK
    (approval_request_id, revision) -> approval_requests(id,
    revision) makes cross-request revision borrowing impossible.
    """
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    req1 = _request(db, t, revision=1)
    req2 = _request(db, t, revision=2)
    db.commit()
    # req2 legitimately exists at revision 2; try to sign req1
    # while claiming revision 2 -> no (req1, 2) pair exists.
    with pytest.raises(IntegrityError):
        _signature(db, req1, seed["admin"], revision=2)
        db.commit()
    db.rollback()


def test_superseded_signature_stays_bound_to_own_revision(db, seed):
    """(e) DB-level invariant: a signature on the revision-1 request
    remains valid evidence ONLY for (req1, revision=1). It cannot be
    replayed as approval of the revision-2 request — a signature row
    for req2 must carry revision=2, and req1's signature is immutable
    (UPDATE/DELETE denied, proven separately). End-to-end supersession
    semantics (transfer.current_revision bump, request status
    'superseded', quorum re-evaluation) are the M06 workflow service —
    NOT claimed here.
    """
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    req1 = _request(db, t, revision=1)
    sig1 = _signature(db, req1, seed["admin"], revision=1)
    req2 = _request(db, t, revision=2)
    db.commit()
    # Replay attempt: signature referencing req2 but borrowing rev1.
    with pytest.raises(IntegrityError):
        _signature(db, req2, seed["p2"], revision=1)
        db.commit()
    db.rollback()
    # The original signature is untouched and still bound to rev1.
    db.refresh(sig1)
    assert sig1.revision == 1 and sig1.approval_request_id == req1.id
    # And req2 can still collect its OWN revision-2 signature.
    _signature(db, req2, seed["admin"], revision=2)
    db.commit()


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
    """approval_request_guard freezes every non-status column.

    Permitted: status transitions between CHECK-allowed values
    (transition VALIDITY is a service-layer concern deferred to M06 —
    see DATA_MODEL_M02 / DECISION_LOG; the DB guarantees column
    immutability + value-domain only).
    Denied: any change to transfer_id, revision, required_signatory_ids,
    owner_accept_required, routed_by, routed_at, created_at.
    Also denied: DELETE entirely; status values outside the CHECK set.
    """
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    t2 = _transfer(db, seed, row)  # second transfer for FK-frozen test
    t2.from_person_id = seed["p2"].id
    t2.to_person_id = seed["p1"].id
    req = _request(db, t)
    db.commit()

    # --- permitted: status-only transitions ---
    for target in ("approved", "returned", "superseded", "canceled"):
        req.status = "pending"
        db.flush()
        req.status = target
        db.flush()
    db.commit()

    # --- denied: each immutable field individually ---
    frozen_mutations = [
        ("transfer_id", t2.id),
        ("revision", 99),
        ("required_signatory_ids", [seed["admin"].id]),
        ("owner_accept_required", False),
        ("routed_by", seed["admin"].id),
        ("routed_at", datetime.now(timezone.utc)),
    ]
    for i, (field, value) in enumerate(frozen_mutations):
        req2 = _request(db, t, revision=200 + i)
        db.commit()
        setattr(req2, field, value)
        req2.status = "approved"  # even alongside a legal status change
        with pytest.raises(DBAPIError):
            db.commit()
        db.rollback()

    # --- denied: status value outside CHECK domain ---
    req3 = _request(db, t, revision=999)
    db.commit()
    req3.status = "bogus_status"
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


def test_approval_request_routing_fields_frozen_limitation(db, seed):
    """KNOWN LIMITATION (documented, M06 scope): routed_by/routed_at are
    non-status columns, so approval_request_guard freezes them from the
    moment of INSERT — a workflow cannot set them post-creation via
    UPDATE. The M06 transfer service must either populate them at
    request creation or the guard must be revised under change control.
    This test pins the CURRENT enforced behavior; it is not an
    endorsement of the final workflow design.
    """
    _, row = _matrix_with_row(db, seed)
    t = _transfer(db, seed, row)
    req = _request(db, t)
    db.commit()
    req.routed_by = seed["admin"].id
    req.routed_at = datetime.now(timezone.utc)
    with pytest.raises(DBAPIError):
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

def test_matrix_row_lock_blocks_concurrent_publish(db, seed):
    """Deterministic proof (no sleeps) that publish_matrix's
    SELECT ... FOR UPDATE on raci_matrices serializes contenders:

    1. Holder transaction takes the same row lock publish uses.
    2. While held, a contender's FOR UPDATE NOWAIT fails immediately
       (Postgres 55P03 lock_not_available) — the lock is real.
    3. After the holder commits, the lock is acquirable again.

    Coordinates via threading.Events only; all waits bounded.
    """
    m, _ = _matrix_with_row(db, seed)
    db.commit()
    mid = m.id

    holder_ready = threading.Event()
    release_holder = threading.Event()
    holder_done = threading.Event()
    outcome: dict[str, str] = {}

    def holder():
        s = SessionLocal()
        try:
            s.execute(
                select(RaciMatrix).where(RaciMatrix.id == mid)
                .with_for_update()).scalar_one()
            holder_ready.set()
            release_holder.wait(timeout=10)
            s.commit()
            outcome["holder"] = "committed"
        finally:
            holder_done.set()
            s.close()

    def contender():
        assert holder_ready.wait(timeout=10)
        s = SessionLocal()
        try:
            # Lock is held -> NOWAIT must fail.
            with pytest.raises(DBAPIError):
                s.execute(
                    select(RaciMatrix).where(RaciMatrix.id == mid)
                    .with_for_update(nowait=True)).scalar_one()
            s.rollback()
            outcome["contender_nowait"] = "blocked-as-expected"
            release_holder.set()
            assert holder_done.wait(timeout=10)
            # Lock released -> plain FOR UPDATE succeeds.
            row = s.execute(
                select(RaciMatrix).where(RaciMatrix.id == mid)
                .with_for_update()).scalar_one()
            assert row.id == mid
            s.rollback()
            outcome["contender_after"] = "acquired"
        finally:
            s.close()

    with ThreadPoolExecutor(max_workers=2) as ex:
        f_holder = ex.submit(holder)
        f_contender = ex.submit(contender)
        f_holder.result(timeout=30)
        f_contender.result(timeout=30)

    assert outcome == {
        "holder": "committed",
        "contender_nowait": "blocked-as-expected",
        "contender_after": "acquired",
    }


def _publish_attempt(mid, actor, barrier, idx):
    """One racing publish attempt. Both workers wait on `barrier`
    immediately before entering publish_matrix so the transactions
    genuinely overlap; the matrix row lock then serializes them.
    Returns ("ok", version_no) or ("conflict", status_code).
    """
    s = SessionLocal()
    try:
        barrier.wait(timeout=10)  # bounded: deadlock -> TimeoutError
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


def test_concurrent_publish_single_winner(db, seed):
    """Repeated contention proof (3 rounds, fresh matrix each round).

    Two threads are released simultaneously via threading.Barrier so
    both enter publish_matrix together; the SELECT ... FOR UPDATE row
    lock (whose blocking behavior is proven deterministically by
    test_matrix_row_lock_blocks_concurrent_publish) serializes them:
    exactly one commits version 1, the loser gets PublishError 409,
    and exactly one raci_versions row exists. All waits bounded —
    barrier 10s, futures 30s; no sleeps.
    """
    actor = seed["admin"].id
    for rnd in range(3):
        m, _ = _matrix_with_row(db, seed)
        db.commit()
        mid = m.id
        barrier = threading.Barrier(2)
        with ThreadPoolExecutor(max_workers=2) as ex:
            futs = [ex.submit(_publish_attempt, mid, actor, barrier, i)
                    for i in range(2)]
            results = [f.result(timeout=30) for f in futs]  # bounded
        oks = [r for r in results if r[0] == "ok"]
        conflicts = [r for r in results if r[0] == "conflict"]
        assert len(oks) == 1 and oks[0][1] == 1, (
            f"round {rnd}: expected one winner, got {results}")
        assert len(conflicts) == 1 and conflicts[0][1] == 409, (
            f"round {rnd}: expected one 409 loser, got {results}")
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
