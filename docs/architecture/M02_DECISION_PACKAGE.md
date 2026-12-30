# M02 ARCHITECTURE DECISION PACKAGE — for Brian's review

> **STATUS: PROPOSED — nothing herein is approved.**
> Consolidates DEVIN-008 planning outputs for a single review pass.

## 1. Module boundaries (MODULES.md)

10 modules: identity-access, raci-management, versioning,
spreadsheet, matching, ownership, audit, reporting, preferences,
ai-gateway. Direction: foundations (identity, audit) at bottom;
ai-gateway proposal-only, no write path to domain state.

## 2. Data-model decisions (DATA_MODEL_M02.md)

PostgreSQL schema drafted: users/app_roles/user_roles/sessions/
signatory_grants; orgs/projects/matrices/rows/persons/roles/
assignments; raci_versions (immutable snapshots + hash);
import_jobs/original_files/match_proposals/reconciliation_items;
ownership_transfers/approval_requests/signatures/
admin_reassignments; audit_events (append-only); user_preferences.
Key constraints: single-Accountable partial unique index;
signature↔revision binding; INSERT-only audit/version/signature
tables; `xmin`/expected_version concurrency.

## 3. Authentication recommendation (AUTHZ_MODEL.md)

OIDC/SSO primary + local-accounts dev fallback — **Q1 decision
needed**.

## 4. Authorization model (AUTHZ_MODEL.md)

Role (U01–U04) × scope × signatory-grant; server-side `Principal`
resolution; no client trust; separation-of-duties rules enforced
(proposer≠signer, initiator≠authorizer, no self-granted signatory).

## 5. Spreadsheet specification (SPREADSHEET_SPEC.md)

Resolves issue #4: XLSX+ODS only (CSV excluded); wide & compact
column forms; required/optional columns; validation codes;
template versioning; original-file preservation; round-trip
compatibility requirement.

## 6. API architecture (API_CONTRACTS.md)

`/api/v1/` REST, OpenAPI 3.1, problem+json errors, idempotency
keys, cursor pagination, `expected_version` concurrency, per-
endpoint authz matrix.

## 7. Ownership state machine (OWNERSHIP_STATE_MACHINE.md)

8 states, revision-bound signatures, primary+secondary
signatories, prohibited transitions enumerated, admin
reassignment as separate audited path.

## 8. Audit architecture (AUDIT_RETENTION.md)

Append-only event schema; server timestamps; before/after refs;
signature evidence; retention CLASSES defined but periods OPEN
(R-07); independent-approval purge workflow proposed.

## 9. Security decisions (SECURITY_SCALABILITY.md)

STRIDE scope; TLS required; secrets via env/manager; object
storage + sha256 for uploads; proposed perf targets & backup/RPO
(need approval); deployment platform open.

## 10. Scalability assumptions

Stateless API + async import/matching workers; Postgres vertical
→ read replicas later; targets pending Brian confirmation.

## 11. Testing strategy (TESTING_ARCHITECTURE.md)

pytest unit/integration/contract; Playwright E2E+a11y; negative
authz matrix; spreadsheet round-trip; AI-safety suite; all M01
deferred obligations mapped to milestones.

## 12. Open questions (blocking implementation)

Q1–Q10 in M02_PLANNING_LEDGER.md — authn choice, scoping depth,
signatory delegation, quorum default, retention policy, perf
targets, platform, encryption level, CSV exclusion confirm,
extra CI checks.

## Decisions requiring Brian (summary)

- Approve/amend each PROPOSED doc (10 docs).
- Answer Q1–Q10.
- Authorize M02 implementation (separate step after approval).
