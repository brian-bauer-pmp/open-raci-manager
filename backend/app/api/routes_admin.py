"""User / role / signatory-grant administration foundations (C3).

Server-authorized management APIs per API_CONTRACTS
(/users, /users/{id}/roles, /signatory-grants). All authority is
evaluated server-side from the DB-loaded Principal — client claims
are never trusted. U01 administrative authority is evaluated at the
RELEVANT SCOPE: a scoped U01 grant may administer only scopes it
covers; global resources (user directory, global grants) require a
global U01 grant. Granting U01 never widens beyond the grantor's own
coverage.

Signatory grants (G8/D3): 90-day hard cap from granted_at;
renewals only inside that window; extensions beyond 90 days require
independent authorization — the approver roster is an OPEN Brian
decision, so that path fails CLOSED (422) rather than inventing an
approver. No transfer routing/signing workflow here (M06).
"""
import re
import uuid
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_principal
from app.api.errors import ApiError
from app.auth.principal import Principal
from app.auth.scope import covered_by_u01, scope_exists
from app.models.tables import (
    AppRole, AuditEvent, SignatoryGrant, User, UserRole,
)

router = APIRouter(prefix="/api/v1", tags=["admin"])

MAX_GRANT_DAYS = 90  # D3/G8 approved default; extensions BLOCKED
VALID_STATUSES = ("active", "suspended", "disabled")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _actor_role(principal: Principal) -> str | None:
    codes = sorted({r.code for r in principal.roles})
    return ",".join(codes) if codes else None


def _audit(db: Session, principal: Principal, action: str,
           entity_type: str, entity_id: uuid.UUID,
           before: dict | None = None,
           after: dict | None = None) -> None:
    db.add(AuditEvent(
        actor_user_id=principal.user_id,
        actor_role=_actor_role(principal), action=action,
        entity_type=entity_type, entity_id=entity_id,
        before_ref=before, after_ref=after))


def _audit_denied(db: Session, principal: Principal,
                  attempted: str, entity_type: str,
                  entity_id: uuid.UUID, reason: str) -> None:
    """Record a denied privileged attempt, then let caller raise.
    Committed immediately so the denial survives the exception;
    entity_id is the target resource when known, else the actor
    (entity_type='access' marks endpoint-level denials)."""
    db.add(AuditEvent(
        actor_user_id=principal.user_id,
        actor_role=_actor_role(principal),
        action=f"{attempted}.denied", entity_type=entity_type,
        entity_id=entity_id,
        after_ref={"reason": reason}))
    db.commit()


def _deny(db: Session, principal: Principal, attempted: str,
          entity_type: str, entity_id: uuid.UUID, reason: str,
          status: int = 403) -> None:
    _audit_denied(db, principal, attempted, entity_type, entity_id,
                  reason)
    if status == 403:
        from app.auth.permissions import Forbidden
        raise Forbidden(reason)
    raise ApiError(status, reason)


def _user_out(db: Session, u: User) -> dict:
    roles = db.scalars(
        select(UserRole).where(UserRole.user_id == u.id)).all()
    return {"id": str(u.id), "email": u.email,
            "display_name": u.display_name, "status": u.status,
            "roles": [{"role_code": r.role_code,
                       "scope_type": r.scope_type,
                       "scope_id": (str(r.scope_id)
                                    if r.scope_id else None)}
                      for r in roles]}


def _has_global_u01(principal: Principal) -> bool:
    return any(r.code == "U01" and r.scope_type is None
               for r in principal.roles)


def _require_global_u01(principal: Principal, db: Session,
                        attempted: str, entity_type: str,
                        entity_id: uuid.UUID) -> None:
    if not _has_global_u01(principal):
        _deny(db, principal, attempted, entity_type, entity_id,
              "Requires global role U01")


def _require_scope_admin(principal: Principal, db: Session,
                         scope_type: str | None,
                         scope_id: uuid.UUID | None,
                         attempted: str, entity_type: str,
                         entity_id: uuid.UUID) -> None:
    """Caller must hold U01 covering the administered scope.
    'global'/None targets require a global U01 grant."""
    if scope_type in (None, "global"):
        _require_global_u01(principal, db, attempted,
                            entity_type, entity_id)
        return
    if not covered_by_u01(principal, db, scope_type, scope_id):
        _deny(db, principal, attempted, entity_type, entity_id,
              "U01 grant does not cover target scope")


