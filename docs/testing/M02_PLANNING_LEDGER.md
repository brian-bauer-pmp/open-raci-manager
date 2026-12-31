# M02 PLANNING ACCEPTANCE LEDGER — Open RACI Manager

> **STATUS: PROPOSED/DRAFT** — M02 is PLANNING ONLY; implementation
> not authorized. This ledger tracks planning deliverables, not
> milestone completion. M02 cannot close until Brian approves the
> decision package AND implementation is separately authorized.

## Planning deliverables checklist

| # | Deliverable | Doc | Status |
|---|-------------|-----|--------|
| 1 | M02 architecture specification | MODULES.md | PROPOSED |
| 2 | Module responsibility matrix | MODULES.md | PROPOSED |
| 3 | Proposed PostgreSQL data model | DATA_MODEL_M02.md | PROPOSED |
| 4 | Permission matrix | AUTHZ_MODEL.md | PROPOSED |
| 5 | Ownership approval state machine | OWNERSHIP_STATE_MACHINE.md | PROPOSED |
| 6 | Spreadsheet format specification | SPREADSHEET_SPEC.md | PROPOSED |
| 7 | API contract specification | API_CONTRACTS.md | PROPOSED |
| 8 | Audit & retention design | AUDIT_RETENTION.md | PROPOSED |
| 9 | Security & scalability plan | SECURITY_SCALABILITY.md | PROPOSED |
| 10 | Testing architecture | TESTING_ARCHITECTURE.md | PROPOSED |
| 11 | Requirements traceability update | TRACEABILITY.md | Updated |
| 12 | GitHub backlog & dependencies | Issues #3–#6, #10–#23 | Updated |
| 13 | Architecture decision package | M02_DECISION_PACKAGE.md | PROPOSED |
| 14 | Risks & decision logs | RISK_REGISTER.md, DECISION_LOG.md | Updated |
| 15 | This ledger | M02_PLANNING_LEDGER.md | — |

## Open decisions — Q1–Q10 RESOLVED DIRECTIONALLY (DEVIN-009)

Brian approved all ten directional choices on 2026-12-30. Full
crosswalk: `docs/architecture/M02_DECISION_CROSSWALK.md`.
Letters map by meaning (ledger had no lettered options).

| ID | Decision | Direction approved | Still OPEN |
|----|----------|--------------------|------------|
| Q1 | AuthN | OIDC/SSO primary; local accounts dev-only, refused in deployed envs | IdP product |
| Q2 | Scoping | Org + project + individual-RACI scope | Inheritance test details |
| Q3 | Delegation | Explicit scoped, time-limited, audited grants | Max duration default |
| Q4 | Quorum | Configurable w/ documented default; **owner acceptance mandatory** | Numeric default |
| Q5 | Retention | Configurable classes; independent-approval purge | **All durations** |
| Q6 | Performance | Provisional measurable MVP targets | **All numbers** |
| Q7 | Platform | Docker dev; deployment-neutral | Production platform (M07) |
| Q8 | Encryption | In transit + at rest, managed keys | KMS product |
| Q9 | CSV | Excluded from MVP — confirmed | None |
| Q10 | CI | Progressive gates by milestone | Required-check expansion |

## DEVIN-011 approvals (Brian, 2026-12-30)

- **P1–P7 + RPO/RTO:** approved as PROVISIONAL planning targets
  (not demonstrated results; M07 benchmarking required).
- **G1:** quorum default = 1 primary + owner acceptance + 0
  secondary; scoped overrides configurable.
- **G2:** retention durations OPEN; legal holds block purge;
  legal review before deployment.
- **G3:** platform deferred to M07.
- **G4/G5:** vendor-neutral OIDC + managed keys confirmed.
- **G6:** hash-chain audit integrity APPROVED (tests required).
- **G7:** purge independence approved; Brian's admin status does
  not bypass; emergency exceptions need separate approval.
- **G8:** >90-day delegation extensions need independent
  authorization + audit.
- **G9:** unit/integration checks required no earlier than M03,
  only once executable/reliable.
- **Topology note:** Brian merged PR #24 into
  `setup/initial-governance` (5b4df97); PR #8 still OPEN/unmerged
  → `main`. M02 finalization continues on
  `m02/planning-finalization`. Retarget of a future M02 PR to
  `main` blocked until PR #8 merges (T1/T6 rule).

