# TRACEABILITY — Open RACI Manager

> **STATUS: DRAFT** — PR-01…PR-25 baseline approved by Brian
> 2026-12-30, effective upon PR #8 merge; FR/NFR elaborations remain
> draft pending M02.
> Updated DEVIN-002: PR-01…PR-16 preserved product requirements
> from the approved preamble are now mapped.
> Updated DEVIN-004: PR-17…PR-25 added from the DEVIN-004 preamble.

Traceability links requirements → modules → tests. Update this
matrix whenever requirements, architecture, or tests change.

## Requirement → Module → Test traceability

### Preserved product requirements (PR-xx, approved preamble)

| Req ID | Requirement (summary) | Module | Test categories | Test references |
|--------|----------------------|--------|-----------------|-----------------|
| PR-01 | Immutable historical RACI records | raci-core, audit | T2, T3 + data-integrity | RACI-03/05, AUD-02 |
| PR-02 | Permanent change tracking | audit | T2 + data-integrity | AUD-01/02 |
| PR-03 | Human-confirmed matching | matching | T2, T3 + AI-safety | MAT-01/02, AI-05/06 |
| PR-04 | XLSX and ODS import support | import | T2, T3 | IMP-01/02 (extend for ODS) |
| PR-05 | Timestamped imports | import | T1, T2 | IMP-01 (assert timestamp) |
| PR-06 | Uploader identity on imports | import, authz | T2 | IMP-01 (assert uploader) |
| PR-07 | Locked RACI protection | raci-core, authz | T1, T2, T3 | RACI-* (add LOCK-*) |
| PR-08 | Ownership-transfer sign-offs | ownership, audit | T2, T3 | OWN-02/03 |
| PR-09 | Secondary signatories | ownership | T2 | OWN-* (add SEC-SIGN-*) |
| PR-10 | Controlled admin reassignment | ownership, authz | T2 + security | AUTH-* (add ADMIN-REASSIGN-*) |
| PR-11 | Server-side authorization | authz | T1, T2, T3 + security | AUTH-01…07 |
| PR-12 | Accessible HTML interface | frontend | E2E accessibility | A11Y-01…03 |
| PR-13 | Configurable themes/font sizes | frontend | T1, E2E | A11Y-* + UI tests (add THM-*) |
| PR-14 | Persona-linked acceptance testing | testing | UAT | UAT-04, TEST_CASES.md |
| PR-15 | Scalable modular architecture | all | architecture review | ADR-002 |
| PR-16 | AI readiness, disabled by default | ai-gateway | T1, T2 + AI-safety | AI-01…07 |
| PR-17 | XLSX and ODS import **and export** | import | T2, T3 | IMP-01/02 (extend: EXP-*) |
| PR-18 | Downloadable RACI-specific templates | import, frontend | T2, T3 | IMP-* (add TPL-*) |
| PR-19 | Line-by-line reconciliation | matching | T2, T3 | MAT-03 (extend: RECON-*) |
| PR-20 | Concurrent-change detection | raci-core, api | T2 + data-integrity | add CC-* tests |
| PR-21 | Timestamped transfer sign-offs | ownership, audit | T2 | OWN-02/03 (assert timestamp) |
| PR-22 | Independently authorized admin reassignment (refines PR-10: authorization independent of initiator) | ownership, authz | T2 + security | SIGN-08, AUTH-* |
| PR-23 | Configurable colors/themes/font sizes | frontend | T1, E2E | THM-* (to add) |
| PR-24 | Roles separate from signatory authority | authz, ownership | T2 + security | PERMISSIONS.md, SIGN-01…08 |
| PR-25 | Human approval for AI recommendations | ai-gateway | T2 + AI-safety | AI-02/05/06 |

### Draft functional/non-functional requirements