# ---------------------------------------------------------------- users

class UserCreate(BaseModel):
    email: str = Field(min_length=3, max_length=320)
    display_name: str = Field(min_length=1, max_length=200)


class UserPatch(BaseModel):
    display_name: str | None = Field(default=None, min_length=1,
                                     max_length=200)
    status: str | None = None


class RoleGrantBody(BaseModel):
    role_code: str = Field(min_length=2, max_length=8)
    # null/'global' = global grant; otherwise org/project/matrix + id
    scope_type: str | None = None
    scope_id: uuid.UUID | None = None


@router.get("/users")
def list_users(principal: Principal = Depends(get_principal),
               db: Session = Depends(get_db),
               limit: int = Query(50, ge=1, le=200),
               offset: int = Query(0, ge=0)) -> dict:
    """User directory is a global resource -> global U01 only."""
    _require_global_u01(principal, db, "user.list", "access",
                        principal.user_id)
    users = db.scalars(
        select(User).order_by(User.email)
        .offset(offset).limit(limit)).all()
    total = db.scalar(select(func.count(User.id)))
    return {"items": [_user_out(db, u) for u in users],
            "total": total or 0, "limit": limit, "offset": offset}


@router.post("/users", status_code=201)
def create_user(body: UserCreate,
                principal: Principal = Depends(get_principal),
                db: Session = Depends(get_db)) -> dict:
    _require_global_u01(principal, db, "user.create", "access",
                        principal.user_id)
    email = body.email.strip().lower()
    if not EMAIL_RE.match(email):
        raise ApiError(422, "Invalid email address")
    if db.scalar(select(User).where(User.email == email)):
        raise ApiError(409, "User with this email already exists")
    u = User(email=email, display_name=body.display_name.strip())
    db.add(u)
    try:
        db.flush()  # populate uuid PK before audit entity_id
    except IntegrityError:
        db.rollback()
        raise ApiError(409, "User with this email already exists")
    _audit(db, principal, "user.create", "user", u.id,
           after={"email": email})
    db.commit()
    db.refresh(u)
    return _user_out(db, u)


@router.get("/users/{user_id}")
def get_user(user_id: uuid.UUID,
             principal: Principal = Depends(get_principal),
             db: Session = Depends(get_db)) -> dict:
    _require_global_u01(principal, db, "user.get", "user", user_id)
    u = db.get(User, user_id)
    if u is None:
        raise ApiError(404, "User not found")
    return _user_out(db, u)


@router.patch("/users/{user_id}")
def patch_user(user_id: uuid.UUID, body: UserPatch,
               principal: Principal = Depends(get_principal),
               db: Session = Depends(get_db)) -> dict:
    _require_global_u01(principal, db, "user.update", "user",
                        user_id)
    u = db.get(User, user_id)
    if u is None:
        raise ApiError(404, "User not found")
    if body.status is not None and body.status not in VALID_STATUSES:
        raise ApiError(422, f"status must be one of {VALID_STATUSES}")
    before = {"display_name": u.display_name, "status": u.status}
    if body.display_name is not None:
        u.display_name = body.display_name.strip()
    if body.status is not None:
        u.status = body.status
    _audit(db, principal, "user.update", "user", u.id,
           before=before,
           after={"display_name": u.display_name, "status": u.status})
    db.commit()
    db.refresh(u)
    return _user_out(db, u)