## D1–D5 corrections (DEVIN-010 — Brian approved 2026-12-30)

| ID | Requirement | Where implemented | Test evidence |
|----|-------------|-------------------|---------------|
| D1 | One Accountable per row AND published version | DATA_MODEL_M02: `raci_version_rows`/`raci_version_assignments`, `one_accountable_v` index, atomic publish tx | §DEVIN-010 test specs (valid/invalid/negative) |
| D2 | Mandatory owner acceptance; configurable quorum; exact-revision binding | OWNERSHIP_STATE_MACHINE; DATA_MODEL_M02 `approval_policies`/`approval_requests`/`signatures.revision` | NA-16/17 + §DEVIN-010 specs |
| D3 | 90-day delegation max; audited renewal | AUTHZ_MODEL; `signatory_grants.valid_until/renewal_count` | NA-15 + §DEVIN-010 specs |
| D4 | Provider-neutral OIDC + managed keys; dev-only local accounts | AUTHZ_MODEL `IdentityProvider`; SECURITY_SCALABILITY `KeyManagement` | NA-10 |
| D5 | Independent-approval deletion; append-only + integrity verification | AUDIT_RETENTION purge workflow + hash-chain/manifest design | purge SoD tests (proposed) |

## DEVIN-009 verification additions

- DB integrity safeguard review: DATA_MODEL_M02.md §"DEVIN-009
  integrity review" (5 checks, proposed tests, unresolved choices).
- Negative authz test proposals NA-01…NA-14: AUTHZ_MODEL.md.
- 20-persona simulated assessment: reported in DEVIN-009
  post-execution report (simulated review, not UAT). Roster is now
  **21 personas** — P12 added by the DEVIN-012 addendum.
- M01 baseline reconciliation: PR #8 still OPEN/unmerged at
  DEVIN-009 start; M02 work moved to branch
  `m02/architecture-planning`; M02 commits reverted from PR #8
  (revert `27daf1f`) so the M01 baseline PR contains M01 content
  only. R-14 remains OPEN until baseline is on `main`.

## Verification status

- D1/D2/D3 planning validations: see TEST_EVIDENCE.md
  (DEVIN-008, DEVIN-009).
- All documents remain PROPOSED/DRAFT — directional approvals
  recorded; nothing marked approved unilaterally.

## DEVIN-012 — Implementation Cycle 1 (authorized by Brian)

Scope authorized: modular-monolith skeleton (FastAPI backend +
React/TS frontend), Docker dev setup, foundational Alembic
migrations with safe run/rollback, one-Accountable-per-row-and-
version enforcement, atomic publish + immutable history, 4 roles +
scoped signatory grants, dev-only identity refused in deployed
mode, minimal foundation APIs, tests (D1/D2/D3 + negatives +
unit/integration/authz + smoke). NOT authorized: M03–M07 features,
spreadsheet processing, GUI workflows, deployment, merges.

### Delivered on `m02/foundation-cycle1`

- `docker-compose.yml` + `docker/initdb/01-roles.sql` — Postgres 16,
  least-privilege `raci_owner` (migrations) / `raci_app` (runtime).
- `backend/` — FastAPI app: config (APP_ENV guard), models
  (orgs/projects/users/roles/scoped grants/signatory grants/
  matrices/rows/persons/assignments/raci_versions(+rows,
  assignments)/audit_events), auth (dev identity provider +
  fail-closed provider, scope model, permissions), publish service
  (atomic, optimistic `lock_version`, snapshot+hash), health/ready
  + minimal RACI API with scope-filtered visibility.
- `backend/alembic/versions/0001_foundation.py` — full schema +
  partial unique indexes (`one_accountable`, `one_accountable_v`),
  immutability triggers, least-privilege revokes.
- `frontend/` — React+TS+Vite scaffold, design tokens
  (`src/styles/tokens.css`), typed API client, matrix list shell.
  Build verified via `node:20-alpine` container (tsc + vite build
  PASS); no Node toolchain on host.
