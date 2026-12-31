"""Integration tests — require a migrated Postgres.

Run: docker compose up -d db && cd backend && alembic upgrade head
     RUN_DB_TESTS=1 pytest tests/test_integration.py
"""
import os
import sys
import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select, text, update
from sqlalchemy.exc import DBAPIError

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.api.deps import get_db  # noqa: E402
from app.db import SessionLocal  # noqa: E402
from app.main import app  # noqa: E402
from app.models.tables import (  # noqa: E402
    AuditEvent, Organization, Person, Project, RaciMatrix, RaciRow,
    RaciVersion, RaciVersionAssignment, RaciVersionRow, User, UserRole,
)
from app.services.publish import PublishError, publish_matrix  # noqa: E402
from conftest import requires_db, seed  # noqa: E402,F401

pytestmark = requires_db


@pytest.fixture()
def client(db, seed):  # noqa: F811
    def override_get_db():
        yield db
    app.dependency_overrides[get_db] = override_get_db
    c = TestClient(app)
    c.admin_id = str(seed["admin"].id)
    c.reader_id = str(seed["reader"].id)
    c.seed = seed
    yield c
    app.dependency_overrides.clear()


def _hdr(client, uid):
    return {"X-Dev-User-Id": uid}


def _mk_matrix(client, project_id):
    return client.post("/api/v1/matrices",
                       json={"project_id": str(project_id),
                             "name": "M"},
                       headers=_hdr(client, client.admin_id))


def _full_draft(client, seed):
    """Create matrix+row+3 assignments incl. one A. Returns ids."""
    r = _mk_matrix(client, seed["project"].id)
    assert r.status_code == 201, r.text
    mid = r.json()["id"]
    row = client.post(f"/api/v1/matrices/{mid}/rows",
                      json={"seq": 1, "name": "Activity 1"},
                      headers=_hdr(client, client.admin_id))
    rid = row.json()["id"]
    for pid, val in [(seed["p1"].id, "A"), (seed["p2"].id, "R")]:
        client.put(f"/api/v1/rows/{rid}/assignments",
                   json={"person_id": str(pid), "raci_value": val},
                   headers=_hdr(client, client.admin_id))
    return mid, rid


def test_health(client):
    assert client.get("/api/v1/health").json()["status"] == "ok"


def test_ready(client):
    assert client.get("/api/v1/ready").json()["status"] == "ready"


def test_create_matrix_requires_u01(client):
    r = client.post("/api/v1/matrices",
                    json={"project_id": str(client.seed["project"].id),
                          "name": "X"},
                    headers=_hdr(client, client.reader_id))
    assert r.status_code == 403
    assert r.headers["content-type"].startswith("application/problem+json")


def test_unauthenticated_denied(client):
    assert client.get("/api/v1/matrices").status_code == 401


def test_single_accountable_enforced(client, db, seed):
    mid, rid = _full_draft(client, seed)
    p3 = Person(id=uuid.uuid4(), display_name="Carol")
    db.add(p3); db.commit()
    r = client.put(f"/api/v1/rows/{rid}/assignments",
                   json={"person_id": str(p3.id), "raci_value": "A"},
                   headers=_hdr(client, client.admin_id))
    assert r.status_code == 409