@router.post("/users/{user_id}/roles", status_code=201)
def grant_role(user_id: uuid.UUID, body: RoleGrantBody,
               principal: Principal = Depends(get_principal),
               db: Session = Depends(get_db)) -> dict:
    """Grant an application role at a scope. The grantor's U01 must
    cover the target scope — scoped admins cannot mint authority
    outside (or above) their own coverage."""
    target = db.get(User, user_id)
    if target is None:
        raise ApiError(404, "User not found")
    role = db.get(AppRole, body.role_code)
    if role is None:
        raise ApiError(422, f"Unknown role {body.role_code!r} "
                     "(U01–U04 only)")
    scope_type = body.scope_type
    if scope_type in (None, "global"):
        if body.scope_id is not None:
            raise ApiError(422, "scope_id not allowed for global grant")
        scope_type, scope_id = None, None
    else:
        scope_id = body.scope_id
        if scope_type not in ("org", "project", "matrix"):
            raise ApiError(422, "scope_type must be org|project|matrix")
        if scope_id is None:
            raise ApiError(422, "scope_id required for scoped grant")
        if not scope_exists(db, scope_type, scope_id):
            raise ApiError(404, "Scope target not found")
    _require_scope_admin(principal, db, scope_type, scope_id,
                         "user_role.grant", "user", user_id)
    # Migration 0004 allows the same role at multiple distinct
    # scopes; uq_user_role_scope NULLS NOT DISTINCT still rejects
    # exact duplicates (incl. duplicate global grants).
    gr = UserRole(user_id=user_id, role_code=body.role_code,
                  scope_type=scope_type, scope_id=scope_id,
                  granted_by=principal.user_id)
    db.add(gr)
    _audit(db, principal, "user_role.grant", "user", user_id,
           after={"role_code": body.role_code,
                  "scope_type": scope_type,
                  "scope_id": str(scope_id) if scope_id else None})
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ApiError(409, "Role already granted to user")
    return {"user_id": str(user_id), "role_code": body.role_code,
            "scope_type": scope_type,
            "scope_id": str(scope_id) if scope_id else None}


# ------------------------------------------------- signatory grants

class GrantCreate(BaseModel):
    user_id: uuid.UUID
    scope_type: str = Field(pattern="^(global|org|project|matrix)$")
    scope_id: uuid.UUID | None = None
    valid_until: datetime | None = None


class RevokeBody(BaseModel):
    reason: str = Field(min_length=1, max_length=500)


def _grant_out(g: SignatoryGrant) -> dict:
    return {"id": str(g.id), "user_id": str(g.user_id),
            "scope_type": g.scope_type,
            "scope_id": str(g.scope_id) if g.scope_id else None,
            "granted_by": str(g.granted_by),
            "valid_from": g.valid_from.isoformat(),
            "valid_until": g.valid_until.isoformat(),
            "renewal_count": g.renewal_count,
            "revoked": g.revoked_at is not None,
            "revoked_at": (g.revoked_at.isoformat()
                           if g.revoked_at else None)}


def _grant_covered(principal: Principal, db: Session,
                   g: SignatoryGrant) -> bool:
    st = None if g.scope_type == "global" else g.scope_type
    sid = None if g.scope_type == "global" else g.scope_id
    return covered_by_u01(principal, db, st, sid)


@router.get("/signatory-grants")
def list_grants(principal: Principal = Depends(get_principal),
                db: Session = Depends(get_db),
                user_id: uuid.UUID | None = None,
                scope_type: str | None = None,
                limit: int = Query(50, ge=1, le=200),
                offset: int = Query(0, ge=0)) -> dict:
    """U01 sees only grants inside their own coverage — a scoped
    admin cannot enumerate authority outside their scope."""
    if not any(r.code == "U01" for r in principal.roles):
        _deny(db, principal, "signatory_grant.list", "access",
              principal.user_id, "Requires role U01")
    q = select(SignatoryGrant).order_by(SignatoryGrant.granted_at)
    if user_id:
        q = q.where(SignatoryGrant.user_id == user_id)
    if scope_type:
        q = q.where(SignatoryGrant.scope_type == scope_type)
    visible = [g for g in db.scalars(q).all()
               if _grant_covered(principal, db, g)]
    return {"items": [_grant_out(g)
                      for g in visible[offset:offset + limit]],
            "total": len(visible), "limit": limit, "offset": offset}


