"""Ownership-transfer foundation entities (Cycle 2).

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-31
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # --- Approval policies (configurable quorum; G1 defaults) ---
    op.create_table(
        "approval_policies",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("scope_type", sa.Text, nullable=False),
        sa.Column("scope_id", postgresql.UUID(as_uuid=True),
                  nullable=True),
        sa.Column("min_primary_signatories", sa.Integer, nullable=False,
                  server_default="1"),
        sa.Column("min_secondary_signatories", sa.Integer, nullable=False,
                  server_default="0"),
        sa.Column("owner_acceptance_required", sa.Boolean,
                  nullable=False, server_default=sa.true()),
        sa.Column("effective_from", sa.DateTime(timezone=True),
                  nullable=True),
        sa.Column("effective_until", sa.DateTime(timezone=True),
                  nullable=True),
        sa.Column("created_by", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.CheckConstraint("scope_type IN "
                           "('global','org','project','matrix')",
                           name="ck_policy_scope"),
        sa.CheckConstraint("min_primary_signatories >= 0",
                           name="ck_policy_primary"),
        sa.CheckConstraint("min_secondary_signatories >= 0",
                           name="ck_policy_secondary"),
    )

    # --- Ownership transfers ---
    op.create_table(
        "ownership_transfers",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("row_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("raci_rows.id"), nullable=False),
        sa.Column("from_person_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("persons.id"), nullable=False),
        sa.Column("to_person_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("persons.id"), nullable=False),
        sa.Column("status", sa.Text, nullable=False,
                  server_default="draft"),
        sa.Column("current_revision", sa.Integer, nullable=False,
                  server_default="1"),
        sa.Column("created_by", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.CheckConstraint(
            "status IN ('draft','submitted','pending_approval',"
            "'approved','rejected','returned','canceled','superseded')",
            name="ck_transfer_status"),
        sa.CheckConstraint("current_revision >= 1",
                           name="ck_transfer_revision"),
        sa.CheckConstraint("from_person_id <> to_person_id",
                           name="ck_transfer_distinct_persons"),
    )
    op.create_index("ix_transfers_status", "ownership_transfers",
                    ["status"])
    op.create_index("ix_transfers_row", "ownership_transfers", ["row_id"])

    # --- Approval requests: one per (transfer, revision) ---
    op.create_table(
        "approval_requests",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("transfer_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("ownership_transfers.id"),
                  nullable=False),
        sa.Column("revision", sa.Integer, nullable=False),
        sa.Column("required_signatory_ids",
                  postgresql.ARRAY(postgresql.UUID(as_uuid=True)),
                  nullable=False, server_default="{}"),
        sa.Column("owner_accept_required", sa.Boolean, nullable=False,
                  server_default=sa.true()),
        sa.Column("status", sa.Text, nullable=False,
                  server_default="pending"),
        sa.Column("routed_by", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=True),
        sa.Column("routed_at", sa.DateTime(timezone=True),
                  nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.UniqueConstraint("transfer_id", "revision",
                            name="uq_request_revision"),
        sa.UniqueConstraint("id", "revision", name="uq_request_id_rev"),
        sa.CheckConstraint("revision >= 1", name="ck_request_revision"),
        sa.CheckConstraint(
            "status IN ('pending','approved','rejected','returned',"
            "'superseded','canceled')", name="ck_request_status"),
    )

    # --- Signatures: composite FK binds EXACT request revision ---
    op.create_table(
        "signatures",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("approval_request_id", postgresql.UUID(as_uuid=True),
                  nullable=False),
        sa.Column("revision", sa.Integer, nullable=False),
        sa.Column("signatory_user_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=False),
        sa.Column("signatory_grant_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("signatory_grants.id"), nullable=True),
        sa.Column("decision", sa.Text, nullable=False),
        sa.Column("comment", sa.Text, nullable=True),
        sa.Column("signed_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.ForeignKeyConstraint(
            ["approval_request_id", "revision"],
            ["approval_requests.id", "approval_requests.revision"],
            name="fk_signature_exact_revision"),
        sa.UniqueConstraint("approval_request_id", "signatory_user_id",
                            name="uq_signature"),
        sa.CheckConstraint(
            "decision IN ('approve','reject','return','accept')",
            name="ck_signature_decision"),
    )
    op.create_index("ix_signatures_request", "signatures",
                    ["approval_request_id"])

    # --- Admin reassignments (PR-22 independence at DB CHECK) ---
    op.create_table(
        "admin_reassignments",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("row_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("raci_rows.id"), nullable=False),
        sa.Column("from_person_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("persons.id"), nullable=False),
        sa.Column("to_person_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("persons.id"), nullable=False),
        sa.Column("initiated_by", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=False),
        sa.Column("authorized_by", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), nullable=False),
        sa.Column("reason", sa.Text, nullable=False),
        sa.Column("audit_event_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("audit_events.id"), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.CheckConstraint("initiated_by <> authorized_by",
                           name="ck_adminreassign_independent"),
        sa.CheckConstraint("from_person_id <> to_person_id",
                           name="ck_adminreassign_distinct"),
    )

    # --- User preferences ---
    op.create_table(
        "user_preferences",
        sa.Column("user_id", postgresql.UUID(as_uuid=True),
                  sa.ForeignKey("users.id"), primary_key=True),
        sa.Column("theme", sa.Text, nullable=True),
        sa.Column("color_scheme", sa.Text, nullable=True),
        sa.Column("font_size", sa.Text, nullable=True),
        sa.Column("high_contrast", sa.Boolean, nullable=False,
                  server_default=sa.false()),
        sa.Column("reduced_motion", sa.Boolean, nullable=False,
                  server_default=sa.false()),
        sa.Column("updated_at", sa.DateTime(timezone=True),
                  server_default=sa.func.now()),
        sa.CheckConstraint("font_size IN ('small','medium','large',"
                           "'x-large')", name="ck_pref_font_size"),
    )

    # --- Signatory grants: no self-grant at DB boundary ---
    op.create_check_constraint(
        "ck_signatory_no_self_grant", "signatory_grants",
        "user_id <> granted_by")

    # --- approval_requests: status-only updates once routed ---
    op.execute("""
        CREATE OR REPLACE FUNCTION approval_request_guard()
        RETURNS trigger AS $$
        BEGIN
            IF TG_OP = 'DELETE' THEN
                RAISE EXCEPTION 'approval_requests: DELETE not allowed';
            END IF;
            -- Only status may change; all other columns frozen.
            IF (to_jsonb(NEW) - 'status') IS DISTINCT FROM
               (to_jsonb(OLD) - 'status') THEN
                RAISE EXCEPTION
                  'approval_requests: only status transitions allowed';
            END IF;
            RETURN NEW;
        END; $$ LANGUAGE plpgsql;
    """)
    op.execute(
        "CREATE TRIGGER approval_requests_guard BEFORE UPDATE OR DELETE "
        "ON approval_requests FOR EACH ROW "
        "EXECUTE FUNCTION approval_request_guard()")

    # --- signatures: INSERT-only (reuse immutable_row) ---
    op.execute(
        "CREATE TRIGGER signatures_no_update_delete BEFORE UPDATE OR "
        "DELETE ON signatures FOR EACH ROW "
        "EXECUTE FUNCTION immutable_row()")

    # --- Least privilege ---
    op.execute("REVOKE UPDATE, DELETE ON signatures FROM raci_app")
    # approval_requests keep UPDATE for status transitions; the
    # trigger enforces column freeze. DELETE already revoked by
    # trigger; revoke explicitly too.
    op.execute("REVOKE DELETE ON approval_requests FROM raci_app")
    op.execute("GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES "
               "IN SCHEMA public TO raci_app")
    op.execute("REVOKE UPDATE, DELETE ON signatures FROM raci_app")


def downgrade() -> None:
    op.execute("DROP TRIGGER IF EXISTS signatures_no_update_delete "
               "ON signatures")
    op.execute("DROP TRIGGER IF EXISTS approval_requests_guard "
               "ON approval_requests")
    op.execute("DROP FUNCTION IF EXISTS approval_request_guard")
    op.drop_constraint("ck_signatory_no_self_grant",
                       "signatory_grants", type_="check")
    op.drop_table("user_preferences")
    op.drop_table("admin_reassignments")
    op.drop_table("signatures")
    op.drop_table("approval_requests")
    op.drop_table("ownership_transfers")
    op.drop_table("approval_policies")
