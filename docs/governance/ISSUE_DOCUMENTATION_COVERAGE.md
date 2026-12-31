# ISSUE DOCUMENTATION COVERAGE — Open RACI Manager
Version: 0.2 | Status: COMPLETE — awaiting Brian review |
Owner: Brian Bauer | Maintainer: Devin | Date: 2026-12-31
Scope: all **33** open issues verified via `gh issue list`
(2026-12-31; count corrected 30→33 per DEVIN-020 final
corrections — all 33 IDs appear exactly once below). Per DEVIN-019 WP2. No issue closed — closures
require Brian. "M02-now" = needed for M02 closure gates;
"later" = correctly deferred to its milestone.

Legend — Status: OPEN/IN PROGRESS per Project #4 · Artifact:
authoritative doc(s) · Req: requirement/decision link ·
Test: test evidence · Risk: RISK_REGISTER link · Persona:
review lane · Dep: dependencies · Next: next action ·
Approval: Brian decision state.

## M02 milestone issues

| Issue | Title (verified) | Status | Artifact | Req | Test | Risk | Persona | Dep | Next action | Approval |
|---|---|---|---|---|---|---|---|---|---|---|
| #3 | Finalize permission matrix | Open | PERMISSIONS.md, AUTHZ_MODEL.md | FR-06, PR-11/24 | AUTH-01..07, admin API tests | R-04 | U01–U04, P07 | Sign-in flow later | Brian ratify matrix (still DRAFT header) | PENDING |
| #4 | Define supported spreadsheet formats | Open | SPREADSHEET_SPEC.md | FR-03, PR-04/17 | IMP-* (M03) | R-06 | P05, X04→P05 | Brian format decision | Brian confirm XLSX/ODS scope details | PENDING (Brian input needed) |
| #5 | Define performance targets | Open (M07) | SECURITY_SCALABILITY.md P1–P7, PERFORMANCE_TEST_PLAN.md | NFR perf | PERF plan (M07) | R-16 | P10, V05 | #19 overlap — see reconciliation | Merge scope w/ #19; thresholds OPEN (D-06) | OPEN — thresholds Brian |
| #10 | M02-02 Modular monolith architecture | In Progress | ARCHITECTURE.md, MODULES.md, diagrams | PR-02 | D3 traceability | — | P03, P01 | — | Verify module boundaries hold through M04 | Deliverable met; closure w/ M02 |
| #11 | M02-03 DB schema design | In Progress | DATA_MODEL.md, DATA_MODEL_M02.md, migrations 0001–0004 | FR-01/02 | 75-test suite, migration chain | R-17, R-19 | V02, P03 | — | Schema proven through Cycle 4 | Deliverable met; closure w/ M02 |
| #12 | M02-04 AuthN/AuthZ model | In Progress | AUTHZ_MODEL.md, auth/scope.py | FR-06, PR-11/24 | AUTH tests, denial-audit tests | — | P07, V03 | #3 ratification | Authz proven C3–C4; sign-in flow deferred | Deliverable met; closure w/ M02 |
| #13 | M02-05 RACI entity relationships | Backlog | DATA_MODEL_M02.md, DATA_RELATIONSHIPS diagram | FR-01 | schema tests | — | V02, P03 | — | Verified vs code C4 | Deliverable met; closure w/ M02 |
| #14 | M02-06 Immutable versioning | In Progress | OWNERSHIP_STATE_MACHINE.md, publish service, DATA_MODEL_M02 | FR-01.4, PR-07 | concurrency + immutability tests | R-17 | V02, P04 | — | Proven C2; status-matrix → M06 | Deliverable met; closure w/ M02 |
| #15 | M02-07 Audit-event architecture | In Progress | DATA_MODEL_M02 audit_events, routes audit views | FR audit, PR-08 | audit + denial tests | — | P04, V01 | Hash-chain → M06 | Foundation proven C3–C4 | Deliverable met; closure w/ M02 |
| #16 | M02-08 Spreadsheet integration contracts | Backlog | API_CONTRACTS.md, SPREADSHEET_SPEC.md | FR-03, PR-04..07 | contract snapshot | R-06 | P05, P03 | #4 overlap — see reconciliation | Contracts drafted; import build M03 | Deferred M03 (correct) |
| #17 | M02-09 Reconciliation interfaces | Backlog | API_CONTRACTS.md, OWNERSHIP_STATE_MACHINE.md | FR-03.4, PR-03 | MAT-01/02 planned M05 | R-05 | P05, P09 | #16, M03 import | Design recorded; build M05 | Deferred M05 (correct) |
| #18 | M02-10 Ownership approval state machine | In Progress | OWNERSHIP_STATE_MACHINE.md, 0002 entities | FR-04, PR-08/09/22 | signature FK tests, guard tests | — | P04, V02 | M06 workflow; routed_by freeze (M02-IMPL-3) | Entities proven; workflow M06 | Deliverable met; closure w/ M02 |
| #19 | M02-11 Scalability and performance targets | Backlog | SCALABILITY.md, SECURITY_SCALABILITY.md | NFR perf | PERF plan | R-16 | P10, V05 | #5 overlap — see reconciliation | Provisional targets recorded; thresholds OPEN | OPEN — D-06 Brian |
| #20 | M02-12 AI-ready extension interfaces | Backlog | AI_READINESS.md, AI_SAFETY_TEST_PLAN.md | FR-07, PR-16 | AI-01..07 planned | R-05 | P09, V03 | — | Boundaries documented; no AI surface | Deferred M05/M07 (correct) |
| #21 | M02-13 Accessibility design architecture | Backlog | UI_QUALITY_CHECKLIST.md UI-01..17 | NFR-01/05, PR-12/13 | A11Y-*, THM-* planned M04 | R-16 | P08, P12, V04 | Thresholds D-06 | Rubric defined; measurable gates M04 | Deferred M04 (correct) |
| #22 | M02-14 Security requirements | Backlog | SECURITY.md, SECURITY_SCALABILITY.md, AUTHZ_MODEL | NFR-02, PR-11 | negative authz tests | — | P07, V03 | #37 overlap — see reconciliation | Requirements documented; threat model #37 | Partially met; threat model M06 |
| #23 | M02-15 Automated architecture testing | In Progress | TESTING_ARCHITECTURE.md, CI workflows, snapshot test | PR-14 | 75-test suite, OpenAPI snapshot, validators | R-18 | P10, V02 | D-04 promotion pending Brian | Suite green 12/12 CI; promotion awaiting Brian apply | Deliverable met; D-04 pending |
| #35 | Governance PRD + doc baseline (DEVIN-016) | In Progress | GOVERNANCE_PRD.md/.docx, PRODUCT_GOAL, DoD, SECURITY, CODEOWNERS, inventory, PMI matrix | GOV PRD FR-01..09 | D1/D2/D3, parity | — | All 22 | — | PR #44 merged; baseline live | APPROVED (DEVIN-017 decision 1) |
| #42 | Retrospective format | Open | RETROSPECTIVE_TEMPLATE.md (PROPOSED), DECISION_LEDGER | PMI row 8; D-10 | n/a (format) | — | P02, P09 | Brian D-10 | Brian ratify template or amend | PENDING |
| #43 | Persona expansion X02 decision | Open | PERSONA_COVERAGE_MATRIX, SME_PERSONAS X02, register v0.4 | GOV PRD FR-07 | parity checker, 22-persona reviews | — | All 22 | — | **Decision executed** (X02 active); awaiting Brian close | APPROVED — Devin may not close |
| #45 | DEVIN-017 tracking | In Progress | All DEVIN-017 artifacts | GOV PRD | validators, parity | — | All 22 | — | PR #46 merged; work delivered | Awaiting Brian close |
| #47 | DEVIN-018 tracking | In Progress | All DEVIN-018 packets | GOV PRD, D-ledger | validators, 75-test re-verify | — | All 22 | — | PR #48 merged; packets delivered | Awaiting Brian close |

