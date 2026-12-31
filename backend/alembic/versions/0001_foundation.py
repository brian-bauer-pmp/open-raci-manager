"""${message}

Revision ID: 0001
Revises:
Create Date: 2026-12-31
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "organizations",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column("parent_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("organizations.id"), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
    )
    op.create_table(
        "projects",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("org_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("organizations.id"), nullable=False),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column("status", sa.Text, nullable=False,
                  server_default="active"),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
    )
    op.create_table(
        "users",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("email", sa.Text, nullable=False, unique=True),
        sa.Column("display_name", sa.Text, nullable=False),
        sa.Column("status", sa.Text, nullable=False,
                  server_default="active"),
        sa.Column("oidc_issuer", sa.Text, nullable=True),
        sa.Column("oidc_subject", sa.Text, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
    )
    op.create_table(
        "app_roles",
        sa.Column("code", sa.Text, primary_key=True),
        sa.Column("description", sa.Text, nullable=True),
    )
    op.execute(
        "INSERT INTO app_roles (code, description) VALUES "
        "('U01','Administrator (TPM)'),('U02','Executive'),"
        "('U03','Reader'),('U04','Contributor')"
    )
    op.create_table(
        "user_roles",
        sa.Column("user_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), primary_key=True),
        sa.Column("role_code", sa.Text,
                  sa.ForeignKey("app_roles.code"), primary_key=True),
        sa.Column("scope_type", sa.Text, nullable=True),
        sa.Column("scope_id", postgresql.UUID(as_uuid=True),
                  nullable=True),
        sa.Column("granted_by", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=True),
        sa.Column("granted_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
    )
    op.create_table(
        "signatory_grants",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=False),
        sa.Column("scope_type", sa.Text, nullable=False),
        sa.Column("scope_id", postgresql.UUID(as_uuid=True),
                  nullable=True),
        sa.Column("granted_by", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=False),
        sa.Column("granted_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.Column("valid_from", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.Column("valid_until", sa.DateTime(timezone=True),
                  nullable=False),
        sa.Column("renewal_count", sa.Integer, nullable=False,
                  server_default="0"),
        sa.Column("revoked_at", sa.DateTime(timezone=True),
                  nullable=True),
        sa.Column("revoked_by", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=True),
        sa.Column("revoke_reason", sa.Text, nullable=True),
        sa.UniqueConstraint("user_id", "scope_type", "scope_id",
                            name="uq_signatory_grant"),
    )
    op.create_table(
        "persons",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("display_name", sa.Text, nullable=False),
        sa.Column("email", sa.Text, nullable=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=True),
    )
    op.create_table(
        "raci_matrices",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("project_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("projects.id"), nullable=False),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column("status", sa.Text, nullable=False,
                  server_default="draft"),
        sa.Column("lock_version", sa.Integer, nullable=False,
                  server_default="1"),
        sa.Column("created_by", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
    )
    op.create_table(
        "raci_rows",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("matrix_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("raci_matrices.id"), nullable=False),
        sa.Column("seq", sa.Integer, nullable=False),
        sa.Column("name", sa.Text, nullable=False),
        sa.Column("description", sa.Text, nullable=True),
        sa.UniqueConstraint("matrix_id", "seq", name="uq_raci_row_seq"),
    )
    op.create_table(
        "assignments",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("row_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("raci_rows.id"), nullable=False),
        sa.Column("person_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("persons.id"), nullable=False),
        sa.Column("raci_value", sa.Text, nullable=False),
        sa.UniqueConstraint("row_id", "person_id", name="uq_assignment"),
        sa.CheckConstraint("raci_value IN ('R','A','C','I','N')",
                           name="ck_assignment_value"),
    )
    op.create_index(
        "one_accountable", "assignments", ["row_id"], unique=True,
        postgresql_where=sa.text("raci_value = 'A'"))
    op.create_table(
        "raci_versions",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("matrix_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("raci_matrices.id"), nullable=False),
        sa.Column("version_no", sa.Integer, nullable=False),
        sa.Column("status", sa.Text, nullable=False,
                  server_default="published"),
        sa.Column("snapshot", postgresql.JSONB, nullable=False),
        sa.Column("snapshot_hash", sa.LargeBinary, nullable=False),
        sa.Column("published_by", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=True),
        sa.Column("published_at", sa.DateTime(timezone=True),
                  nullable=True),
        sa.Column("created_from_draft",
                  postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.UniqueConstraint("matrix_id", "version_no",
                            name="uq_version_no"),
        sa.CheckConstraint("status IN ('draft','published','superseded')",
                           name="ck_version_status"),
    )
    op.create_table(
        "raci_version_rows",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("version_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("raci_versions.id"), nullable=False),
        sa.Column("seq", sa.Integer, nullable=False),
        sa.Column("name", sa.Text, nullable=False),
        sa.UniqueConstraint("version_id", "seq", name="uq_vrow_seq"),
    )
    op.create_table(
        "raci_version_assignments",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("version_row_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("raci_version_rows.id"),
                  nullable=False),
        sa.Column("person_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("persons.id"), nullable=False),
        sa.Column("raci_value", sa.Text, nullable=False),
        sa.UniqueConstraint("version_row_id", "person_id",
                            name="uq_vassignment"),
        sa.CheckConstraint("raci_value IN ('R','A','C','I','N')",
                           name="ck_vassignment_value"),
    )
    op.create_index(
        "one_accountable_v", "raci_version_assignments",
        ["version_row_id"], unique=True,
        postgresql_where=sa.text("raci_value = 'A'"))
    op.create_table(
        "audit_events",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("actor_user_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=True),
        sa.Column("actor_role", sa.Text, nullable=True),
        sa.Column("action", sa.Text, nullable=False),
        sa.Column("entity_type", sa.Text, nullable=False),
        sa.Column("entity_id", postgresql.UUID(as_uuid=True),
                  nullable=False),
        sa.Column("before_ref", postgresql.JSONB, nullable=True),
        sa.Column("after_ref", postgresql.JSONB, nullable=True),
        sa.Column("request_id", sa.Text, nullable=True),
        sa.Column("prev_hash", sa.LargeBinary, nullable=True),
        sa.Column("row_hash", sa.LargeBinary, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now(), nullable=False),
    )
    op.create_index("ix_audit_entity", "audit_events",
                    ["entity_type", "entity_id"])
    op.create_index("ix_audit_actor", "audit_events", ["actor_user_id"])
    op.create_index("ix_audit_created", "audit_events", ["created_at"])

    # --- Immutability triggers (defense in depth under privileges) ---
    op.execute("""
        CREATE OR REPLACE FUNCTION immutable_row() RETURNS trigger AS $$
        BEGIN
            RAISE EXCEPTION 'immutable table: % not allowed', TG_OP;
        END; $$ LANGUAGE plpgsql;
    """)
    for tbl in ("audit_events", "raci_version_rows",
                "raci_version_assignments"):
        op.execute(
            f"CREATE TRIGGER {tbl}_no_update_delete BEFORE UPDATE OR DELETE "
            f"ON {tbl} FOR EACH ROW EXECUTE FUNCTION immutable_row()")
    # raci_versions: published rows immutable; only status/published_*
    # transitions allowed (published -> superseded).
    op.execute("""
        CREATE OR REPLACE FUNCTION raci_version_guard() RETURNS trigger AS $$
        BEGIN
            IF TG_OP = 'DELETE' THEN
                RAISE EXCEPTION 'immutable table: DELETE not allowed';
            END IF;
            IF OLD.status IN ('published','superseded') AND (
                NEW.snapshot IS DISTINCT FROM OLD.snapshot OR
                NEW.snapshot_hash IS DISTINCT FROM OLD.snapshot_hash OR
                NEW.version_no IS DISTINCT FROM OLD.version_no OR
                NEW.matrix_id IS DISTINCT FROM OLD.matrix_id) THEN
                RAISE EXCEPTION 'published version content is immutable';
            END IF;
            RETURN NEW;
        END; $$ LANGUAGE plpgsql;
    """)
    op.execute(
        "CREATE TRIGGER raci_versions_guard BEFORE UPDATE OR DELETE "
        "ON raci_versions FOR EACH ROW EXECUTE FUNCTION raci_version_guard()")

    # --- Least privilege: revoke writes on immutable tables from
    # the runtime role (runs as owner; role created by initdb) ---
    op.execute("REVOKE UPDATE, DELETE ON audit_events FROM raci_app")
    op.execute("REVOKE UPDATE, DELETE ON raci_version_rows FROM raci_app")
    op.execute(
        "REVOKE UPDATE, DELETE ON raci_version_assignments FROM raci_app")
    # raci_versions: app may UPDATE only status transitions — Postgres
    # can't column-restrict via REVOKE; trigger enforces content
    # immutability, UPDATE privilege retained for supersede flow.
    # Explicitly grant needed privileges (idempotent-ish).
    op.execute("GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES "
               "IN SCHEMA public TO raci_app")
    op.execute("GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public "
               "TO raci_app")


def downgrade() -> None:
    op.execute("DROP TRIGGER IF EXISTS raci_versions_guard "
               "ON raci_versions")
    op.execute("DROP TRIGGER IF EXISTS raci_version_assignments_no_update_delete "
               "ON raci_version_assignments")
    op.execute("DROP TRIGGER IF EXISTS raci_version_rows_no_update_delete "
               "ON raci_version_rows")
    op.execute("DROP TRIGGER IF EXISTS audit_events_no_update_delete "
               "ON audit_events")
    op.execute("DROP FUNCTION IF EXISTS raci_version_guard")
    op.execute("DROP FUNCTION IF EXISTS immutable_row")
    op.drop_table("audit_events")
    op.drop_table("raci_version_assignments")
    op.drop_table("raci_version_rows")
    op.drop_table("raci_versions")
    op.drop_index("one_accountable", table_name="assignments")
    op.drop_table("assignments")
    op.drop_table("raci_rows")
    op.drop_table("raci_matrices")
    op.drop_table("persons")
    op.drop_table("signatory_grants")
    op.drop_table("user_roles")
    op.drop_table("app_roles")
    op.drop_table("users")
    op.drop_table("projects")
    op.drop_table("organizations")