@router.post("/signatory-grants", status_code=201)
def create_grant(body: GrantCreate,
                 principal: Principal = Depends(get_principal),
                 db: Session = Depends(get_db)) -> dict:
    target = db.get(User, body.user_id)
    if target is None:
        raise ApiError(404, "User not found")
    if body.user_id == principal.user_id:
        _deny(db, principal, "signatory_grant.create", "user",
              body.user_id, "Self-grant prohibited (D3/G8)")
    st = None if body.scope_type == "global" else body.scope_type
    sid = None if body.scope_type == "global" else body.scope_id
    if st is not None:
        if sid is None:
            raise ApiError(422, "scope_id required for scoped grant")
        if not scope_exists(db, st, sid):
            raise ApiError(404, "Scope target not found")
    _require_scope_admin(principal, db, st, sid,
                         "signatory_grant.create", "user",
                         body.user_id)
    now = datetime.now(timezone.utc)
    cap = now + timedelta(days=MAX_GRANT_DAYS)
    valid_until = body.valid_until or cap
    if valid_until.tzinfo is None:
        valid_until = valid_until.replace(tzinfo=timezone.utc)
    if valid_until <= now:
        raise ApiError(422, "valid_until must be in the future")
    if valid_until > cap:
        # G8: >90-day validity requires independent authorization;
        # approver roster is OPEN -> fail closed, do not invent one.
        _deny(db, principal, "signatory_grant.create", "user",
              body.user_id,
              "Grant exceeds the 90-day cap; extensions beyond "
              "90 days require independent authorization — "
              "approver roster unresolved (BLOCKED)",
              status=422)
    g = SignatoryGrant(user_id=body.user_id,
                       scope_type=body.scope_type, scope_id=sid,
                       granted_by=principal.user_id,
                       valid_from=now, valid_until=valid_until)
    db.add(g)
    try:
        db.flush()  # populate server defaults before audit snapshot
    except IntegrityError:
        db.rollback()
        raise ApiError(409, "An active grant already exists for this "
                     "user and scope")
    _audit(db, principal, "signatory_grant.create", "signatory_grant",
           g.id, after=_grant_out(g))
    db.commit()
    db.refresh(g)
    return _grant_out(g)


@router.post("/signatory-grants/{grant_id}/revoke")
def revoke_grant(grant_id: uuid.UUID, body: RevokeBody,
                 principal: Principal = Depends(get_principal),
                 db: Session = Depends(get_db)) -> dict:
    g = db.get(SignatoryGrant, grant_id)
    if g is None:
        raise ApiError(404, "Grant not found")
    if g.revoked_at is not None:
        raise ApiError(409, "Grant already revoked")
    if not _grant_covered(principal, db, g):
        _deny(db, principal, "signatory_grant.revoke",
              "signatory_grant", g.id,
              "U01 grant does not cover grant scope")
    before = _grant_out(g)
    g.revoked_at = datetime.now(timezone.utc)
    g.revoked_by = principal.user_id
    g.revoke_reason = body.reason
    _audit(db, principal, "signatory_grant.revoke", "signatory_grant",
           g.id, before=before, after=_grant_out(g))
    db.commit()
    db.refresh(g)
    return _grant_out(g)


@router.post("/signatory-grants/{grant_id}/renew")
def renew_grant(grant_id: uuid.UUID,
                principal: Principal = Depends(get_principal),
                db: Session = Depends(get_db)) -> dict:
    """Renew within the approved 90-day window only (G8). Self-renewal
    prohibited; renewal beyond granted_at+90d fails CLOSED pending
    the independent-approver roster (OPEN Brian decision)."""
    g = db.get(SignatoryGrant, grant_id)
    if g is None:
        raise ApiError(404, "Grant not found")
    if g.revoked_at is not None:
        raise ApiError(409, "Cannot renew a revoked grant")
    if g.user_id == principal.user_id:
        _deny(db, principal, "signatory_grant.renew",
              "signatory_grant", g.id,
              "Self-renewal prohibited (D3/G8)")
    if not _grant_covered(principal, db, g):
        _deny(db, principal, "signatory_grant.renew",
              "signatory_grant", g.id,
              "U01 grant does not cover grant scope")
    now = datetime.now(timezone.utc)
    granted_at = g.granted_at
    if granted_at.tzinfo is None:
        granted_at = granted_at.replace(tzinfo=timezone.utc)
    cap = granted_at + timedelta(days=MAX_GRANT_DAYS)
    if now >= cap:
        _deny(db, principal, "signatory_grant.renew",
              "signatory_grant", g.id,
              "Grant is beyond the 90-day window; extensions "
              "require independent authorization — approver "
              "roster unresolved (BLOCKED)",
              status=422)
    new_until = min(now + timedelta(days=MAX_GRANT_DAYS), cap)
    if new_until <= g.valid_until:
        raise ApiError(409, "Renewal would not extend validity")
    before = _grant_out(g)
    g.valid_until = new_until
    g.renewal_count += 1
    _audit(db, principal, "signatory_grant.renew", "signatory_grant",
           g.id, before=before, after=_grant_out(g))
    db.commit()
    db.refresh(g)
    return _grant_out(g)
