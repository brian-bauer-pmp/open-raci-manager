"""Cycle-3 admin API tests — users, role grants, signatory grants.

Requires migrated Postgres: RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1
pytest tests/test_admin_api.py
"""
import os
import sys
import uuid
from datetime import datetime, timedelta, timezone

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.api.deps import get_db  # noqa: E402
from app.main import app  # noqa: E402
from app.models.tables import (  # noqa: E402
    AppRole, AuditEvent, Organization, Person, Project, RaciMatrix,
    SignatoryGrant, User, UserRole,
)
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


def _mk_user(db, email, roles=()):
    u = User(id=uuid.uuid4(), email=email, display_name=email.split("@")[0])
    db.add(u); db.flush()
    for code, st, sid in roles:
        db.add(UserRole(user_id=u.id, role_code=code,
                        scope_type=st, scope_id=sid))
    db.commit()
    return u


def _org_scoped_admin(db, seed):
    """U01 whose only grant covers seed org (not global)."""
    return _mk_user(db, "orgadmin@example.test",
                    roles=[("U01", "org", seed["org"].id)])


# ------------------------------------------------------------- users

def test_list_users_requires_global_u01(client):
    assert client.get("/api/v1/users",
                      headers=_hdr(client, client.admin_id)
                      ).status_code == 200
    assert client.get("/api/v1/users",
                      headers=_hdr(client, client.reader_id)
                      ).status_code == 403
    assert client.get("/api/v1/users").status_code == 401


