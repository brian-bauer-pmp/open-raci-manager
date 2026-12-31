import uuid

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from app.auth.identity import (
    UnconfiguredIdentityProvider, get_identity_provider, load_user,
)
from app.auth.principal import Principal, load_principal
from app.config import settings
from app.db import get_db

_provider = get_identity_provider(settings)


def get_principal(request: Request, db: Session = Depends(get_db)
                  ) -> Principal:
    """Resolve the server-side Principal for this request.

    Identity comes only from the configured provider (dev header in
    development; fail-closed otherwise). Client-supplied role or
    scope claims are ignored entirely."""
    user_id = _provider.resolve_user_id(request)
    if user_id is None:
        from fastapi import HTTPException
        raise HTTPException(status_code=401, detail="Not authenticated")
    user = load_user(db, user_id)
    return load_principal(db, user)
