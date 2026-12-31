"""Foundation subset of DATA_MODEL_M02 (approved M02 planning).

Cycle 1 scope: organizations, projects, users/roles/scoped grants,
signatory grants, matrices/rows/persons/draft assignments,
immutable published versions, minimal audit events.
Ownership transfers, signatures, import/matching, preferences and
AI are intentionally absent (later cycles).
"""
import uuid
from datetime import datetime, timezone

from sqlalchemy import (
    BigInteger, Boolean, CheckConstraint, DateTime, ForeignKey,
    Index, Integer, String, Text, UniqueConstraint, Uuid,
    func, text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Organization(Base):
    __tablename__ = "organizations"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    parent_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("organizations.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now())


class Project(Base):
    __tablename__ = "projects"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    org_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("organizations.id"), nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(Text, nullable=False,
                                        default="active")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now())


class User(Base):
    __tablename__ = "users"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    email: Mapped[str] = mapped_column(Text, unique=True, nullable=False)
    display_name: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(Text, nullable=False,
                                        default="active")
    oidc_issuer: Mapped[str | None] = mapped_column(Text, nullable=True)
    oidc_subject: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(),
        onupdate=func.now())

    roles: Mapped[list["UserRole"]] = relationship(
        back_populates="user",
        foreign_keys="UserRole.user_id")


class AppRole(Base):
    """Exactly four application roles — U01..U04 only."""
    __tablename__ = "app_roles"
    code: Mapped[str] = mapped_column(Text, primary_key=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)


class UserRole(Base):
    """Role grant with optional scope narrowing (Q2/D-series):
    scope_type 'org'|'project'|'matrix' + scope_id; NULL = global."""
    __tablename__ = "user_roles"
    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id"), primary_key=True)
    role_code: Mapped[str] = mapped_column(
        Text, ForeignKey("app_roles.code"), primary_key=True)
    scope_type: Mapped[str | None] = mapped_column(Text, nullable=True)
    scope_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, nullable=True)
    granted_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id"), nullable=True)
    granted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now())

    user: Mapped[User] = relationship(
        back_populates="roles", foreign_keys=[user_id])


class SignatoryGrant(Base):
    """Independent scoped signatory authority (D3/G8): explicit,
    time-limited (90-day default), revocable, audited."""
    __tablename__ = "signatory_grants"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id"), nullable=False)
    scope_type: Mapped[str] = mapped_column(Text, nullable=False)
    scope_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, nullable=True)
    granted_by: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id"), nullable=False)
    granted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now())
    valid_from: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now())
    valid_until: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False)
    renewal_count: Mapped[int] = mapped_column(Integer, nullable=False,
                                               default=0)
    revoked_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True)
    revoked_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id"), nullable=True)
    revoke_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    __table_args__ = (
        UniqueConstraint("user_id", "scope_type", "scope_id",
                         name="uq_signatory_grant"),
    )


class RaciMatrix(Base):
    __tablename__ = "raci_matrices"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    project_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("projects.id"), nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(
        Text, nullable=False, default="draft")
    lock_version: Mapped[int] = mapped_column(
        Integer, nullable=False, default=1)  # optimistic concurrency
    created_by: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("users.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(),
        onupdate=func.now())


class RaciRow(Base):
    """Live draft rows (editable). Published truth lives in
    raci_version_rows/assignments."""
    __tablename__ = "raci_rows"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    matrix_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("raci_matrices.id"), nullable=False)
    seq: Mapped[int] = mapped_column(Integer, nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    __table_args__ = (UniqueConstraint("matrix_id", "seq",
                                       name="uq_raci_row_seq"),)


class Person(Base):
    """Assignable individual; may differ from a login user."""
    __tablename__ = "persons"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    display_name: Mapped[str] = mapped_column(Text, nullable=False)
    email: Mapped[str | None] = mapped_column(Text, nullable=True)
    user_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id"), nullable=True)


class Assignment(Base):
    """Draft assignments on live rows. Exactly one 'A' per row via
    partial unique index (D1 draft layer)."""
    __tablename__ = "assignments"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    row_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("raci_rows.id"), nullable=False)
    person_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("persons.id"), nullable=False)
    raci_value: Mapped[str] = mapped_column(
        Text, nullable=False)
    __table_args__ = (
        UniqueConstraint("row_id", "person_id", name="uq_assignment"),
        CheckConstraint("raci_value IN ('R','A','C','I','N')",
                        name="ck_assignment_value"),
        Index("one_accountable", "row_id", unique=True,
              postgresql_where=text("raci_value = 'A'")),
    )


class RaciVersion(Base):
    """Published immutable version. status transitions
    published -> superseded are allowed; content never changes."""
    __tablename__ = "raci_versions"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    matrix_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("raci_matrices.id"), nullable=False)
    version_no: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[str] = mapped_column(
        Text, nullable=False, default="published")
    snapshot: Mapped[dict] = mapped_column(JSONB, nullable=False)
    snapshot_hash: Mapped[bytes] = mapped_column(nullable=False)
    published_by: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id"), nullable=True)
    published_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True)
    created_from_draft: Mapped[uuid.UUID | None] = mapped_column(Uuid,
                                                              nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now())
    __table_args__ = (
        UniqueConstraint("matrix_id", "version_no",
                         name="uq_version_no"),
        CheckConstraint("status IN ('draft','published','superseded')",
                        name="ck_version_status"),
    )


class RaciVersionRow(Base):
    __tablename__ = "raci_version_rows"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    version_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("raci_versions.id"), nullable=False)
    seq: Mapped[int] = mapped_column(Integer, nullable=False)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    __table_args__ = (UniqueConstraint("version_id", "seq",
                                       name="uq_vrow_seq"),)


class RaciVersionAssignment(Base):
    """D1 published-version integrity boundary: exactly one 'A'
    per version_row, enforced by partial unique index."""
    __tablename__ = "raci_version_assignments"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    version_row_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("raci_version_rows.id"), nullable=False)
    person_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("persons.id"), nullable=False)
    raci_value: Mapped[str] = mapped_column(Text, nullable=False)
    __table_args__ = (
        UniqueConstraint("version_row_id", "person_id",
                         name="uq_vassignment"),
        CheckConstraint("raci_value IN ('R','A','C','I','N')",
                        name="ck_vassignment_value"),
        Index("one_accountable_v", "version_row_id", unique=True,
              postgresql_where=text("raci_value = 'A'")),
    )


class AuditEvent(Base):
    """Append-only audit (G6 hash-chain columns reserved; chain
    writer arrives in M06). INSERT-only enforced by trigger +
    revoked privileges."""
    __tablename__ = "audit_events"
    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True,
                                          default=uuid.uuid4)
    actor_user_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("users.id"), nullable=True)
    actor_role: Mapped[str | None] = mapped_column(Text, nullable=True)
    action: Mapped[str] = mapped_column(Text, nullable=False)
    entity_type: Mapped[str] = mapped_column(Text, nullable=False)
    entity_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False)
    before_ref: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    after_ref: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    request_id: Mapped[str | None] = mapped_column(Text, nullable=True)
    prev_hash: Mapped[bytes | None] = mapped_column(nullable=True)
    row_hash: Mapped[bytes | None] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(),
        nullable=False)
    __table_args__ = (
        Index("ix_audit_entity", "entity_type", "entity_id"),
        Index("ix_audit_actor", "actor_user_id"),
        Index("ix_audit_created", "created_at"),
    )