def test_create_and_patch_user(client):
    r = client.post("/api/v1/users",
                    json={"email": "New@Example.TEST",
                          "display_name": "New Person"},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 201, r.text
    body = r.json()
    assert body["email"] == "new@example.test"  # normalized
    uid = body["id"]
    # duplicate email -> 409
    r = client.post("/api/v1/users",
                    json={"email": "new@example.test",
                          "display_name": "Dup"},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 409
    # invalid email -> 422 problem+json
    r = client.post("/api/v1/users",
                    json={"email": "not-an-email",
                          "display_name": "X"},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 422
    # patch status
    r = client.patch(f"/api/v1/users/{uid}",
                     json={"status": "suspended"},
                     headers=_hdr(client, client.admin_id))
    assert r.status_code == 200 and r.json()["status"] == "suspended"
    # invalid status -> 422
    r = client.patch(f"/api/v1/users/{uid}",
                     json={"status": "bogus"},
                     headers=_hdr(client, client.admin_id))
    assert r.status_code == 422
    # reader cannot patch
    r = client.patch(f"/api/v1/users/{uid}",
                     json={"status": "active"},
                     headers=_hdr(client, client.reader_id))
    assert r.status_code == 403


def test_user_mutations_audited(client, db):
    client.post("/api/v1/users",
                json={"email": "audited@example.test",
                      "display_name": "Audited"},
                headers=_hdr(client, client.admin_id))
    acts = db.scalars(select(AuditEvent.action).where(
        AuditEvent.action.like("user.%"))).all()
    assert "user.create" in acts


# ---------------------------------------------------------- role grants

def test_grant_role_global_and_scoped(client, db, seed):
    target = _mk_user(db, "target@example.test")
    # global U03 grant by global U01
    r = client.post(f"/api/v1/users/{target.id}/roles",
                    json={"role_code": "U03"},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 201, r.text
    assert r.json()["scope_type"] is None
    # duplicate (user, role) -> 409
    r = client.post(f"/api/v1/users/{target.id}/roles",
                    json={"role_code": "U03"},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 409
    # unknown role -> 422
    r = client.post(f"/api/v1/users/{target.id}/roles",
                    json={"role_code": "U09"},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 422
    # U03 caller cannot grant
    r = client.post(f"/api/v1/users/{target.id}/roles",
                    json={"role_code": "U04"},
                    headers=_hdr(client, client.reader_id))
    assert r.status_code == 403


def test_same_role_multiple_scopes_allowed(client, db, seed):
    """Migration 0004: (user, role) may hold grants at DISTINCT
    scopes; only exact duplicates (incl. global NULL pair) -> 409."""
    target = _mk_user(db, "multi@example.test")
    org2 = Organization(id=uuid.uuid4(), name="Org2")
    db.add(org2); db.flush()
    proj2 = Project(id=uuid.uuid4(), org_id=org2.id, name="P2")
    db.add(proj2); db.commit()
    hdr = _hdr(client, client.admin_id)
    # same role U03 at two different project scopes -> both 201
    r1 = client.post(f"/api/v1/users/{target.id}/roles",
                     json={"role_code": "U03", "scope_type": "project",
                           "scope_id": str(seed["project"].id)},
                     headers=hdr)
    r2 = client.post(f"/api/v1/users/{target.id}/roles",
                     json={"role_code": "U03", "scope_type": "project",
                           "scope_id": str(proj2.id)},
                     headers=hdr)
    assert r1.status_code == 201 and r2.status_code == 201, (r1.text, r2.text)
    # exact duplicate scope -> 409
    r3 = client.post(f"/api/v1/users/{target.id}/roles",
                     json={"role_code": "U03", "scope_type": "project",
                           "scope_id": str(seed["project"].id)},
                     headers=hdr)
    assert r3.status_code == 409
    # org-scoped + project-scoped same role also coexist
    r4 = client.post(f"/api/v1/users/{target.id}/roles",
                     json={"role_code": "U03", "scope_type": "org",
                           "scope_id": str(seed["org"].id)},
                     headers=hdr)
    assert r4.status_code == 201, r4.text
    # and a global grant for the same role still distinct -> 201
    r5 = client.post(f"/api/v1/users/{target.id}/roles",
                     json={"role_code": "U03"}, headers=hdr)
    assert r5.status_code == 201, r5.text
    # duplicate global -> 409 (NULLS NOT DISTINCT)
    r6 = client.post(f"/api/v1/users/{target.id}/roles",
                     json={"role_code": "U03"}, headers=hdr)
    assert r6.status_code == 409
    # half-scoped pair rejected by CHECK -> 422 at API or 409/500?
    # API validates scope_id required, so half-scope can't arrive
    # via this endpoint; DB CHECK proven in test below.
    # user now sees U03 grants listed per scope
    lst = client.get(f"/api/v1/users/{target.id}", headers=hdr)
    assert lst.status_code == 200
    scopes = {(g["scope_type"], g["scope_id"]) for g in lst.json()["roles"]}
    assert ("project", str(seed["project"].id)) in scopes
    assert ("project", str(proj2.id)) in scopes
    assert ("org", str(seed["org"].id)) in scopes
    assert (None, None) in scopes


def test_user_role_half_scope_rejected_at_db(db, seed):
    """ck_user_role_scope_pair: scope_type/scope_id must be both
    NULL or both set — no half-scoped grants."""
    from sqlalchemy.exc import IntegrityError
    target = _mk_user(db, "half@example.test")
    db.add(UserRole(user_id=target.id, role_code="U03",
                    scope_type="org", scope_id=None))
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


def test_scoped_admin_cannot_escalate(client, db, seed):
    orgadmin = _org_scoped_admin(db, seed)
    hid = str(orgadmin.id)
    other_org = Organization(id=uuid.uuid4(), name="Other")
    db.add(other_org); db.flush()
    other_proj = Project(id=uuid.uuid4(), org_id=other_org.id,
                         name="OP")
    db.add(other_proj); db.commit()
    target = _mk_user(db, "t2@example.test")

    # org-scoped U01 CAN grant project-scoped role inside own org
    r = client.post(f"/api/v1/users/{target.id}/roles",
                    json={"role_code": "U04", "scope_type": "project",
                          "scope_id": str(seed["project"].id)},
                    headers=_hdr(client, hid))
    assert r.status_code == 201, r.text
    # ... but CANNOT grant a global role
    target2 = _mk_user(db, "t3@example.test")
    r = client.post(f"/api/v1/users/{target2.id}/roles",
                    json={"role_code": "U03"},
                    headers=_hdr(client, hid))
    assert r.status_code == 403
    # ... nor a role scoped outside coverage (other org's project)
    r = client.post(f"/api/v1/users/{target2.id}/roles",
                    json={"role_code": "U03", "scope_type": "project",
                          "scope_id": str(other_proj.id)},
                    headers=_hdr(client, hid))
    assert r.status_code == 403
    # ... nor an org-scoped grant on the PARENT (widening)
    parent = Organization(id=uuid.uuid4(), name="Parent")
    db.add(parent); db.commit()
    r = client.post(f"/api/v1/users/{target2.id}/roles",
                    json={"role_code": "U03", "scope_type": "org",
                          "scope_id": str(parent.id)},
                    headers=_hdr(client, hid))
    assert r.status_code == 403
    # nonexistent scope target -> 404
    r = client.post(f"/api/v1/users/{target2.id}/roles",
                    json={"role_code": "U03", "scope_type": "project",
                          "scope_id": str(uuid.uuid4())},
                    headers=_hdr(client, hid))
    assert r.status_code == 404


def test_forged_role_headers_ignored_on_admin(client, db, seed):
    target = _mk_user(db, "t4@example.test")
    r = client.post(f"/api/v1/users/{target.id}/roles",
                    json={"role_code": "U01"},
                    headers={**_hdr(client, client.reader_id),
                             "X-Role": "U01", "X-Dev-Role": "U01"})
    assert r.status_code == 403


# ------------------------------------------------------- signatory grants

def test_create_grant_defaults_and_cap(client, db, seed):
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(seed["reader"].id),
                          "scope_type": "project",
                          "scope_id": str(seed["project"].id)},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 201, r.text
    g = r.json()
    vf = datetime.fromisoformat(g["valid_from"])
    vu = datetime.fromisoformat(g["valid_until"])
    assert timedelta(days=89) < vu - vf <= timedelta(days=90)
    # >90-day request -> 422 BLOCKED (fail-closed, roster OPEN)
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(seed["reader"].id),
                          "scope_type": "global",
                          "valid_until": (datetime.now(timezone.utc)
                                          + timedelta(days=120))
                          .isoformat()},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 422
    assert "90-day" in r.json()["detail"]


def test_grant_self_and_role_denials(client, db, seed):
    # self-grant -> 403
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(seed["admin"].id),
                          "scope_type": "global"},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 403
    # U03 caller -> 403
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(seed["reader"].id),
                          "scope_type": "global"},
                    headers=_hdr(client, client.reader_id))
    assert r.status_code == 403
    # scoped grant missing scope_id -> 422
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(seed["reader"].id),
                          "scope_type": "project"},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 422
    # nonexistent scope -> 404
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(seed["reader"].id),
                          "scope_type": "project",
                          "scope_id": str(uuid.uuid4())},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 404


