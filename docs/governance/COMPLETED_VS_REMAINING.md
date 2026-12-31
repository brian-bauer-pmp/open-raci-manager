# COMPLETED vs REMAINING — M01–M07 Evidence Matrix
Version: 0.1 | Status: **PROPOSED — awaiting Brian review** |
Owner: Brian Bauer | Author: Devin | Date: 2026-12-31
Baseline: `main` @ da48b2b + DEVIN-024 branch (PR #57)
Authority: DEVIN-024 Full Persona & Roadmap Review Addendum WP1.
Legend: **DV** DONE+VERIFIED (merged code/test evidence) ·
**DD** DONE DOCS ONLY · **PA** PARTIAL · **PL** PLANNED ·
**BL** BLOCKED · **DF** DEFERRED · **NYT** NOT YET TESTABLE
Rules: doc approval ≠ working functionality; simulated persona
review ≠ UAT; planned tests ≠ executed tests.

## M01 — Repository Governance — CLOSED

| Item | Status | Evidence | Remaining |
|---|---|---|---|
| Governance docs, PRD, DoD, SECURITY, CODEOWNERS | DV | PRs #8/#44 merged; CTRL-011 | none |
| Branch protection (validate required) | DV→updated | protection now [validate,pytest] verified | none |
| Project #4, milestones M01–M07, issues | DV | API-verified 53 items | cosmetic flags BI-1..3 (reported) |
| CI validate+pytest | DV | required checks, green on all recent PRs | none |

## M02 — Architecture & Data Model — CLOSED (18/18)

| Item | Status | Evidence | Remaining |
|---|---|---|---|
| Foundation impl cycles 1–4 (schema, authz, versioning, audit, grants, /me, TS types) | DV | PRs #24–#34; 75-test suite; migrations 0001–0004 | none in M02 scope |
| Architecture/data-model/authz/permissions/state-machine/scalability/security docs | DV (approved) | DEVIN-022 ratification; headers APPROVED | — |
| Retention durations (#51), roster (#52), pytest promotion (#53) | DV/DP | #53 closed+verified; #51/#52 OPEN decision-pending | durations, names |
| Deferred artifacts → #4/#16(M03), #17/#20(M05), #21(M04) | DF | milestone retargets verified | per-target work |

## M03 — Spreadsheet Integration — NOT STARTED (planning complete)

| Item | Status | Evidence | Remaining |
|---|---|---|---|
| Requirements spec (29 REQs) | DD | M03_REQUIREMENTS.md PROPOSED | Brian ratification + build |
| Architecture proposal | DD | M03_ARCHITECTURE.md PROPOSED | implementation |
| Test matrix (~120 cases) | PL | M03_TEST_MATRIX.md — 0 executed | all M03 tests |
| B-01..B-06 directions | PA | recorded; B-02 conditional, B-05 blocked-prod, B-06 proposed | final dep pick, limits, #51 |
| Import module/code | — | none exists | everything |

## M04 — RACI GUI — NOT STARTED

| Item | Status | Evidence | Remaining |
|---|---|---|---|
| Frontend scaffold (Cycle 1) | DV (minimal) | PR #27; containerized build verified | all real UI |
| UI_QUALITY_CHECKLIST | DD | DEFERRED→M04 header | thresholds D-06 |
| Accessibility architecture (#21) | DF | retargeted M04 | WCAG 2.2 AA build+test |
| GUI for import review (REQ-12/25/27 contracts) | PL | contracts drafted M03 | M04 build |

## M05 — Matching & Reconciliation — NOT STARTED

| Item | Status | Evidence | Remaining |
|---|---|---|---|
| MatchSuggestion entity | DV (schema) | migration 0002 | workflow build |
| Reconciliation interfaces (#17), AI-ready (#20) | DF | retargeted M05 | design + build |
| Human-confirmation gate | PL | REQ-11 contract; never auto-accept | M05 workflow |

## M06 — Governance & Audit — PARTIAL FOUNDATION

| Item | Status | Evidence | Remaining |
|---|---|---|---|
| audit_events + immutability triggers | DV | migrations + tests | retention durations (#51), erasure |
| Ownership transfer/sign-off workflow | PA | state machine foundation approved | M06 workflow build |
| Threat model (#37) | BL/DP | D-09 timing OPEN | Brian timing decision |
| Audit query UI/API | PL | — | build |

## M07 — Integrated MVP — NOT STARTED

| Item | Status | Evidence | Remaining |
|---|---|---|---|
| Perf thresholds (#5/D-06), UAT recruitment (#6/D-16) | DP | OPEN decisions | Brian values |
| LICENSE (#36/D-01) | DP | OPEN legal | license selection |
| CHANGELOG (#38), runbook (#39), CONTRIBUTING (#41) | DF | correct milestones | M07 docs |
| CODE_OF_CONDUCT (#40) | DF | post-MVP, no milestone | Brian may assign |
| End-to-end UAT | NYT | UAT_PLAN exists | real participants |

## Cross-cutting decision inventory (all OPEN unless noted)

D-01/#36 license · D-02→#51 retention · D-03→#52 roster ·
D-05 metrics · D-06 thresholds · D-07 platform · D-08 IdP/KMS ·
D-09→#37 threat timing · D-11→#40 CoC · D-12→#41 contributing ·
D-13→#39 runbook · D-14→#38 changelog · D-16→#6 UAT ·
D-17..D-22 M03 directions (3 APPROVED, 1 CONDITIONAL,
1 BLOCKED-PROD, 1 PROPOSED). Resolved: D-04, D-10, D-15.

## Contradictions / overlaps / orphans found

- **C-1:** ROADMAP "Open inputs" still lists "Spreadsheet formats
  to support" — now partially answered by B-01 direction →
  roadmap wording updated this cycle (APPLY NOW).
- **C-2:** #40 lacks milestone — consistent w/ post-MVP intent;
  flagged BI-3, no change.
- **C-3:** Project #4 cosmetic staleness on closed #35/#43/#45 —
  flagged BI-1, no mutation (open-items-only rule).
- **No duplicate issues, no orphan requirements, no unowned
  decisions found.** Every open issue maps to a milestone or
  explicit decision gate.