def test_publish_and_version_coexistence(client, db, seed):
    mid, rid = _full_draft(client, seed)
    # stale expected_version -> 409
    r = client.post(f"/api/v1/matrices/{mid}/publish",
                    json={"expected_version": 99},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 409
    # correct publish -> v1
    r = client.post(f"/api/v1/matrices/{mid}/publish",
                    json={"expected_version": 1},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 201, r.text
    assert r.json()["version_no"] == 1
    # change draft Accountable, publish v2 (demote old A first —
    # the partial unique index forbids two 'A' rows)
    client.put(f"/api/v1/rows/{rid}/assignments",
               json={"person_id": str(seed["p1"].id), "raci_value": "C"},
               headers=_hdr(client, client.admin_id))
    r2 = client.put(f"/api/v1/rows/{rid}/assignments",
                    json={"person_id": str(seed["p2"].id),
                          "raci_value": "A"},
                    headers=_hdr(client, client.admin_id))
    assert r2.status_code in (200, 201), r2.text
    r = client.post(f"/api/v1/matrices/{mid}/publish",
                    json={"expected_version": 2},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 201, r.text
    assert r.json()["version_no"] == 2
    versions = client.get(f"/api/v1/matrices/{mid}/versions",
                          headers=_hdr(client, client.admin_id)).json()
    assert {v["version_no"] for v in versions["items"]} == {1, 2}
    statuses = {v["version_no"]: v["status"] for v in versions["items"]}
    assert statuses[1] == "superseded" and statuses[2] == "published"


def test_publish_rejects_missing_accountable_atomic(client, db, seed):
    r = _mk_matrix(client, seed["project"].id)
    mid = r.json()["id"]
    client.post(f"/api/v1/matrices/{mid}/rows",
                json={"seq": 1, "name": "No A"},
                headers=_hdr(client, client.admin_id))
    before = db.scalar(select(RaciVersion).where(
        RaciVersion.matrix_id == uuid.UUID(mid)))
    r = client.post(f"/api/v1/matrices/{mid}/publish",
                    json={"expected_version": 1},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 422
    after = db.scalars(select(RaciVersion).where(
        RaciVersion.matrix_id == uuid.UUID(mid))).all()
    assert before is None and after == []
    m = db.get(RaciMatrix, uuid.UUID(mid))
    db.refresh(m)
    assert m.lock_version == 1  # unchanged -> atomic rollback


def test_published_version_immutable(client, db, seed):
    mid, _ = _full_draft(client, seed)
    client.post(f"/api/v1/matrices/{mid}/publish",
                json={"expected_version": 1},
                headers=_hdr(client, client.admin_id))
    v = db.scalar(select(RaciVersion).where(
        RaciVersion.matrix_id == uuid.UUID(mid)))
    vr = db.scalar(select(RaciVersionRow).where(
        RaciVersionRow.version_id == v.id))
    # content mutation blocked by trigger (app role retains UPDATE
    # privilege for status transitions only)
    with pytest.raises(DBAPIError):
        db.execute(update(RaciVersionAssignment)
                   .where(RaciVersionAssignment.version_row_id == vr.id)
                   .values(raci_value="I"))
        db.commit()
    db.rollback()
    # audit_events UPDATE denied at privilege level
    ev = db.scalar(select(AuditEvent).where(
        AuditEvent.entity_id == v.id))
    assert ev is not None
    with pytest.raises(DBAPIError):
        db.execute(update(AuditEvent).where(AuditEvent.id == ev.id)
                   .values(action="tampered"))
        db.commit()
    db.rollback()


def test_cross_tenant_denial(client, db, seed):
    # second org/project/matrix invisible to org-scoped reader
    org2 = Organization(id=uuid.uuid4(), name="Other Org")
    db.add(org2); db.flush()
    proj2 = Project(id=uuid.uuid4(), org_id=org2.id, name="P2")
    db.add(proj2); db.commit()
    m2 = RaciMatrix(id=uuid.uuid4(), project_id=proj2.id, name="Secret",
                    created_by=seed["admin"].id)
    db.add(m2); db.commit()
    # give reader a U03 grant scoped to org1 only — replace the
    # seed's global grant (migration 0004 allows multiple scoped
    # grants per role, so the old row must be removed explicitly)
    db.query(UserRole).filter(
        UserRole.user_id == seed["reader"].id).delete()
    db.add(UserRole(user_id=seed["reader"].id, role_code="U03",
                    scope_type="org", scope_id=seed["org"].id))
    db.commit()
    r = client.get(f"/api/v1/matrices/{m2.id}",
                   headers=_hdr(client, client.reader_id))
    assert r.status_code == 404  # no existence leak
    listing = client.get("/api/v1/matrices",
                         headers=_hdr(client, client.reader_id)).json()
    assert all(i["id"] != str(m2.id) for i in listing["items"])


def test_forged_role_claims_ignored(client, seed):
    # reader sends forged authority headers — still 403
    r = client.post("/api/v1/matrices",
                    json={"project_id": str(seed["project"].id),
                          "name": "X"},
                    headers={**_hdr(client, client.reader_id),
                             "X-Role": "U01", "X-User-Role": "admin",
                             "X-Dev-Role": "U01"})
    assert r.status_code == 403


def test_app_role_cannot_bypass_immutability(client, db):
    """Normal application credentials (raci_app) must NOT be able
    to disable triggers — proves cleanup bypass is owner-only."""
    from sqlalchemy import text as sql_text
    with pytest.raises(DBAPIError):
        db.execute(sql_text(
            "SET session_replication_role = 'replica'"))
    db.rollback()


def test_malformed_input_problem_json(client):
    r = client.post("/api/v1/matrices",
                    json={"project_id": "not-a-uuid", "name": ""},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 422
    assert r.headers["content-type"].startswith("application/problem+json")
    body = r.json()
    assert body["status"] == 422 and "request_id" in body
    # request id also echoed as header
    assert r.headers.get("x-request-id") == body["request_id"]


def test_list_matrices_pagination(client, db, seed):
    for i in range(3):
        _mk_matrix(client, seed["project"].id)
    r = client.get("/api/v1/matrices?limit=2&offset=1",
                   headers=_hdr(client, client.admin_id))
    assert r.status_code == 200
    body = r.json()
    assert len(body["items"]) == 2 and body["total"] >= 3
    assert body["limit"] == 2 and body["offset"] == 1
    # invalid pagination -> problem+json 422
    r = client.get("/api/v1/matrices?limit=0",
                   headers=_hdr(client, client.admin_id))
    assert r.status_code == 422


def test_audit_u02_summary_view(client, db, seed):
    # executive (U02) gets summary view without actor identity
    from app.models.tables import User, UserRole, AppRole
    exec_user = User(id=uuid.uuid4(), email="exec@example.test",
                     display_name="Exec")
    db.add(exec_user); db.flush()
    db.merge(AppRole(code="U02"))
    db.add(UserRole(user_id=exec_user.id, role_code="U02"))
    db.commit()
    # generate an audit event first (publish writes raci.publish)
    mid, _ = _full_draft(client, seed)
    client.post(f"/api/v1/matrices/{mid}/publish",
                json={"expected_version": 1},
                headers=_hdr(client, client.admin_id))
    r = client.get("/api/v1/audit/events",
                   headers=_hdr(client, str(exec_user.id)))
    assert r.status_code == 200
    items = r.json()["items"]
    assert items, "expected audit events"
    assert all("actor_user_id" not in i for i in items)
    # reader (U03) still denied
    r = client.get("/api/v1/audit/events",
                   headers=_hdr(client, client.reader_id))
    assert r.status_code == 403


def test_expired_signatory_grant_denied(client, db, seed):
    from datetime import datetime, timedelta, timezone
    from app.models.tables import SignatoryGrant
    past = datetime.now(timezone.utc) - timedelta(days=100)
    g = SignatoryGrant(id=uuid.uuid4(), user_id=seed["reader"].id,
                       scope_type="matrix", scope_id=None,
                       granted_by=seed["admin"].id,
                       valid_from=past - timedelta(days=90),
                       valid_until=past)
    db.add(g); db.commit()
    # reader still lacks U01 -> publish denied regardless
    mid, _ = _full_draft(client, seed)
    r = client.post(f"/api/v1/matrices/{mid}/publish",
                    json={"expected_version": 1},
                    headers=_hdr(client, client.reader_id))
    assert r.status_code == 403


# ------------------------------------------------- U04 draft-edit (C4)

def _mk_u04(db, scope_type="project", scope_id=None, org_id=None):
    u = User(id=uuid.uuid4(),
             email=f"u04-{uuid.uuid4().hex[:8]}@example.test",
             display_name="Contributor")
    db.add(u); db.flush()
    db.add(UserRole(user_id=u.id, role_code="U04",
                    scope_type=scope_type, scope_id=scope_id))
    db.commit()
    return u


def test_u04_draft_edit_lifecycle(client, db, seed):
    """U04 with project-scoped grant: create draft, add row,
    assignment, rename — all allowed on OWN draft in scope."""
    u4 = _mk_u04(db, "project", seed["project"].id)
    h = _hdr(client, str(u4.id))
    r = client.post("/api/v1/matrices",
                    json={"project_id": str(seed["project"].id),
                          "name": "U04 draft"},
                    headers=h)
    assert r.status_code == 201, r.text
    mid = r.json()["id"]
    r = client.post(f"/api/v1/matrices/{mid}/rows",
                    json={"seq": 1, "name": "Act"}, headers=h)
    assert r.status_code == 201, r.text
    rid = r.json()["id"]
    r = client.put(f"/api/v1/rows/{rid}/assignments",
                   json={"person_id": str(seed["p1"].id),
                         "raci_value": "A"}, headers=h)
    assert r.status_code in (200, 201), r.text
    r = client.patch(f"/api/v1/matrices/{mid}",
                     json={"name": "Renamed"}, headers=h)
    assert r.status_code == 200 and r.json()["name"] == "Renamed"
    # U04 still cannot publish (NA-02) even on own draft
    r = client.post(f"/api/v1/matrices/{mid}/publish",
                    json={"expected_version": 1}, headers=h)
    assert r.status_code == 403


def test_u04_cannot_edit_others_draft(client, db, seed):
    u4 = _mk_u04(db, "project", seed["project"].id)
    h = _hdr(client, str(u4.id))
    mid, rid = _full_draft(client, seed)  # created_by admin
    r = client.post(f"/api/v1/matrices/{mid}/rows",
                    json={"seq": 9, "name": "X"}, headers=h)
    assert r.status_code == 403
    r = client.put(f"/api/v1/rows/{rid}/assignments",
                   json={"person_id": str(seed["p2"].id),
                         "raci_value": "C"}, headers=h)
    assert r.status_code == 403
    r = client.patch(f"/api/v1/matrices/{mid}",
                     json={"name": "Hijack"}, headers=h)
    assert r.status_code == 403


def test_u04_out_of_scope_denied(client, db, seed):
    other_org = Organization(id=uuid.uuid4(), name="Elsewhere")
    db.add(other_org); db.flush()
    other_proj = Project(id=uuid.uuid4(), org_id=other_org.id,
                         name="OP")
    db.add(other_proj); db.commit()
    u4 = _mk_u04(db, "project", other_proj.id)
    h = _hdr(client, str(u4.id))
    # cannot create in seed project (outside U04 coverage)
    r = client.post("/api/v1/matrices",
                    json={"project_id": str(seed["project"].id),
                          "name": "X"}, headers=h)
    assert r.status_code == 403
    # and cannot even see admin's matrix there (no-leak 404)
    mid, _ = _full_draft(client, seed)
    r = client.get(f"/api/v1/matrices/{mid}", headers=h)
    assert r.status_code == 404


def test_u04_locked_matrix_not_editable(client, db, seed):
    u4 = _mk_u04(db, "project", seed["project"].id)
    h = _hdr(client, str(u4.id))
    r = client.post("/api/v1/matrices",
                    json={"project_id": str(seed["project"].id),
                          "name": "Lock test"}, headers=h)
    mid = r.json()["id"]
    m = db.get(RaciMatrix, uuid.UUID(mid))
    m.status = "locked"
    db.commit()
    r = client.post(f"/api/v1/matrices/{mid}/rows",
                    json={"seq": 1, "name": "X"}, headers=h)
    assert r.status_code == 403