## Later-milestone / governance issues

| Issue | Title | Milestone | Artifact | Req | Test | Risk | Persona | Dep | Next action | Approval |
|---|---|---|---|---|---|---|---|---|---|---|
| #6 | Assign SME participants for UAT | M07 | UAT_PLAN.md | PR-14 | UAT-* | — | All 22 + real humans | UI built (M04) | Recruit at M04/M07; a11y participant D-16 | OPEN |
| #30 | M03 milestone tracking | M03 | SPREADSHEET_SPEC, import contracts | FR-03 | IMP-* | R-06 | P05, X02 | #4 formats decision | Await M03 authorization | Backlog (correct) |
| #31 | M04 milestone tracking | M04 | UI_QUALITY_CHECKLIST, frontend | NFR-01/05 | UI-01..17, A11Y | R-16 | P08, P12, V04 | thresholds D-06 | Await M04 authorization | Backlog (correct) |
| #32 | M05 milestone tracking | M05 | matching/reconciliation design | FR-03.4 | MAT-*, AI-* | R-05 | P09, P05 | M03 import | Await M05 authorization | Backlog (correct) |
| #33 | M06 milestone tracking | M06 | OWNERSHIP_STATE_MACHINE, audit design | FR-04, audit | SIGN-*, OWN-* | R-07 | P04, V01–V03, X02 | D-02/D-03/D-09 | Await M06 authorization | Backlog (correct) |
| #36 | LICENSE selection | M07 | (none — decision) | legal | n/a | R-20 | P11 | Brian legal | **Brian decision required** — time-sensitive | OPEN — D-01 |
| #37 | Threat model | M06 | SECURITY.md (defers) | NFR-02 | sec tests M06 | — | P07, V03, X02 | platform D-07 (partial) | Schedule at M06 or earlier per Brian | OPEN — D-09 |
| #38 | CHANGELOG process | M07 | (none) | release hygiene | n/a | — | P10, V05 | first release | Define at M07 | OPEN |
| #39 | Backup/recovery runbook | M07 | (none) | ops | restore drills | — | P10, V05 | platform D-07 | After platform decision | OPEN — D-07/D-13 |
| #40 | CODE_OF_CONDUCT | none | (none) | community | n/a | — | P11 | post-MVP | Brian decision post-MVP | OPEN — D-11 |
| #41 | Public CONTRIBUTING.md | M07 | CONTRIBUTOR_POLICY.md (internal) | onboarding | n/a | — | U04, P11 | — | Brian decide format at M07 | OPEN — D-12 |

