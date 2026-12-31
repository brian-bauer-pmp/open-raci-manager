# AUTHENTICATION & AUTHORIZATION MODEL — M02 (PROPOSED)

> **STATUS: APPROVED — Brian's DEVIN-022 ratification (2026-12-31); see docs/governance/M02_DOCUMENT_RATIFICATION_PACKETS.md (issue #12; Q1–Q3 originally
> directional DEVIN-009).** **Deferred details (not M02 gaps):**
> sign-in/session flow → M04; approval workflow integration →
> M06. Correction per ratification packet #12.
> Implements PR-11 (server-side authz), PR-24 (roles ≠ signatory
> authority), FR-04.6–04.9.

## Authentication options (recommendation)

| Option | Assessment |
|--------|------------|
| **Recommended: OIDC/S SO via external IdP** (e.g., org Entra ID/Okta/Google) | Enterprise-friendly, no password storage, MFA delegated; adds IdP dependency |
| Local accounts + hashed passwords (Argon2id) | Simpler for MVP/small orgs; we own credential security burden |
| Magic links | Poor fit for TPM daily-use tool |

**DECIDED (Q1 + D4, DEVIN-010):** Provider-neutral
OIDC/SSO is the primary and only authentication path for deployed
environments — the design depends on the OIDC protocol contract
(issuer, subject, claims), not any specific vendor; IdP selection
(Entra ID, Okta, Google, Keycloak, etc.) remains open. Isolated
local accounts exist **only** for local development.

- OIDC abstraction: an `IdentityProvider` interface
  (`get_userinfo`, `validate_token`, `authorize_url`) with one
  OIDC implementation; no vendor SDK types leak into domain code.
- Identity mapping: `users.oidc_issuer` + `oidc_subject` (proposed
  columns) map IdP identities to `users.id`; email is
  display/matching attribute, never the sole key.
- Local-account fallback: enabled only when
  `AUTH_LOCAL_ACCOUNTS=true` **and** `APP_ENV=development`;
  deployed environments (`staging`/`production`) must refuse to
  boot with local accounts enabled — enforced at startup config
  validation, tested by negative test NA-10.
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

## Signatory delegation (DECIDED — Q3 + D3, DEVIN-010)

`signatory_grants` (see DATA_MODEL_M02.md): `granted_by`, delegate
`user_id`, `scope_type/scope_id` (global/org/project/matrix/
transfer), `valid_from`, `valid_until`, `revoked_at/by/reason`,
`renewal_count`.

- **Maximum duration: 90 days by default (D3/G8 — APPROVED).**
  `valid_until` defaults to `granted_at + 90 days`.
- **Extensions beyond 90 days (G8):** any validity extending past
  90 days from grant requires **independent authorization** (a
  second grant-admin who is not the original grantor) plus audit
  evidence — the exception policy is approved in principle;
  named approver roster is an OPEN Brian decision. Within-90-day
  renewals still require grant-admin action + `signatory.renew`
  audit event.
- **Renewal:** only through an authorized, recorded action —
  grant-admin (U01 or delegated grant-admin) extends `valid_until`,
  `renewal_count++`, emitting `signatory.renew` audit event with
  before/after timestamps. Self-renewal prohibited; renewal and
  revocation must be scoped and recorded (G8).
- Delegation is explicit, scoped, time-limited, and audited
  (`signatory.grant`, `signatory.renew`, `signatory.revoke`).
  Self-grant prohibited; grantor must hold grant-admin authority.
  Delegated signatories remain subject to all separation-of-duties
  rules — delegation never permits self-approval.
- Enforcement: `Principal.signatory_grants[]` filtered by
  `valid_from <= now() < valid_until AND revoked_at IS NULL` at
  request time — expiry is evaluated server-side per request.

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
| NA-15 | Signatory grant renewal by non-grant-admin, or self-renewal (D3) | 403 + audit |
| NA-16 | Transfer approved without incoming-owner `accept` signature (D2) | stays PENDING_APPROVAL; approve attempt → 409/403 |
| NA-17 | Signature submitted with mismatched `revision` vs request (D2) | 403 + audit |
| NA-18 | Second 'A' assignment on a published version_row (D1) | DB unique violation; publish tx rollback |

All denials on sensitive ops emit audit events (AUDIT_RETENTION.md).

## Remaining open items

1. IdP product selection (Brian/IT decision — vendor-neutral
   design per D4).
2. ~~Maximum delegation duration~~ — DECIDED (D3/G8): 90 days
   default; >90-day extensions need independent authorization
   (approved in principle; approver roster open).
3. Grant-admin delegation rules beyond U01.
4. ~~Encryption key management~~ — DECIDED direction (D4):
   provider-neutral managed keys; product open.

## Implementation status (Cycle 4, DEVIN-015)

- `GET/POST /api/v1/users`, `GET/PATCH /api/v1/users/{id}` —
  global U01 only (user directory is a global resource).
- `POST /api/v1/users/{id}/roles` — grantor's U01 must COVER the
  target scope via ancestor resolution (`app/auth/scope.py`);
  global targets require a global U01 grant, so scoped admins
  cannot mint global authority. **Cycle 4:** `user_roles` now
  supports multiple scoped grants per (user, role) — migration
  `0004` surrogate `id` PK + `UNIQUE NULLS NOT DISTINCT`; the
  Cycle-3 single-scope limitation is removed.
- `GET/POST /api/v1/signatory-grants`,
  `POST .../revoke`, `POST .../renew` — scoped U01 coverage;
  self-grant and self-renewal denied; 90-day hard cap from
  `granted_at`; renewals only inside the window; >90-day extensions
  fail CLOSED (422) pending the independent-approver roster (OPEN).
  Grant listing is coverage-filtered for scoped admins.
- **Denial auditing (C4):** authorization/policy denials on admin
  endpoints write `<action>.denied` audit events before the error
  is raised; `actor_role` records the caller's real roles.
- **U04 draft-edit (C4):** matrix create, row create, assignment
  PUT and `PATCH /matrices/{id}` allow U04 with a scope grant
  covering the target AND `created_by == caller` AND
  `status='draft'`; publish remains U01-only (NA-02).
- `GET /api/v1/me`, `GET/PUT /api/v1/me/preferences` — any
  authenticated principal; own prefs only.
- All mutations audited (`user.*`, `user_role.grant`,
  `signatory_grant.*`, `preferences.update`, `*.denied`).
