"""Scope resolution for authorization (AUTHZ_MODEL Q2).

Resolves the ancestor chain of a scope target so that a grant at a
broader scope (e.g. org) covers narrower targets (project, matrix),
while never widening (a project grant never covers the org or
sibling projects). Used by admin endpoints to evaluate whether a
caller's U01 grant covers the scope they are administering.
"""
import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.tables import Organization, Project, RaciMatrix

SCOPE_TYPES = ("org", "project", "matrix")


def scope_ancestors(db: Session, scope_type: str,
                    scope_id: uuid.UUID
                    ) -> set[tuple[str, uuid.UUID]] | None:
    """Return the set of (scope_type, scope_id) ancestors of a target
    scope, EXCLUDING the target itself. Returns None if the target
    does not exist (caller should 404)."""
    if scope_type == "org":
        ancestors: set[tuple[str, uuid.UUID]] = set()
        org = db.get(Organization, scope_id)
        if org is None:
            return None
        cur = org.parent_id
        # Walk the org parent chain (cycle-safe via visited set).
        seen = {org.id}
        while cur is not None and cur not in seen:
            ancestors.add(("org", cur))
            seen.add(cur)
            parent = db.get(Organization, cur)
            cur = parent.parent_id if parent else None
        return ancestors
    if scope_type == "project":
        project = db.get(Project, scope_id)
        if project is None:
            return None
        ancestors = {("org", project.org_id)}
        org = db.get(Organization, project.org_id)
        if org is not None:
            cur = org.parent_id
            seen = {org.id}
            while cur is not None and cur not in seen:
                ancestors.add(("org", cur))
                seen.add(cur)
                parent = db.get(Organization, cur)
                cur = parent.parent_id if parent else None
        return ancestors
    if scope_type == "matrix":
        matrix = db.get(RaciMatrix, scope_id)
        if matrix is None:
            return None
        project = db.get(Project, matrix.project_id)
        if project is None:
            return None
        ancestors = {("project", project.id), ("org", project.org_id)}
        org = db.get(Organization, project.org_id)
        if org is not None:
            cur = org.parent_id
            seen = {org.id}
            while cur is not None and cur not in seen:
                ancestors.add(("org", cur))
                seen.add(cur)
                parent = db.get(Organization, cur)
                cur = parent.parent_id if parent else None
        return ancestors
    return set()


def scope_exists(db: Session, scope_type: str,
                 scope_id: uuid.UUID | None) -> bool:
    """Validate a scope target exists (for grant creation)."""
    if scope_type == "org":
        return scope_id is not None and db.get(
            Organization, scope_id) is not None
    if scope_type == "project":
        return scope_id is not None and db.get(
            Project, scope_id) is not None
    if scope_type == "matrix":
        return scope_id is not None and db.get(
            RaciMatrix, scope_id) is not None
    return scope_id is None  # 'global' carries no scope id


def covered_by_u01(principal, db: Session, scope_type: str,
                   scope_id: uuid.UUID | None) -> bool:
    """True when the principal holds a U01 grant covering the target
    scope. 'global' targets require a global (unscoped) U01 grant —
    a scoped admin can never mint global authority."""
    from app.auth.principal import scope_allows
    if scope_type in (None, "global"):
        return any(r.code == "U01" and r.scope_type is None
                   for r in principal.roles)
    ancestors = scope_ancestors(db, scope_type, scope_id)
    if ancestors is None:
        return False
    return any(
        r.code == "U01"
        and scope_allows(r, scope_type, scope_id, ancestors)
        for r in principal.roles)
