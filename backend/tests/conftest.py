import os
import sys
import uuid
from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session, sessionmaker

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.models.tables import (  # noqa: E402
    AppRole, Organization, Person, Project, RaciMatrix, RaciRow,
    RaciVersion, RaciVersionAssignment, RaciVersionRow, SignatoryGrant,
    User, UserRole,
)

DB_URL = os.environ.get(
    "TEST_DATABASE_URL",
    "postgresql+psycopg://raci_app:dev-only-not-a-secret@localhost:5432/raci_dev")
OWNER_DB_URL = os.environ.get(
    "TEST_MIGRATION_DATABASE_URL",
    "postgresql+psycopg://raci_owner:dev-only-not-a-secret@localhost:5432/raci_dev")


DISPOSABLE_MARKER_ENV = "RACI_DISPOSABLE_TEST_DB"


def _assert_disposable_owner_db(url: str) -> None:
    """Guard for trigger-bypassing test cleanup. Requires ALL of:
      1. explicit opt-in env marker RACI_DISPOSABLE_TEST_DB=1,
      2. owner DB host is local (localhost/127.0.0.1/::1),
      3. database name contains 'test' or 'dev'.
    Refuses everything else so the owner credential +
    session_replication_role bypass can never touch a real DB."""
    from sqlalchemy.engine import make_url
    if os.environ.get(DISPOSABLE_MARKER_ENV) != "1":
        raise RuntimeError(
            f"test cleanup refused: set {DISPOSABLE_MARKER_ENV}=1 "
            "to confirm a disposable test database")
    u = make_url(url)
    host = u.host or ""
    dbname = u.database or ""
    if host not in ("localhost", "127.0.0.1", "::1"):
        raise RuntimeError(
            f"test cleanup refused: owner DB host {host!r} is not local")
    if not ("test" in dbname or "dev" in dbname):
        raise RuntimeError(
            f"test cleanup refused: database {dbname!r} is not a "
            "disposable dev/test database")

requires_db = pytest.mark.skipif(
    not os.environ.get("RUN_DB_TESTS"),
    reason="set RUN_DB_TESTS=1 with a migrated Postgres to run")


@pytest.fixture()
def db() -> Session:
    engine = create_engine(DB_URL)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    yield session
    session.close()
    engine.dispose()


@pytest.fixture()
def seed(db: Session):
    """Synthetic fixture: org -> project, U01 admin user, persons."""
    # Immutability triggers block raci_app deletes by design; test
    # cleanup runs as owner with triggers disabled for the session.
    # Guarded: local disposable DBs only (see _assert_disposable_owner_db).
    _assert_disposable_owner_db(OWNER_DB_URL)
    owner_engine = create_engine(OWNER_DB_URL)
    with owner_engine.begin() as conn:
        conn.execute(text("SET session_replication_role = 'replica'"))
        for tbl in ("assignments", "raci_version_assignments",
                    "raci_version_rows", "raci_versions", "raci_rows",
                    "raci_matrices", "signatory_grants", "user_roles",
                    "audit_events", "persons", "projects",
                    "organizations", "users"):
            conn.execute(text(f"DELETE FROM {tbl}"))
        conn.execute(text("SET session_replication_role = 'origin'"))
    owner_engine.dispose()
    org = Organization(id=uuid.uuid4(), name="Test Org")
    db.add(org)
    db.flush()
    project = Project(id=uuid.uuid4(), org_id=org.id, name="Proj")
    admin = User(id=uuid.uuid4(), email="admin@example.test",
                 display_name="Admin")
    reader = User(id=uuid.uuid4(), email="reader@example.test",
                  display_name="Reader")
    db.add_all([project, admin, reader])
    db.flush()
    for code in ("U01", "U02", "U03", "U04"):
        db.merge(AppRole(code=code))
    db.add(UserRole(user_id=admin.id, role_code="U01"))
    db.add(UserRole(user_id=reader.id, role_code="U03"))
    p1 = Person(id=uuid.uuid4(), display_name="Alice")
    p2 = Person(id=uuid.uuid4(), display_name="Bob")
    db.add_all([p1, p2])
    db.commit()
    return {"org": org, "project": project, "admin": admin,
            "reader": reader, "p1": p1, "p2": p2}
