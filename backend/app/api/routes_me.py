"""Self-service endpoints: /me identity and own preferences
(API_CONTRACTS: any authenticated principal)."""
import uuid

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_principal
from app.api.errors import ApiError
from app.auth.principal import Principal
from app.models.tables import AuditEvent, User, UserPreference

router = APIRouter(prefix="/api/v1", tags=["me"])

MAX_STR = 50
FONT_SIZES = ("small", "medium", "large", "x-large")  # ck_pref_font_size


def _prefs_out(p: UserPreference | None) -> dict:
    if p is None:
        return {"theme": None, "color_scheme": None,
                "font_size": None, "high_contrast": False,
                "reduced_motion": False}
    return {"theme": p.theme, "color_scheme": p.color_scheme,
            "font_size": p.font_size,
            "high_contrast": p.high_contrast,
            "reduced_motion": p.reduced_motion}


@router.get("/me")
def me(principal: Principal = Depends(get_principal),
       db: Session = Depends(get_db)) -> dict:
    u = db.get(User, principal.user_id)
    if u is None:
        raise ApiError(401, "Unknown principal")
    prefs = db.get(UserPreference, principal.user_id)
    return {
        "id": str(u.id), "email": u.email,
        "display_name": u.display_name, "status": u.status,
        "roles": [{"role_code": r.code, "scope_type": r.scope_type,
                   "scope_id": (str(r.scope_id)
                                if r.scope_id else None)}
                  for r in principal.roles],
        "signatory_grants": [
            {"scope_type": g.scope_type,
             "scope_id": (str(g.scope_id) if g.scope_id else None),
             "valid_from": g.valid_from.isoformat(),
             "valid_until": g.valid_until.isoformat(),
             "revoked": g.revoked}
            for g in principal.signatory_grants],
        "preferences": _prefs_out(prefs)}


class PrefsBody(BaseModel):
    theme: str | None = Field(default=None, max_length=MAX_STR)
    color_scheme: str | None = Field(default=None, max_length=MAX_STR)
    font_size: str | None = Field(default=None, max_length=MAX_STR)
    high_contrast: bool | None = None
    reduced_motion: bool | None = None


def _load_or_create_prefs(db: Session, user_id: uuid.UUID
                          ) -> UserPreference:
    p = db.get(UserPreference, user_id)
    if p is None:
        p = UserPreference(user_id=user_id, high_contrast=False,
                           reduced_motion=False)
        db.add(p)
        db.flush()
    return p


@router.get("/me/preferences")
def get_preferences(principal: Principal = Depends(get_principal),
                    db: Session = Depends(get_db)) -> dict:
    return _prefs_out(db.get(UserPreference, principal.user_id))


@router.put("/me/preferences")
def put_preferences(body: PrefsBody,
                    principal: Principal = Depends(get_principal),
                    db: Session = Depends(get_db)) -> dict:
    """Partial upsert of the caller's own preferences (contract PUT
    /me/preferences). Only provided fields change; null clears a
    nullable field."""
    if (body.font_size is not None
            and body.font_size not in FONT_SIZES):
        raise ApiError(422, f"font_size must be one of {FONT_SIZES}")
    p = _load_or_create_prefs(db, principal.user_id)
    before = _prefs_out(p)
    provided = body.model_fields_set
    for f in ("theme", "color_scheme", "font_size",
              "high_contrast", "reduced_motion"):
        if f in provided:
            setattr(p, f, getattr(body, f))
    if provided:
        db.add(AuditEvent(
            actor_user_id=principal.user_id,
            actor_role=",".join(sorted({r.code for r in
                                        principal.roles})) or None,
            action="preferences.update", entity_type="user",
            entity_id=principal.user_id,
            before_ref=before, after_ref=_prefs_out(p)))
    db.commit()
    db.refresh(p)
    return _prefs_out(p)