def test_duplicate_grant_rejected_incl_global(client, db, seed):
    body = {"user_id": str(seed["reader"].id), "scope_type": "global"}
    r1 = client.post("/api/v1/signatory-grants", json=body,
                     headers=_hdr(client, client.admin_id))
    assert r1.status_code == 201
    # second GLOBAL grant: scope_id NULL — must still 409 (0003 fix)
    r2 = client.post("/api/v1/signatory-grants", json=body,
                     headers=_hdr(client, client.admin_id))
    assert r2.status_code == 409


def test_scoped_admin_grant_boundaries(client, db, seed):
    orgadmin = _org_scoped_admin(db, seed)
    hid = str(orgadmin.id)
    target = _mk_user(db, "g1@example.test")
    # grant inside coverage (project in own org) -> 201
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(target.id),
                          "scope_type": "project",
                          "scope_id": str(seed["project"].id)},
                    headers=_hdr(client, hid))
    assert r.status_code == 201, r.text
    # global grant by scoped admin -> 403
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(target.id),
                          "scope_type": "global"},
                    headers=_hdr(client, hid))
    assert r.status_code == 403
    # scoped admin sees only covered grants in list
    other = _mk_user(db, "g2@example.test")
    client.post("/api/v1/signatory-grants",
                json={"user_id": str(other.id), "scope_type": "global"},
                headers=_hdr(client, client.admin_id))
    r = client.get("/api/v1/signatory-grants",
                   headers=_hdr(client, hid))
    items = r.json()["items"]
    assert all(g["scope_type"] != "global" for g in items)
    assert any(g["user_id"] == str(target.id) for g in items)