| Req ID | Requirement (summary) | Module | Test categories | Test references |
|--------|----------------------|--------|-----------------|-----------------|
| FR-01 | RACI matrix management (incl. FR-01.4 lock) | raci-core | T1, T2, T3 | RACI-01/02, LOCK-* |
| FR-02 | Versioning & immutability | raci-core, audit | T1, T2, T3 + data-integrity | RACI-03/04/05 |
| FR-03 | Spreadsheet import/export & reconciliation (XLSX/ODS, templates, timestamp, uploader, line-by-line, concurrent-change) | import, matching | T1, T2, T3 | IMP-01/02, MAT-01…03, EXP-*/TPL-*/RECON-*/CC-* (to add) |
| FR-04 | Ownership transfer, sign-offs, secondary signatories, admin reassignment, role/signatory separation, designated U04 signing | ownership, audit, authz | T1, T2, T3 + security | OWN-01…04, SIGN-01…08, AUTH-* |
| FR-05 | Audit logging | audit | T1, T2 + data-integrity | AUD-01/02 |
| FR-06 | Server-side authorization | authz | T1, T2, T3 + security | AUTH-01…07 |
| FR-07 | AI readiness (disabled by default, human approval) | ai-gateway | T1, T2 + AI-safety | AI-01…07 |
| NFR-01 | WCAG 2.2 AA accessibility | frontend | E2E accessibility | A11Y-01…03 |
| NFR-02 | Modular monolith | all | architecture review | ADR-002 |
| NFR-03 | API contracts & versioning | api | T2 contract tests | TBD |
| NFR-04 | Terminology consistency | docs | D2/D3 | validate_docs.py |
| NFR-05 | Colors, themes & font sizes | frontend | T1, E2E | THM-* (to add) |
| NFR-06 | Change tracking | audit | T2 + data-integrity | AUD-01/02 |
| NFR-07 | Concurrent-change detection | raci-core, api | T2 + data-integrity | CC-* (to add) |

## M02 planning artifacts (PROPOSED — DEVIN-008)

