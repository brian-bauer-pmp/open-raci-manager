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

## 12. Open questions — RESOLVED DIRECTIONALLY (DEVIN-009)

Brian approved Q1–Q10 meanings on 2026-12-30 — see
`M02_DECISION_CROSSWALK.md` for the full original→approved mapping.
Summary:

| Q | Direction approved |
|---|--------------------|
| Q1 authn | OIDC/SSO primary; local accounts dev-only, refused in deployed envs |
| Q2 scoping | Org + project + individual-RACI scope; narrower overrides, never widens |
| Q3 delegation | Explicit scoped, time-limited, audited signatory grants |
| Q4 quorum | Configurable w/ documented default; **owner acceptance mandatory**; numeric default OPEN |
| Q5 retention | Configurable classes confirmed; **all durations OPEN** |
| Q6 performance | Provisional measurable targets; **numbers need approval** |
| Q7 platform | Docker dev + deployment-neutral; **production platform OPEN (M07)** |
| Q8 encryption | In transit + at rest, managed keys/secrets |
| Q9 CSV | Excluded from MVP — confirmed |
| Q10 CI | Progressive gates by milestone; required-check expansion needs approval |

## Remaining approvals (updated DEVIN-011)

**Approved since DEVIN-010:** P1–P7 + RPO/RTO as provisional
planning targets; G1 quorum default (1 primary + owner accept +
0 secondary); G6 hash-chain audit integrity; G7 purge independence;
G8 delegation >90d rule; G9 progressive-CI timing.

**Still open:**

1. **Retention durations** per class (G2 — legal review needed
   before deployment).
2. **Production platform** (G3 → M07).
3. **Vendors/products:** IdP (G4), KMS/key-management (G5),
   purge-authorizer roster (G7), >90-day delegation approver
   roster (G8).
4. **Required-check expansion** — timing approved (≥M03, G9);
   specific check names need approval when they exist.
5. Audit hash-chain checkpoint interval N and partition strategy
   (implementation detail, M06).

## D1–D5 corrections applied (DEVIN-010)

Version-scoped Accountable schema + atomic publish; mandatory
owner acceptance + per-revision approval requests + configurable
quorum policy; 90-day delegation cap with audited renewal;
provider-neutral OIDC/KMS abstractions; independent-approval
deletion + integrity-verification design. Details in
M02_DECISION_CROSSWALK.md §D1–D5.

## Decisions requiring Brian (summary)

- ~~Approve/amend each PROPOSED doc~~ — directional decisions
  recorded; docs remain PROPOSED pending final acceptance.
- ~~Answer Q1–Q10~~ — answered (directional); sub-decisions above.
- Authorize M02 implementation (separate step after approval).
