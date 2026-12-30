# AUTHENTICATION & AUTHORIZATION MODEL — M02 (PROPOSED)

> **STATUS: PROPOSED — Q1–Q3 directionally approved by Brian
> (DEVIN-009, 2026-12-30); remaining details pending approval.**
> Implements PR-11 (server-side authz), PR-24 (roles ≠ signatory
> authority), FR-04.6–04.9.

## Authentication options (recommendation)

| Option | Assessment |
|--------|------------|
| **Recommended: OIDC/S SO via external IdP** (e.g., org Entra ID/Okta/Google) | Enterprise-friendly, no password storage, MFA delegated; adds IdP dependency |
| Local accounts + hashed passwords (Argon2id) | Simpler for MVP/small orgs; we own credential security burden |
| Magic links | Poor fit for TPM daily-use tool |

**DECIDED (Q1, DEVIN-009):** OIDC/SSO is the primary and only
authentication path for deployed environments. Isolated local
accounts exist **only** for local development.

- OIDC identity mapping: `users.oidc_issuer` + `oidc_subject`
  (proposed columns) map IdP identities to `users.id`; email is
  display/matching attribute, never the sole key.
- Local-account fallback: enabled only when
  `AUTH_LOCAL_ACCOUNTS=true` **and** `APP_ENV=development`;
  deployed environments (`staging`/`production`) must refuse to
  boot with local accounts enabled — enforced at startup config
  validation, tested by a negative test.
- Local accounts store Argon2id hashes only; never used outside
  dev.
- Session security unchanged (below); OIDC flows use
  authorization-code + PKCE, state/nonce validation.

## Session security

- Tokens: opaque random, stored hashed (`token_hash`),
  short-lived access + refresh rotation.
- Cookies: `HttpOnly`, `Secure`, `SameSite=Lax`; CSRF tokens for
  state-changing requests.
- TLS required; HSTS in deployment.

## Authorization model

Three orthogonal grants:

1. **Application role** (`app_roles`): U01–U04 only — four roles,
   no fifth. Determines baseline capabilities.
2. **Scope** (`scope_org_id`, matrix/project): optional narrowing.
3. **Signatory grant** (`signatory_grants`): explicit, scoped,
   revocable designation — independent of role (PR-24).

Every request resolves a `Principal { user_id, roles[], scopes[],
signatory_grants[] }` server-side. **No client-side authorization
is trusted.**

## Permission matrix (server-side enforcement)

| Capability | U01 | U02 | U03 | U04 | Signatory designation required? |
|------------|:-:|:-:|:-:|:-:|:-:|
| View published matrices | ✅ | ✅ | ✅ | ✅ | — |
| View drafts | ✅ | — | — | own | — |
| Edit matrix drafts | ✅ | — | — | own drafts | — |
| Lock/unlock matrix | ✅ | — | — | — | — |
| Import spreadsheet | ✅ | — | — | — | — |
| Confirm/reject matches | ✅ | — | — | — | — |
| Propose ownership transfer | ✅ | — | — | ✅ | — |
| Sign transfer | if designated | if designated | if designated | if designated | **Yes** |
| Admin reassignment | ✅ initiator only | — | — | — | Independent authorizer required |
| Publish version | ✅ | — | — | — | — |
| Manage users/roles | ✅ | — | — | — | — |
| Manage signatory grants | ✅ | — | — | — | — |
| View audit (full) | ✅ | — | — | — | — |
| View audit (summary) | ✅ | ✅ | — | — | — |
| Manage own preferences | ✅ | ✅ | ✅ | ✅ | — |
| AI recommendations | flag-gated | — | — | — | Human approval required |

## Separation of duties (enforced server-side)

- Transfer proposer/initiator **cannot** sign their own transfer.
- Admin reassignment requires `authorized_by ≠ initiated_by`.
- Signatory grant cannot be self-issued (grant requires another
  U01 or designated grant-admin).
- Publish requires U01 role AND is prohibited to AI entirely.

## Audit requirements

Every authz decision on mutations emits an `audit_events` row:
actor, role(s), action, entity, before/after refs, request_id.
Denied attempts on sensitive operations (sign, publish, reassign)
are also audited.

## Scope model (DECIDED — Q2, DEVIN-009)

Three scope levels, evaluated most-specific-wins with explicit
deny overrides:

1. **Organization** scope (`scope_org_id` on `user_roles`) —
   baseline capability within an org and its descendants.
2. **Project** scope — narrowing to a single project.
3. **Individual RACI** scope — narrowing to one matrix/transfer.

Effective permission = role capability ∩ scope grant; a grant at a
narrower scope overrides (can narrow, never widen) broader grants.
Tenant isolation: every query is org-scoped server-side; cross-org
access is denied by default and audited. Denial cases and the
inheritance/override matrix are tested in the authz negative suite
(TESTING_ARCHITECTURE.md).

## Signatory delegation (DECIDED — Q3, DEVIN-009)

`signatory_grants` extended (proposed): `granted_by`, `delegate
(user_id)`, `scope_type/scope_id`, `valid_from`, `valid_until`,
`revoked_at/by/reason`. Delegation is explicit, scoped,
time-limited, and audited (`signatory.grant`,
`signatory.revoke` events). Self-grant prohibited; grantor must
hold grant-admin authority (U01 or delegated grant-admin).
Delegated signatories remain subject to all separation-of-duties
rules — delegation never permits self-approval.

## Proposed negative authorization tests (DEVIN-009, Task 5)

Parametric pytest suite — every restricted capability × U01–U04 ×
scope combination:

| # | Scenario | Expected |
|---|----------|----------|
| NA-01 | U03 attempts matrix edit | 403 + audit denial event |
| NA-02 | U04 attempts publish | 403 |
| NA-03 | U02 attempts any mutation | 403 |
| NA-04 | Sign without valid `signatory_grants` row | 403 |
| NA-05 | Sign with expired/revoked grant (`valid_until`, `revoked_at`) | 403 |
| NA-06 | Self-grant signatory authority | 403 |
| NA-07 | Proposer signs own transfer | 403 |
| NA-08 | Cross-org scope access (tenant isolation, Q2) | 403/404 + audit |
| NA-09 | Narrower-scope grant used at broader scope | 403 |
| NA-10 | Local-accounts login when `APP_ENV=production` | refused at boot/config |
| NA-11 | Approve superseded approval_request revision | 403 |
| NA-12 | Admin reassignment where `authorized_by = initiated_by` | 403 |
| NA-13 | Client-supplied role/scope claims (forged headers) | ignored; server Principal wins |
| NA-14 | AI-initiated publish/sign/reassign | 403 (AI has no write path) |

All denials on sensitive ops emit audit events (AUDIT_RETENTION.md).

## Remaining open items

1. IdP product selection (Brian/IT decision — not blocking design).
2. Maximum delegation duration default (proposed 90 days;
   requires approval).
3. Grant-admin delegation rules beyond U01.