## Overlap reconciliation (per DEVIN-019 WP2)

| Cluster | Issues | Resolution |
|---|---|---|
| Persona expansion | #43 (decision) / #45 (DEVIN-017 tracking) | #43 = decision issue — RESOLVED by Brian's DEVIN-017 approval (X02 active); #45 = delivery tracking — both await Brian closure; no duplication |
| Performance targets | #19 (M02 scalability) / #5 (M07 targets) | #19 = M02 architecture targets (provisional P1–P7 recorded); #5 = M07 measurable thresholds — complementary, not duplicate; both feed D-06 |
| Security requirements vs threat model | #22 (M02-14 security requirements) / #37 (threat model) | #22 = requirements baseline (documented, partially met); #37 = dedicated threat-model deliverable deferred M06 — distinct scopes |
| Spreadsheet scope | #4 (formats) / #16 (integration contracts) | #4 = which formats Brian supports (needs his input); #16 = contract design for import pipeline (M03 build) — #4 feeds #16 |

## M02-now vs later summary

- **Needed for M02 closure gates:** #3 (ratify), #10–#15, #18,
  #23 deliverables verified; #35/#42/#43/#45/#47 governance
  items delivered pending Brian close-out; D-04 application.
- **Correctly deferred:** #16/#17 (M03/M05), #19/#5 (thresholds),
  #20 (M05/M07), #21 (M04), #22 remainder + #37 (M06), #30–#33
  (milestone trackers), #36/#38–#41 (M07/post-MVP), #6 (M07).