def test_revoke_and_renew(client, db, seed):
    # grant with valid_until well inside the 90-day cap so renewal
    # has room to extend
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(seed["reader"].id),
                          "scope_type": "project",
                          "scope_id": str(seed["project"].id),
                          "valid_until": (datetime.now(timezone.utc)
                                          + timedelta(days=30))
                          .isoformat()},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 201, r.text
    gid = r.json()["id"]
    before_vu = datetime.fromisoformat(r.json()["valid_until"])
    # renew by a DIFFERENT U01 (self-renewal prohibited; admin is
    # grantor not grantee here — reader is grantee, admin may renew)
    admin2 = _mk_user(db, "admin2@example.test",
                      roles=[("U01", None, None)])
    r = client.post(f"/api/v1/signatory-grants/{gid}/renew",
                    headers=_hdr(client, str(admin2.id)))
    assert r.status_code == 200, r.text
    assert r.json()["renewal_count"] == 1
    after_vu = datetime.fromisoformat(r.json()["valid_until"])
    assert after_vu > before_vu  # validity actually extended
    # second immediate renew -> no extension -> 409
    r = client.post(f"/api/v1/signatory-grants/{gid}/renew",
                    headers=_hdr(client, str(admin2.id)))
    assert r.status_code == 409
    # revoke
    r = client.post(f"/api/v1/signatory-grants/{gid}/revoke",
                    json={"reason": "no longer needed"},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 200 and r.json()["revoked"] is True
    # renew revoked -> 409; revoke again -> 409
    r = client.post(f"/api/v1/signatory-grants/{gid}/renew",
                    headers=_hdr(client, str(admin2.id)))
    assert r.status_code == 409
    r = client.post(f"/api/v1/signatory-grants/{gid}/revoke",
                    json={"reason": "again"},
                    headers=_hdr(client, client.admin_id))
    assert r.status_code == 409


def test_self_renewal_denied(client, db, seed):
    # admin holds a grant? give reader a grant, then reader (who is
    # NOT U01) cannot renew anyway; test self-renewal needs grantee
    # who is also U01: create u01b, grant them signatory power via
    # global U01, then u01b tries to renew their OWN grant.
    u01b = _mk_user(db, "u01b@example.test",
                    roles=[("U01", None, None)])
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(u01b.id),
                          "scope_type": "global"},
                    headers=_hdr(client, client.admin_id))
    gid = r.json()["id"]
    r = client.post(f"/api/v1/signatory-grants/{gid}/renew",
                    headers=_hdr(client, str(u01b.id)))
    assert r.status_code == 403


def test_renewal_beyond_90d_blocked(client, db, seed):
    """G8 fail-closed: grant older than 90 days cannot be renewed —
    extension needs independent approver (roster OPEN -> BLOCKED)."""
    old = datetime.now(timezone.utc) - timedelta(days=100)
    g = SignatoryGrant(
        id=uuid.uuid4(), user_id=seed["reader"].id,
        scope_type="project", scope_id=seed["project"].id,
        granted_by=seed["admin"].id, granted_at=old,
        valid_from=old, valid_until=old + timedelta(days=90))
    db.add(g); db.commit()
    admin2 = _mk_user(db, "admin3@example.test",
                      roles=[("U01", None, None)])
    r = client.post(f"/api/v1/signatory-grants/{g.id}/renew",
                    headers=_hdr(client, str(admin2.id)))
    assert r.status_code == 422
    assert "90-day" in r.json()["detail"]


