"""Cycle-4 self-service endpoints: GET /me, /me/preferences.

Requires migrated Postgres: RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1
pytest tests/test_me.py
"""
import os
import sys
import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.api.deps import get_db  # noqa: E402
from app.main import app  # noqa: E402
from app.models.tables import AuditEvent, User, UserRole  # noqa: E402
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


def test_me_returns_principal(client):
    r = client.get("/api/v1/me",
                   headers=_hdr(client, client.admin_id))
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["id"] == client.admin_id
    assert body["email"] == "admin@example.test"
    assert {g["role_code"] for g in body["roles"]} == {"U01"}
    assert body["roles"][0]["scope_type"] is None  # global grant
    assert "preferences" in body


def test_me_unauthenticated(client):
    assert client.get("/api/v1/me").status_code == 401


def test_preferences_roundtrip_and_scope(client, db, seed):
    h = _hdr(client, client.reader_id)
    # defaults when no row exists
    r = client.get("/api/v1/me/preferences", headers=h)
    assert r.status_code == 200
    assert r.json()["high_contrast"] is False
    # partial PUT creates row, sets only provided fields
    r = client.put("/api/v1/me/preferences",
                   json={"theme": "dark", "high_contrast": True},
                   headers=h)
    assert r.status_code == 200, r.text
    assert r.json()["theme"] == "dark"
    assert r.json()["high_contrast"] is True
    assert r.json()["reduced_motion"] is False
    # GET reflects persisted values
    r = client.get("/api/v1/me/preferences", headers=h)
    assert r.json()["theme"] == "dark"
    # invalid font_size -> 422 (ck_pref_font_size)
    r = client.put("/api/v1/me/preferences",
                   json={"font_size": "huge"}, headers=h)
    assert r.status_code == 422
    r = client.put("/api/v1/me/preferences",
                   json={"font_size": "large"}, headers=h)
    assert r.status_code == 200
    # change audited
    ev = db.scalar(select(AuditEvent).where(
        AuditEvent.action == "preferences.update",
        AuditEvent.actor_user_id == seed["reader"].id))
    assert ev is not None
    # /me embeds the same prefs
    r = client.get("/api/v1/me", headers=h)
    assert r.json()["preferences"]["font_size"] == "large"


def test_preferences_are_per_user(client):
    h_admin = _hdr(client, client.admin_id)
    h_reader = _hdr(client, client.reader_id)
    client.put("/api/v1/me/preferences",
               json={"theme": "light"}, headers=h_admin)
    client.put("/api/v1/me/preferences",
               json={"theme": "dark"}, headers=h_reader)
    assert client.get("/api/v1/me/preferences",
                      headers=h_admin).json()["theme"] == "light"
    assert client.get("/api/v1/me/preferences",
                      headers=h_reader).json()["theme"] == "dark"
