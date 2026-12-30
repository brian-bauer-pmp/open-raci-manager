# AUTHENTICATION & AUTHORIZATION MODEL — M02 (PROPOSED)

> **STATUS: PROPOSED — pending Brian's approval.**
> Implements PR-11 (server-side authz), PR-24 (roles ≠ signatory
> authority), FR-04.6–04.9.

## Authentication options (recommendation)

| Option | Assessment |
|--------|------------|
| **Recommended: OIDC/S SO via external IdP** (e.g., org Entra ID/Okta/Google) | Enterprise-friendly, no password storage, MFA delegated; adds IdP dependency |
| Local accounts + hashed passwords (Argon2id) | Simpler for MVP/small orgs; we own credential security burden |
| Magic links | Poor fit for TPM daily-use tool |

**Proposal:** support OIDC as primary; local accounts as fallback
development mode only. Decision needed from Brian (see decision
package Q1).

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

## Open decisions for Brian

1. OIDC vs local accounts (or both).
2. Org/project scoping depth for MVP.
3. Who may grant signatory authority (U01 only, or delegated?).
