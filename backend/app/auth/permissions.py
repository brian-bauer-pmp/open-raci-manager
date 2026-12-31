"""Server-side authorization checks. All decisions derive from the
DB-loaded Principal; client claims are never authority."""
import uuid

from fastapi import HTTPException

from app.auth.principal import Principal, active_signatory_grant


class Forbidden(HTTPException):
    def __init__(self, detail: str = "Forbidden"):
        super().__init__(status_code=403, detail=detail)


def require_role(principal: Principal, code: str) -> None:
    """Require an unrestricted (global) grant of `code`. Scoped-only
    grants do NOT satisfy global requirements — callers needing
    scope-aware checks use require_role_in_scope()."""
    if not any(r.code == code and r.scope_type is None
               for r in principal.roles):
        raise Forbidden(f"Requires role {code}")


def require_any_role(principal: Principal, *codes: str) -> None:
    if not any(r.code in codes and r.scope_type is None
               for r in principal.roles):
        raise Forbidden(f"Requires one of roles {codes}")


def require_signatory(principal: Principal, scope_type: str,
                      scope_id: uuid.UUID | None,
                      ancestor_ids: set[tuple[str, uuid.UUID]]
                      | None = None) -> None:
    """Require an active, unexpired, unrevoked signatory grant
    covering the scope (D3/G8 evaluated server-side per request).
    ancestor_ids mirrors scope_allows: org-scoped grants cover
    descendant project/matrix targets; never widens."""
    if active_signatory_grant(
            principal, scope_type, scope_id,
            ancestor_ids=ancestor_ids) is None:
        raise Forbidden("No active signatory grant for scope")


def separation_of_duties(user_id: uuid.UUID, other_user_id: uuid.UUID,
                         action: str) -> None:
    """Generic SoD guard: actor may not act on behalf of / approve
    their own request."""
    if user_id == other_user_id:
        raise Forbidden(f"Separation of duties: cannot {action} own request")
