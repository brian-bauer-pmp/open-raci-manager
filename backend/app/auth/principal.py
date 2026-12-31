"""Server-side principal resolution (AUTHZ_MODEL.md).

A Principal is built ONLY from database state — never from
client-supplied claims. Roles carry optional scope narrowing
(Q2): scope_type 'org'|'project'|'matrix' with scope_id, or NULL
scope = global grant.
"""
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.tables import SignatoryGrant, User, UserRole

SCOPE_RANK = {"org": 1, "project": 2, "matrix": 3}


@dataclass(frozen=True)
class RoleGrant:
    code: str
    scope_type: str | None = None
    scope_id: uuid.UUID | None = None


@dataclass(frozen=True)
class SignatoryGrantView:
    scope_type: str
    scope_id: uuid.UUID | None
    valid_from: datetime
    valid_until: datetime
    revoked: bool


@dataclass(frozen=True)
class Principal:
    user_id: uuid.UUID
    display_name: str
    roles: tuple[RoleGrant, ...] = field(default_factory=tuple)
    signatory_grants: tuple[SignatoryGrantView, ...] = field(
        default_factory=tuple)

    def has_role(self, code: str) -> bool:
        return any(r.code == code for r in self.roles)


def _scope_covers(grant_scope_type: str | None,
                  grant_scope_id: uuid.UUID | None,
                  target_scope_type: str,
                  target_scope_id: uuid.UUID | None) -> bool:
    """Narrower-or-equal scope covers the target. Global (None)
    covers everything; org covers projects/matrices within that
    org chain (hierarchy resolved by caller passing concrete ids);
    equal type+id covers; anything else does not widen."""
    if grant_scope_type is None:
        return True
    if grant_scope_type == target_scope_type and grant_scope_id == target_scope_id:
        return True
    # An 'org' grant covers 'project'/'matrix' targets only when the
    # caller supplies the resolved ancestor ids — handled by
    # scope_allows() below via explicit ancestor expansion.
    return False


def scope_allows(grant: RoleGrant, target_scope_type: str,
                 target_scope_id: uuid.UUID | None,
                 ancestor_ids: set[tuple[str, uuid.UUID]] | None = None
                 ) -> bool:
    """Evaluate whether a role grant covers a target scope.

    ancestor_ids: set of (scope_type, scope_id) ancestors of the
    target resolved by the caller (e.g. a matrix's project and org).
    A grant covers the target if it is global, matches the target
    directly, or matches any ancestor (org grant covers project and
    matrix inside it). Never widens: a project grant does not cover
    the org or sibling projects."""
    if grant.scope_type is None:
        return True
    candidates = {(target_scope_type, target_scope_id)}
    if ancestor_ids:
        candidates |= ancestor_ids
    return any(grant.scope_type == t and grant.scope_id == tid
               for t, tid in candidates)


def load_principal(db: Session, user: User) -> Principal:
    roles = db.scalars(
        select(UserRole).where(UserRole.user_id == user.id)
    ).all()
    grants = db.scalars(
        select(SignatoryGrant).where(SignatoryGrant.user_id == user.id)
    ).all()
    now = datetime.now(timezone.utc)
    return Principal(
        user_id=user.id,
        display_name=user.display_name,
        roles=tuple(RoleGrant(r.role_code, r.scope_type, r.scope_id)
                    for r in roles),
        signatory_grants=tuple(
            SignatoryGrantView(g.scope_type, g.scope_id,
                               g.valid_from, g.valid_until,
                               g.revoked_at is not None)
            for g in grants),
    )


def active_signatory_grant(
        principal: Principal, scope_type: str,
        scope_id: uuid.UUID | None,
        ancestor_ids: set[tuple[str, uuid.UUID]] | None = None,
        now: datetime | None = None
        ) -> SignatoryGrantView | None:
    """Return a currently-valid, unrevoked grant covering scope.

    Same narrowing semantics as scope_allows: a grant covers the
    target when it is 'global', matches the target directly, or
    matches a resolved ancestor (e.g. an org-scoped grant covers a
    matrix inside that org). Never widens."""
    now = now or datetime.now(timezone.utc)
    candidates = {(scope_type, scope_id)}
    if ancestor_ids:
        candidates |= ancestor_ids
    for g in principal.signatory_grants:
        if g.revoked:
            continue
        if not (g.valid_from <= now < g.valid_until):
            continue
        if g.scope_type == "global":
            return g
        if any(g.scope_type == t and g.scope_id == tid
               for t, tid in candidates):
            return g
    return None
