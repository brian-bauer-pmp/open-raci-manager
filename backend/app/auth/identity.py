"""Identity providers (D4/Q1): provider-neutral interface.

- DevelopmentIdentityProvider: isolated local dev accounts via a
  configurable header. ACTIVE ONLY when APP_ENV=development AND
  AUTH_LOCAL_ACCOUNTS=true; config validation refuses startup in
  deployed environments with local accounts enabled.
- OIDC provider: interface stub for M06+ — contract defined,
  implementation deferred pending IdP selection (vendor-neutral).
"""
import uuid
from typing import Protocol

from fastapi import HTTPException, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import Settings
from app.models.tables import User


class IdentityProvider(Protocol):
    """Provider-neutral contract: resolve an authenticated user id
    from a request. Implementations must never trust client-supplied
    role/authority claims — only identity."""

    def resolve_user_id(self, request: Request) -> uuid.UUID | None:
        ...


class DevelopmentIdentityProvider:
    """Dev-only: reads a configured header carrying a user UUID.
    Fails closed (401) when header missing/invalid."""

    def __init__(self, header_name: str):
        self.header_name = header_name

    def resolve_user_id(self, request: Request) -> uuid.UUID | None:
        raw = request.headers.get(self.header_name)
        if not raw:
            return None
        try:
            return uuid.UUID(raw)
        except ValueError:
            return None


class UnconfiguredIdentityProvider:
    """Deployed environments without a configured IdP: every
    request is unauthenticated (fail closed, 401)."""

    def resolve_user_id(self, request: Request) -> uuid.UUID | None:
        return None


class OIDCIdentityProvider:
    """STUB — vendor-neutral OIDC contract reserved for M06.
    Not implemented; do not instantiate in Cycle 1."""

    def resolve_user_id(self, request: Request) -> uuid.UUID | None:
        raise NotImplementedError("OIDC provider not implemented")


def get_identity_provider(settings: Settings) -> IdentityProvider:
    """Select provider per config. validate_auth_config() must have
    run at startup — local accounts are impossible outside dev."""
    if settings.is_development and settings.auth_local_accounts:
        return DevelopmentIdentityProvider(settings.dev_identity_header)
    return UnconfiguredIdentityProvider()


def load_user(db: Session, user_id: uuid.UUID) -> User:
    user = db.scalar(select(User).where(User.id == user_id))
    if user is None or user.status != "active":
        raise HTTPException(status_code=401,
                            detail="Unknown or disabled user")
    return user