| Artifact | Covers requirements | Status |
|----------|--------------------|--------|
| docs/architecture/MODULES.md | PR-15, NFR-02 (10-module boundary spec) | PROPOSED |
| docs/architecture/DATA_MODEL_M02.md | PR-01/02/04/20, FR-01…05 (PostgreSQL schema draft) | PROPOSED |
| docs/architecture/AUTHZ_MODEL.md | PR-11/24, FR-06, SIGN-01…08 | PROPOSED |
| docs/architecture/OWNERSHIP_STATE_MACHINE.md | PR-08/09/10/21/22/24, FR-04 | PROPOSED |
| docs/architecture/SPREADSHEET_SPEC.md | PR-04/05/06/17/18/19, FR-03 (resolves issue #4) | PROPOSED |
| docs/architecture/API_CONTRACTS.md | NFR-03, FR-01…07 (versioned API draft) | PROPOSED |
| docs/architecture/AUDIT_RETENTION.md | PR-01/02, FR-05, NFR-06 | PROPOSED |
| docs/architecture/SECURITY_SCALABILITY.md | NFR-02, security/privacy requirements | PROPOSED |
| docs/architecture/TESTING_ARCHITECTURE.md | PR-14, all test categories (M01 deferrals) | PROPOSED |
| docs/architecture/M02_DECISION_PACKAGE.md | Q1–Q10 open decisions | PROPOSED |
| docs/architecture/M02_DECISION_CROSSWALK.md | Q1–Q10 approved meanings + open subdecisions | APPROVED (directional) |
| docs/testing/M02_PLANNING_LEDGER.md | M02 planning acceptance tracking | PROPOSED/DRAFT |

## M02 implementation artifacts (DEVIN-012/013 — Cycle 1/2)

| Artifact | Covers requirements | Status |
|----------|--------------------|--------|
| `backend/alembic/versions/0001_foundation.py` | PR-01/02/04/20, FR-01…06 schema | Implemented + verified (up/down/up) |
| `backend/alembic/versions/0002_ownership_foundation.py` | PR-08/09/10/21/22, FR-04/05 entities; composite signature↔revision FK | Implemented + verified |
| `backend/app/services/publish.py` | FR-02 versioning, PR-01/20 immutability+concurrency | Implemented + tested |
| `backend/app/auth/` (principal/identity/permissions) | FR-06, PR-11/24, SIGN grant model | Implemented + tested |
| `backend/app/api/routes_*.py` | API_CONTRACTS implemented subset | Implemented + tested |
| `backend/tests/` (75 tests) | T1/T2 + authz negatives + DB integrity + concurrency + admin APIs + OpenAPI snapshot + U04 draft-edit + /me prefs | PASS (local, RUN_DB_TESTS) |
| `frontend/` scaffold + tokens | NFR-05 themes/fonts foundation | Scaffold; UI tests NOT YET TESTABLE |

## M02 implementation artifacts (DEVIN-014 — Cycle 3)

| Artifact | Covers requirements | Status |
|----------|--------------------|--------|
| `backend/alembic/versions/0003_grant_uniqueness.py` | PR-24, D3/G8 — signatory-grant uniqueness incl. NULL (global) scope | Implemented + verified (up/down/up) |
| `backend/app/api/routes_admin.py` | FR-06, PR-24, AUTHZ_MODEL manage-users/roles + signatory grants; scoped U01 coverage, self-grant/self-renewal denial, 90-day cap, fail-closed >90d | Implemented + tested (16 tests) |
| `backend/app/auth/scope.py` | Q2 scope-ancestor resolution for admin coverage checks | Implemented + tested |
| `backend/tests/openapi.snapshot.json` + `test_openapi_contract.py` | NFR-03, API_CONTRACTS §Contract testing — deterministic schema snapshot + drift gate | Implemented + PASS |
| `.github/workflows/backend-tests.yml` | G9 non-required pytest CI (disposable PG, synthetic data) | Implemented — NON-REQUIRED per G9 |
| `docs/architecture/API_CONTRACTS.md` §Implementation status | `/drafts` decision — retain live draft, defer first-class drafts to M04 | APPROVED 2026-12-31 (CTRL-005) |

## M02 implementation artifacts (DEVIN-015 — Cycle 4)

| Artifact | Covers requirements | Status |
|----------|--------------------|--------|
| `backend/alembic/versions/0004_multi_scope_roles.py` | PR-24, Q2/A2 — multi-scope role grants; surrogate PK + UNIQUE NULLS NOT DISTINCT + scope-pair CHECK | Implemented + verified (up/down/up) |
| `backend/app/models/tables.py` UserRole | Same — model mirrors 0004 | Implemented |
| `backend/app/api/routes_admin.py` denial auditing | FR-06, PR-24 — `<action>.denied` audit events on authz/policy denials | Implemented + tested |
| `backend/app/api/routes_raci.py` U04 draft-edit + PATCH | FR-06, AUTHZ_MODEL/PERMISSIONS U04 own-draft scope; NA-02 publish still U01 | Implemented + tested (4 tests) |
| `backend/app/api/routes_me.py` | API_CONTRACTS /me + /me/preferences; own prefs only | Implemented + tested (4 tests) |
| `scripts/generate_ts_types.py` + `frontend/src/api/openapi-types.ts` | NFR-03 — OpenAPI-generated TS types | Implemented; tsc PASS |
| `.github/workflows/backend-tests.yml` (timeout+concurrency) | G9 reliability hardening; still NON-REQUIRED | Implemented |
| `docs/architecture/diagrams/` (4 Mermaid docs) | ARCHITECTURE visibility; current-vs-proposed labeling | Added C4 — PROPOSED, pending Brian |
| `docs/personas/PERSONA_REVIEW_REGISTER.md` | PR-14 persona traceability; per-cycle verdict register | Added C4 — reconciled 21 IDs, simulated not UAT |
| `project/CONTROL_LOG.md` | Governance — approval/change control trail | Added C4 — append-only, approvals require Brian evidence |

## Persona → permission → test traceability

| Persona | Key permissions | Prohibited actions | Test refs |
|---------|-----------------|--------------------|-----------|
| U01 Administrator (TPM) | Manage matrices, users, publish versions, controlled admin reassignment (PR-10) | Merge PRs (process rule) | AUTH-*, OWN-*, UAT-01/02/03 |
| U02 Executive | Read published matrices, reports | Modify matrices, publish | AUTH-01, UAT-04 |
| U03 Reader | Read published matrices | Modify anything | AUTH-02/05, UAT-04 |
| U04 Contributor | Propose edits, propose transfers | Publish, approve own changes, sign off | AUTH-03/04, UAT-03/04 |

## Decision traceability

| ADR | Decision | Affects | Status |
|-----|----------|---------|--------|
| ADR-001 | Branch protection on `main` | All PRs | Implemented, verified |
| ADR-002 | Modular monolith + module boundaries | ARCHITECTURE.md, NFR-02 | Draft — pending approval |
| ADR-003 | Immutable versions & audit records | FR-02, FR-05, PR-01/02 | Draft — pending approval |
| ADR-004 | AI disabled by default, human authorization | FR-07, PR-16/25 | Draft — pending approval |
| ADR-005 | Technology stack (React+TS, FastAPI, PG, Docker, pytest+Playwright, openpyxl+ODS) | All implementation | **Proposed — pending Brian** |
| ADR-006 | ODS library selection (ezodf vs odfpy) | FR-03, PR-04/17, M02-08 | Proposed — pending Brian |

## Acceptance-criteria traceability

Acceptance criteria (ACCs) are defined per test case in
`docs/testing/TEST_CASES.md`, per UAT scenario in
`UAT_PLAN.md`, and per SME persona in `SME_PERSONAS.md`. The SME
review roster is **21 personas** (U01–U04 app users; P01–P12,
V01–V05 reviewers — P12 Principal Frontend Experience and
Interaction Architect added by the DEVIN-012 addendum). There are
no standalone ACC-* requirement IDs; ACCs attach to PR/FR/NFR rows
above via their test references. UI acceptance criteria UI-01…17
and the 21-persona review matrix are defined in
`docs/testing/UI_QUALITY_CHECKLIST.md`.

## Governance rule traceability

| Rule | Enforcement | Evidence |
|------|-------------|----------|
| No direct pushes to main | Branch protection (verified 2026-12-30) | ADR-001, GitHub API |
| No Devin merges | Policy + Brian's required approval | PR #8 settings |
| Human confirmation of matches | FR-03.4 / PR-03 | MAT-01/02, AI-05/06 |
| Ownership sign-off + secondary signatories | FR-04.2/04.3 / PR-08/09 | OWN-02/03 |
| Locked RACI protection | FR-01.4 / PR-07 | LOCK-* (to add) |
| XLSX/ODS + timestamped, attributed imports | FR-03.1/03.2 / PR-04/05/06 | IMP-* |
| Server-side authorization | FR-06 / PR-11 | AUTH-01…07 |
| AI disabled by default | FR-07 / PR-16 | AI-01…07 |
| WCAG 2.2 AA + themes/fonts | NFR-01/05 / PR-12/13 | A11Y-*, THM-* |
| Persona-linked acceptance testing | PR-14 | UAT-04, TEST_CASES.md |

## Governance PRD traceability (DEVIN-016)

`docs/requirements/GOVERNANCE_PRD.md` (+ authoritative .docx v1.0)
governs change control and test traceability — it does not
duplicate product FR authority in REQUIREMENTS.md above.

| GOV PRD ID | Requirement (summary) | Implementation artifact | Verification |
|---|---|---|---|
| FR-01 | Unique control ID per change, full fields | project/CONTROL_LOG.md (CTRL-001..009) | D2/D3 validators; CTRL entries |
| FR-02 | Append-only history; superseding corrections | CONTROL_LOG convention + CTRL-005 supersession of CTRL-001 | Manual review; git history |
| FR-03 | Test-plan entry per applicable test | docs/testing/TEST_PLAN.md + TEST_CASES.md | TEST_PLAN execution records |
| FR-04 | Per-PR unit/integration/negative coverage or N/A | PR template + TEST_PLAN records | CI `pytest` + `validate` |
| FR-05 | D1/D2/D3 + full suite + manual steps | scripts/validate_*.py, TEST_EVIDENCE.md | Validator runs + negative fixtures |
| FR-06 | Doc sync set per change | This PR updates all mandated docs | File diffs in PR |
| FR-07 | 21 persona IDs + preserved verdicts | PERSONA_REVIEW_REGISTER.md, UI_QUALITY_CHECKLIST | Programmatic ID count (21 unique) |
| FR-08 | Project #4 + canonical labels | GitHub labels/issues/Project | `gh` verification in TEST_EVIDENCE |
| FR-09 | Explicit failure/blocker reporting; no auto-merge | Post-execution reports; Brian-only merge | Branch protection + policy |
| NFR-01..04 | Traceability, invariant preservation, versioned docs, reproducible tests | Git history, migration guards, doc headers, CI | As above |
| AC-01..06 | Sampled-PR completeness, test results, validators, persona register, reconciliation, merge control | This PR is the first full application | PR review by Brian |

## Persona panel coverage (DEVIN-016 addendum)

Active panel is **22 personas**: the 21 historical personas in
USER_PERSONAS.md / SME_PERSONAS.md plus **X02 Privacy and Data
Lifecycle Reviewer** (activated per Brian's DEVIN-017 written
decisions, 2026-12-31; verdict begins NOT YET REVIEWED).
X01/X03/X04 are archived candidates — NOT active. Authoritative
panel record: `docs/personas/PERSONA_COVERAGE_MATRIX.md` +
`.xlsx` (parity-tested by scripts/check_persona_matrix_parity.py).
Traceability rule: panel changes require CONTROL_LOG entry +
register update + Brian approval — never silent.

## DEVIN-018 governance-resolution traceability

| Artifact | Requirement / decision link | Verification |
|---|---|---|
| docs/governance/CI_GATING_PROPOSAL.md | R-18, G9; D-04 | gh run list 12/12; protection API; proposal only |
| docs/governance/PRIVACY_RETENTION_PACKET.md | R-07, PRIV-01..04; D-02 | X02 review; data-class inventory vs tables.py (21 tables) |
| docs/governance/SIGNATORY_GRANT_DECISION_PACKET.md | G8 residual, R-15, PR-24/FR-04.6; D-03 | GRANT-01..03 fail-closed tests in 75/75 |
| docs/governance/DECISION_LEDGER.md | GOV PRD FR-09; D-01..D-16 | Cross-checked vs ISSUE_LOG/RISK_REGISTER |
| docs/governance/RETROSPECTIVE_TEMPLATE.md | PMI matrix row 8; D-10/#42 | PROPOSED status |
| PRODUCT_GOAL.md metric candidates | GOV PRD; D-05 | PROPOSED status |
| M02_CLOSURE_READINESS_AUDIT.md v0.2 | MILESTONE_COMPLETION_POLICY; D-15 | Per-gate evidence table |
| DEVIN-018_GOVERNANCE_REVIEW.md | GOV PRD FR-07; 22 personas | 9 PASS/13 CONDITIONAL/0 FAIL |

## M02 closure trace (DEVIN-023, 2026-12-31)

M02 milestone CLOSED (milestone #2, 18/18 issues). Requirement
coverage at closure: FR-01/02 (schema+versioning) via
DATA_MODEL_M02 + migrations 0001–0004; FR-04/06 (authz/ownership
foundation) via AUTHZ_MODEL + OWNERSHIP_STATE_MACHINE +
PERMISSIONS — all APPROVED; FR-05 audit foundation via
audit_events; PR-11/24 server-side authz + role/signatory
separation tested; NFR perf targets = provisional only (D-06
open); UI/a11y = M04 scope (checklist DEFERRED); import/
reconciliation = M03/M05 scope (deferred artifacts preserved).
Deferred requirements remain traceable via retargeted issues
(#4/#16→M03, #17/#20→M05, #21→M04) — no requirement silently
dropped.

## M03 planning trace (DEVIN-024, 2026-12-31)

| Artifact | Requirement / decision link | Verification |
|---|---|---|
| docs/requirements/M03_REQUIREMENTS.md | M03 scope; B-01..B-06 → ledger D-17..D-21; #4/#16/#17 | 29 unique REQ IDs; all PROPOSED; test IDs ↔ M03_TEST_MATRIX |
| docs/architecture/M03_ARCHITECTURE.md | M02 module map extension; REQ-08/13 invariants; REQ-20..24 security | Mermaid diagrams; dependency assessment corrected per ADR-006 + Brian's final corrections (ezodf MIT/unmaintained; odfpy dual-license, Apache-2.0 elected) → B-02 CONDITIONAL |
| docs/testing/M03_TEST_MATRIX.md | All 29 REQs → ~120 planned cases (D1/D2/D3); fixture plan | PLANNED vs EXECUTED separation; PRIV gated #51; PERF gated D-06 |
| docs/personas/DEVIN-024_GOVERNANCE_REVIEW.md | GOV PRD FR-07; 22 personas | 8 PASS/14 CONDITIONAL/0 FAIL; historical verdicts preserved |
| RISK_REGISTER R-22 | M03 risk umbrella | R-M03-01..18 mapped in requirements |
| docs/governance/M02_POST_CLOSURE_RECONCILIATION.md | M02 closure carryforward; all open-issue dispositions; D-01..D-22 | 40-issue inventory; counts reconcile; 0 unapproved mutations |
| docs/governance/COMPLETED_VS_REMAINING.md | WP1 baseline matrix M01–M07 | DV/DD/PA/PL/BL/DF/NYT per item; counts reconcile |
| docs/personas/DEVIN-024_FULL_PERSONA_REVIEW.md | WP2 22-persona roadmap review | per-persona workstream verdicts; dissent preserved |
| docs/governance/RECOMMENDATION_DISPOSITION_REGISTER.md | WP3 rec triage | 15 unique recs, 5 dispositions, none unaddressed |
| docs/governance/M03_M07_REBASELINE.md | WP4 revised plan | gates/critical path; no boundary changes |
| backend/app/spreadsheet/* (M03a impl) | M03-REQ-01/02/03/05/06/07/08/20/21/23/25 partial | 21 tests EXECUTED; scope map M03A_SCOPE_MAP.md |
| docs/architecture/M03A_THREAT_MODEL.md | #37 carryforward; REQ-20/21 | mitigations + negative tests mapped |
| docs/personas/DEVIN-025_PERSONA_REVIEW.md | GOV PRD FR-07 | 10P/8C/4NYT/0F |