- `backend/tests/` — 26 tests: unit (auth/scope/grants/config +
  cleanup-guard negatives) + integration (API flows, single-A
  enforcement, publish coexistence/supersession, atomic rollback,
  version immutability, audit append-only, cross-tenant denial,
  forged-claim rejection, expired grant, unauthenticated 401,
  app-role trigger-bypass denial). **26/26 PASS** against migrated
  Postgres (`RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1`).

### P12 addendum applied

- P12 (Principal Frontend Experience and Interaction Architect)
  added to `SME_PERSONAS.md` — roster now 21 personas; UI quality
  gates (visual regression, responsive/cross-browser, interaction
  E2E, Core Web Vitals) defined in TESTING_ARCHITECTURE.md for
  M02/M04/M07. M02 scope = scaffold + design-system review only;
  UI tests marked NOT YET TESTABLE.
- UI-01…UI-17 rubric + 21-persona Cycle-1 review matrix +
  test-cleanup isolation review:
  `docs/testing/UI_QUALITY_CHECKLIST.md`.

## DEVIN-013 — Implementation Cycle 2

Authorized scope: authz/scope hardening, DB-level
signature↔revision integrity, ownership-transfer foundation
entities/migrations, transaction/concurrency robustness, API
contract/error alignment, frontend design-token foundation,
test-cleanup/migration safety, full test + docs evidence.
NOT authorized: merges, M02 closure, M03–M07, deployment, full
transfer workflows, spreadsheet processing, GUI.

### Delivered on `m02/foundation-cycle2`

- Migration `0002_ownership_foundation`: approval_policies
  (G1 defaults 1 primary + owner accept + 0 secondary),
  ownership_transfers, approval_requests (UNIQUE per
  transfer+revision, status-only-update trigger), signatures
  (composite FK `(approval_request_id, revision) →
  approval_requests(id, revision)` — **closes the previously
  documented service-only gap**), admin_reassignments
  (initiator≠authorizer CHECK), user_preferences,
  signatory_grants self-grant CHECK. Verified up/down/up.
- Authz: sign/delegation grant ancestor-scope coverage (org grant
  covers descendant targets, never widens); client claims still
  never authority.
- API: `X-Request-Id` + `request_id` in all problem+json errors;
  limit/offset pagination on matrices, versions, audit; audit
  U02 summary view (actor identity withheld); 401/403/404/409/422
  problem+json verified.
- Tests: 46/46 PASS (16 DB-boundary/concurrency + 3 API + 1 unit +
  guard/authz remainder). Cycle-2 corrections (DEVIN-013 final):
  per-field approval_request_guard freeze tests, explicit
  cross-request signature-revision rejection, superseded-signature
  binding test, deterministic FOR UPDATE NOWAIT lock-contention
  proof + 3-round barrier race, authoritative 21-persona Cycle-2
  matrix (PASS 12 / CONDITIONAL 9) in UI_QUALITY_CHECKLIST.md.
  Known limitation recorded: routed_by/routed_at frozen at INSERT —
  M06 must populate at creation or revise guard (DECISION_LOG
  M02-IMPL-3).
- Frontend: reduced-motion/contrast/forced-colors token
  foundations; build PASS; UI checklist updated honestly.

## DEVIN-014 — Implementation Cycle 3

Authorized scope: user/role administration foundations, signatory
grant administration foundations, /drafts contract decision,
OpenAPI snapshot tests, authz/integrity test expansion,
concurrency/migration safety, non-required CI proposal,
frontend-token continuity, 21-persona review, tracking.
NOT authorized: merges, M02 closure, M03–M07, deployment, transfer
workflow, spreadsheet processing, GUI, AI, Cycle 4.

### Delivered on `m02/foundation-cycle3` (baseline c67bddf)

- `routes_admin.py` + `auth/scope.py`: users CRUD-lite (global U01),
  role grants with ancestor-scope coverage (no escalation beyond
  grantor coverage), signatory grants create/list/revoke/renew —
  self-grant/self-renewal denied, 90-day cap, >90d fail-CLOSED.
- Migration `0003_grant_uniqueness`: uq_signatory_grant NULLS NOT
  DISTINCT — duplicate global grants now impossible (verified
  up/down/up + direct-DB test).
