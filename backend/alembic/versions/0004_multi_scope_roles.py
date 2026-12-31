"""Multiple scoped role grants per (user, role) — Brian decision A2.

Cycle-3 limitation removed: user_roles PK was (user_id, role_code),
forcing one scope per role per user. PK columns cannot be nullable,
so the new shape is a surrogate `id` PK plus
UNIQUE NULLS NOT DISTINCT (user_id, role_code, scope_type, scope_id)
— allowing the same role at DISTINCT scopes while still rejecting
duplicates, including duplicate GLOBAL grants (both scope columns
NULL). NULLS NOT DISTINCT requires PostgreSQL 15+; we run 16.

Also adds a consistency CHECK: scope_type and scope_id must both be
NULL (global) or both be set (scoped) — no half-scoped grants.

Preserves existing grants; downgrade restores the Cycle-3 composite
PK and fails loudly if multi-scope duplicates would violate it
(expected — rollback is for pre-Cycle-4 data).

Revision ID: 0004
Revises: 0003
Create Date: 2026-12-31
"""
from alembic import op

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        "ALTER TABLE user_roles ADD COLUMN id uuid")
    op.execute(
        "UPDATE user_roles SET id = gen_random_uuid() "
        "WHERE id IS NULL")
    op.execute(
        "ALTER TABLE user_roles ALTER COLUMN id SET NOT NULL")
    op.execute(
        "ALTER TABLE user_roles DROP CONSTRAINT user_roles_pkey")
    op.execute(
        "ALTER TABLE user_roles ADD CONSTRAINT user_roles_pkey "
        "PRIMARY KEY (id)")
    op.execute(
        "ALTER TABLE user_roles ADD CONSTRAINT uq_user_role_scope "
        "UNIQUE NULLS NOT DISTINCT "
        "(user_id, role_code, scope_type, scope_id)")
    op.execute(
        "ALTER TABLE user_roles ADD CONSTRAINT ck_user_role_scope_pair "
        "CHECK ((scope_type IS NULL AND scope_id IS NULL) OR "
        "(scope_type IS NOT NULL AND scope_id IS NOT NULL))")


def downgrade() -> None:
    op.execute(
        "ALTER TABLE user_roles DROP CONSTRAINT ck_user_role_scope_pair")
    op.execute(
        "ALTER TABLE user_roles DROP CONSTRAINT uq_user_role_scope")
    op.execute(
        "ALTER TABLE user_roles DROP CONSTRAINT user_roles_pkey")
    # Restores Cycle-3 semantics; fails if multi-scope rows exist —
    # that is the correct loud failure, not silent privilege change.
    op.execute(
        "ALTER TABLE user_roles ADD CONSTRAINT user_roles_pkey "
        "PRIMARY KEY (user_id, role_code)")
    op.execute("ALTER TABLE user_roles DROP COLUMN id")