def test_grant_mutations_audited(client, db, seed):
    r = client.post("/api/v1/signatory-grants",
                    json={"user_id": str(seed["reader"].id),
                          "scope_type": "global"},
                    headers=_hdr(client, client.admin_id))
    gid = r.json()["id"]
    client.post(f"/api/v1/signatory-grants/{gid}/revoke",
                json={"reason": "audit check"},
                headers=_hdr(client, client.admin_id))
    acts = set(db.scalars(select(AuditEvent.action).where(
        AuditEvent.entity_id == uuid.UUID(gid))).all())
    assert {"signatory_grant.create", "signatory_grant.revoke"} <= acts


# ------------------------------------------- direct-DB integrity (0003)

def test_duplicate_global_grant_rejected_at_db(db, seed):
    """NULLS NOT DISTINCT: two GLOBAL grants (scope_id NULL) for the
    same user must violate uq_signatory_grant."""
    now = datetime.now(timezone.utc)
    for _ in range(2):
        db.add(SignatoryGrant(
            id=uuid.uuid4(), user_id=seed["reader"].id,
            scope_type="global", scope_id=None,
            granted_by=seed["admin"].id, valid_from=now,
            valid_until=now + timedelta(days=30)))
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


def test_user_role_duplicate_rejected_at_db(db, seed):
    db.add(UserRole(user_id=seed["reader"].id, role_code="U04"))
    db.commit()
    db.add(UserRole(user_id=seed["reader"].id, role_code="U04"))
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


# ------------------------------------------------- denial auditing

def test_denied_privileged_attempts_are_audited(client, db, seed):
    """Every authorization/policy denial on admin endpoints writes
    an AuditEvent '<action>.denied' before the error is raised."""
    reader_hdr = _hdr(client, client.reader_id)
    target = _mk_user(db, "denied@example.test")

    # non-U01 denied on user directory + role grant + grant list
    assert client.get("/api/v1/users",
                      headers=reader_hdr).status_code == 403
    assert client.post(f"/api/v1/users/{target.id}/roles",
                       json={"role_code": "U04"},
                       headers=reader_hdr).status_code == 403
    assert client.get("/api/v1/signatory-grants",
                      headers=reader_hdr).status_code == 403

    # scoped U01 denied escalation -> audited
    orgadmin = _org_scoped_admin(db, seed)
    hid = _hdr(client, str(orgadmin.id))
    other = Organization(id=uuid.uuid4(), name="Out")
    db.add(other); db.commit()
    assert client.post(f"/api/v1/users/{target.id}/roles",
                       json={"role_code": "U04", "scope_type": "org",
                             "scope_id": str(other.id)},
                       headers=hid).status_code == 403

    # self-grant + >90d policy denials audited
    assert client.post("/api/v1/signatory-grants",
                       json={"user_id": client.admin_id,
                             "scope_type": "global"},
                       headers=_hdr(client, client.admin_id)
                       ).status_code == 403
    assert client.post("/api/v1/signatory-grants",
                       json={"user_id": str(target.id),
                             "scope_type": "global",
                             "valid_until": (
                                 datetime.now(timezone.utc)
                                 + timedelta(days=120)).isoformat()},
                       headers=_hdr(client, client.admin_id)
                       ).status_code == 422

    denied = db.scalars(select(AuditEvent).where(
        AuditEvent.action.like("%.denied"))).all()
    actions = {e.action for e in denied}
    assert {
        "user.list.denied", "user_role.grant.denied",
        "signatory_grant.list.denied",
        "signatory_grant.create.denied",
    } <= actions
    # actor_role records the real caller, not a hardcoded U01
    reader_denials = [e for e in denied
                      if e.actor_user_id == seed["reader"].id]
    assert reader_denials and all(
        "U03" in (e.actor_role or "") for e in reader_denials)