- `test_admin_api.py`: 16 tests — scoped/global admin boundaries,
  escalation denial, self-grant/self-renewal, cap enforcement,
  revoke/renew lifecycle, audit events, direct-DB uniqueness.
- `test_openapi_contract.py` + `openapi.snapshot.json`: deterministic
  schema snapshot drift gate + surface property assertions.
- `.github/workflows/backend-tests.yml`: pytest vs disposable PG
  service — NON-REQUIRED per G9 (not in branch protection).
- API_CONTRACTS: Cycle-3 endpoints + /drafts RECOMMENDATION
  (retain live-draft; defer first-class drafts to M04) — pending
  Brian ratification. No breaking change made.
- tokens.css: dark-scheme high-contrast override fix; build PASS.
- Tests: 64/64 PASS (46 prior + 16 admin).

## DEVIN-015 — Implementation Cycle 4

Authorized scope: multi-scope role grants (Brian decision A2),
admin denial auditing, U04 draft-edit authorization, /me +
preferences endpoints, OpenAPI-generated TS types, pytest CI
reliability evaluation, M02 closure-readiness matrix.
Addenda: GitHub Project #4 sync, canonical labels, ISSUE_LOG /
RISK_REGISTER governance. NOT authorized: merge, M02 closure,
M03–M07, transfer workflows, Cycle 5.

### Delivered on `m02/foundation-cycle4` (baseline 98866b4)

- Migration `0004_multi_scope_roles`: `user_roles` surrogate `id`
  PK + `UNIQUE NULLS NOT DISTINCT (user_id, role_code,
  scope_type, scope_id)` + `ck_user_role_scope_pair` — removes
  the Cycle-3 single-scope limitation; duplicate global grants
  still impossible. Verified up/down/up.
- Denial auditing: `<action>.denied` AuditEvents committed before
  raise on all admin authz/policy denials; actor_role now records
  real caller roles.
- U04 draft-edit: create matrix / rows / assignments / PATCH
  name — own-draft (`created_by`) + scope-covered + `draft`
  status; publish remains U01-only (NA-02).
- `/me` + `/me/preferences` (GET/PUT): own prefs, partial upsert,
  font_size CHECK-validated, audited.
- `scripts/generate_ts_types.py` → `frontend/src/api/
  openapi-types.ts` (13 schemas; tsc PASS).
- OpenAPI snapshot regenerated for new endpoints (change control).
- pytest CI: `timeout-minutes: 15` + PR concurrency cancel;
  4/4 historical runs green; still NON-REQUIRED per G9.
- Tests: **75/75 PASS** (64 + 11 new).

### M02 closure-readiness matrix (T8 — assessment, not closure)

| M02 area | State | Evidence | Remaining before closure |
|----------|-------|----------|--------------------------|
| Schema/migrations | Strong | 0001–0004 up/down/up; NULLS NOT DISTINCT; CHECKs | None known |
| AuthN/AuthZ | Strong | Principal, scope ancestors, scoped U01, U04 draft-edit, denial audit | Sign-in flow (`/auth/*`) is M06/later |
| Immutable versioning | Strong | publish service, composite FK, triggers, concurrency proofs | Status-transition matrix → M06 |
| Audit | Partial→Strong | audit_events + denial events; U01/U02 views | Hash-chain writer → M06 |
| Transfers | Entities only | 0002 tables + guards | Full workflow → M06 (not M02 scope?) |
| API contracts | Strong subset | 19 paths; snapshot gate; problem+json | /drafts ratification; auth/transfers/reports later |
| Frontend | Scaffold | tokens + generated types | UI → M04 |
| CI | validate required + pytest non-required | 4/4 pytest green | Promotion decision ≥M03 (Brian) |
| Governance | Strong | labels, Project #4, ISSUE/RISK logs synced | Ongoing per addendum |

**Closure blockers (all Brian decisions, none code):**
1. `/drafts` contract recommendation ratification (M02-IMPL-4).
2. Approver roster for >90-day signatory grants (G8, fail-CLOSED).
3. pytest CI required-promotion timing (G9, ≥M03).
4. UI thresholds (R-16, M07).
5. Explicit Brian M02-closure authorization — NOT granted;
   M02 remains IN PROGRESS.
