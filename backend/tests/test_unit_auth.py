"""Unit tests — no database required."""
import uuid
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pytest

from app.auth.identity import (
    DevelopmentIdentityProvider, UnconfiguredIdentityProvider,
    get_identity_provider,
)
from app.auth.permissions import Forbidden, require_role, require_signatory
from app.auth.principal import (
    Principal, RoleGrant, SignatoryGrantView, active_signatory_grant,
    scope_allows,
)
from app.config import Settings


def test_local_accounts_refused_outside_development():
    s = Settings(app_env="production", auth_local_accounts=True)
    with pytest.raises(RuntimeError, match="refusing to start"):
        s.validate_auth_config()


def test_local_accounts_allowed_in_development():
    s = Settings(app_env="development", auth_local_accounts=True)
    s.validate_auth_config()  # must not raise


def test_deployed_env_gets_fail_closed_provider():
    s = Settings(app_env="production", auth_local_accounts=False)
    s.validate_auth_config()
    provider = get_identity_provider(s)
    assert isinstance(provider, UnconfiguredIdentityProvider)
    req = SimpleNamespace(headers={})
    assert provider.resolve_user_id(req) is None


def test_dev_provider_reads_header():
    provider = DevelopmentIdentityProvider("X-Dev-User-Id")
    uid = uuid.uuid4()
    req = SimpleNamespace(headers={"X-Dev-User-Id": str(uid)})
    assert provider.resolve_user_id(req) == uid
    req_bad = SimpleNamespace(headers={"X-Dev-User-Id": "not-a-uuid"})
    assert provider.resolve_user_id(req_bad) is None
    req_none = SimpleNamespace(headers={})
    assert provider.resolve_user_id(req_none) is None


def test_scope_allows_global_covers_everything():
    g = RoleGrant("U03")
    assert scope_allows(g, "matrix", uuid.uuid4())


def test_scope_allows_exact_and_ancestor():
    org_id, proj_id, m_id = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()
    org_grant = RoleGrant("U03", "org", org_id)
    ancestors = {("project", proj_id), ("org", org_id)}
    assert scope_allows(org_grant, "matrix", m_id, ancestors)
    # project grant does NOT cover org or sibling project
    proj_grant = RoleGrant("U03", "project", proj_id)
    assert scope_allows(proj_grant, "matrix", m_id, ancestors)
    other = RoleGrant("U03", "project", uuid.uuid4())
    assert not scope_allows(other, "matrix", m_id, ancestors)


def _grant(**kw):
    base = dict(scope_type="matrix", scope_id=None,
                valid_from=datetime.now(timezone.utc) - timedelta(days=1),
                valid_until=datetime.now(timezone.utc) + timedelta(days=1),
                revoked=False)
    base.update(kw)
    return SignatoryGrantView(**base)


def test_signatory_grant_active_expired_revoked():
    p = Principal(user_id=uuid.uuid4(), display_name="T",
                  signatory_grants=(
                      _grant(scope_id=uuid.uuid4()),
                      _grant(valid_until=datetime.now(timezone.utc)
                             - timedelta(days=1),
                             scope_id=uuid.uuid4()),
                      _grant(revoked=True, scope_id=uuid.uuid4()),
                  ))
    sid = p.signatory_grants[0].scope_id
    assert active_signatory_grant(p, "matrix", sid) is not None
    # expired and revoked ids return None
    assert active_signatory_grant(
        p, "matrix", p.signatory_grants[1].scope_id) is None
    assert active_signatory_grant(
        p, "matrix", p.signatory_grants[2].scope_id) is None


def test_signatory_grant_ancestor_scope():
    """Org-scoped grant covers matrix target via ancestors;
    sibling project does not (never widens)."""
    org_id, proj_id, m_id = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()
    other_proj = uuid.uuid4()
    p = Principal(
        user_id=uuid.uuid4(), display_name="T",
        signatory_grants=(_grant(scope_type="org", scope_id=org_id),))
    ancestors = {("project", proj_id), ("org", org_id)}
    assert active_signatory_grant(
        p, "matrix", m_id, ancestor_ids=ancestors) is not None
    # target outside the org's ancestor set -> denied
    assert active_signatory_grant(
        p, "matrix", m_id,
        ancestor_ids={("project", other_proj),
                      ("org", uuid.uuid4())}) is None
    # global grant covers anything
    p2 = Principal(
        user_id=uuid.uuid4(), display_name="T",
        signatory_grants=(_grant(scope_type="global", scope_id=None),))
    assert active_signatory_grant(p2, "matrix", m_id) is not None


def test_require_role_denies_missing():
    p = Principal(user_id=uuid.uuid4(), display_name="T",
                  roles=(RoleGrant("U03"),))
    require_role(p, "U03")
    with pytest.raises(Forbidden):
        require_role(p, "U01")


def test_require_signatory_denies_without_grant():
    p = Principal(user_id=uuid.uuid4(), display_name="T")
    with pytest.raises(Forbidden):
        require_signatory(p, "matrix", uuid.uuid4())
