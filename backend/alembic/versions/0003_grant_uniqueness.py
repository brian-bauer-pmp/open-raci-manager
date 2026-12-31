"""Signatory-grant uniqueness: NULL scope_id must not allow dupes.

Cycle-3 integrity fix: uq_signatory_grant (user_id, scope_type,
scope_id) treats NULL scope_id (global grants) as distinct under
Postgres default NULLS DISTINCT semantics, so duplicate GLOBAL
grants could coexist. Recreate the constraint with
NULLS NOT DISTINCT (PostgreSQL 15+; we run 16).

Revision ID: 0003
Revises: 0002
Create Date: 2026-12-31
"""
from alembic import op

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        "ALTER TABLE signatory_grants DROP CONSTRAINT "
        "uq_signatory_grant")
    op.execute(
        "ALTER TABLE signatory_grants ADD CONSTRAINT "
        "uq_signatory_grant UNIQUE NULLS NOT DISTINCT "
        "(user_id, scope_type, scope_id)")


def downgrade() -> None:
    op.execute(
        "ALTER TABLE signatory_grants DROP CONSTRAINT "
        "uq_signatory_grant")
    op.execute(
        "ALTER TABLE signatory_grants ADD CONSTRAINT "
        "uq_signatory_grant UNIQUE (user_id, scope_type, scope_id)")
