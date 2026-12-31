# M03–M07 REBASELINE — Revised Plan (DEVIN-024 addendum WP4)
Version: 0.1 | Status: **PROPOSED — awaiting Brian review** |
Date: 2026-12-31 | Baseline: main @ da48b2b + PR #57 branch
Authority: Full Persona & Roadmap Review Addendum. Approved
project goals preserved: XLSX/ODS, user-confirmed suggested
matching, immutable RACIs, always-on change tracking, independent
ownership sign-off, accessibility, privacy, scalability, optional
AI disabled by default. **No approved milestone boundary altered.**

## 1. Completed-vs-remaining summary (counts)

| Milestone | State | DONE+VERIFIED | Docs-only | Planned | Blocked | Deferred |
|---|---|---|---|---|---|---|
| M01 | CLOSED | governance/CI/tracking | — | — | — | — |
| M02 | CLOSED | schema/authz/versioning/audit impl + approved docs | — | — | — | 5 deferred issue-sets |
| M03 | planning | — | reqs/arch/test-matrix/decisions | ~125 tests | B-02 final, B-05 prod, B-06 limits | — |
| M04 | not started | frontend scaffold only | checklist deferred-in | contracts only | D-06 thresholds | #21 |
| M05 | not started | MatchSuggestion schema | AI_READINESS deferred | contract only | — | #17/#20 |
| M06 | partial | audit_events+immutability | retention packet | — | #51 durations, #37 timing | transfer workflow |
| M07 | not started | — | — | UAT plan | #36/#5/#6/D-05/06/07 | #38–41 |

## 2. Dependency graph & critical path

```
M02 (CLOSED) ──► M03 import pipeline ──► M05 reconciliation
     │                │                      ▲
     │                ├──► M04 GUI ◄─────────┤ (GUI consumes
     │                │    (review surface)  │  M03 contracts)
     └──► M06 audit/approval foundations ────┘
                          │
                          ▼
                    M07 integrated MVP + UAT
```

**Critical path:** M03 build → M05 workflow → M06 approval
workflow → M07 UAT. M04 GUI can parallel M05 once M03 review
contracts freeze. Decisions on the critical path: B-02 (dep),
B-05/#51 (production imports), D-06 (perf/UI thresholds), D-07
(platform), D-05 (metrics), #36 (license — launch only).

## 3. Milestone-by-milestone rebaseline

### M03 — Spreadsheet Integration (gate: Brian authorization)
- **Deliverables:** import module, format specs, ingestion tests,
  error reporting — per MILESTONES.md, unchanged.
- **Entry gates:** PR #57 merged; M03 REQs ratified; B-02 final
  dep selection (compat/license review + fixtures); B-06 limits
  ratified or deferred-with-defaults; #51 not required for
  synthetic-fixture development but REQUIRED before production
  imports (REQ-22).
- **Sequencing option (P02 dissent, Brian's call):** single
  cycle vs M03a (templates+import+validation) / M03b (export+
  round-trip+security-hardening).
- **Acceptance:** all M03_TEST_MATRIX EXECUTED evidence +
  UAT-M03 scripts where API-manual equivalents exist.

### M04 — RACI GUI
- **Entry gates:** M03 staging/review API contracts frozen
  (REQ-12); D-06 UI thresholds for acceptance; #21 a11y
  architecture.
- **Dependencies:** consumes M03 contracts; does NOT block M05.
- **Added by review:** keyboard/screen-reader error-review flow
  (UAT-M03-05) must be in M04 scope explicitly.

### M05 — Matching & Reconciliation
- **Entry gates:** M03 MatchSuggestion records flowing; #17
  interfaces; B-04 boundary (records-only in M03 confirmed).
- **Scope guard:** interactive reconciliation + user-confirmed
  match workflow ONLY here; never auto-accept (carried invariant).

### M06 — Governance & Audit
- **Entry gates:** #51 retention durations (blocks erasure
  features); #37 threat model timing (D-09); ownership-transfer
  workflow build on approved state machine.
- **Carryovers preserved:** M02 state-machine/audit foundations,
  PRIV-01..04 testability, crypto-erase Option B evaluation (D-08).

### M07 — Integrated MVP
- **Entry gates:** all prior milestones; #36 LICENSE; D-05
  metrics; D-06 thresholds; #6 UAT participants; #38–41 docs.
- **UAT:** real participants per UAT_PLAN; simulated reviews
  never substitute (recorded invariant).

## 4. Risk & decision-gate summary (unchanged owners)

| Gate | Owner | Blocks |
|---|---|---|
| B-02 dep final | Brian | M03 ODS import/export |
| B-05/#51 retention | Brian+legal | M03 production imports, M06 erasure |
| B-06 limits | Brian | M03 enforcement values |
| D-06 thresholds | Brian | M03 perf acceptance, M04 UI, M07 release |
| D-07 platform | Brian | M03 storage mechanism, M06 ops, M07 deploy |
| D-09 threat timing | Brian | #37, M06 security depth |
| #36 LICENSE | Brian/legal | public launch (not M03–M06 build) |
| P02 split decision | Brian | M03 cycle structure |

## 5. What changed vs prior plan

- ROADMAP open-input "spreadsheet formats" updated → B-01
  direction recorded (XLSX+ODS).
- M03 scope clarified: records-only matching (B-04), temp
  staging (B-03), conditional odfpy (B-02), blocked-prod
  retention (B-05), proposed-only limits (B-06).
- Test plan expanded: PERF-01..04 concrete, UAT-M03-01..06
  persona scripts added.
- Person/role resolution rules + loss-manifest rubric added to
  architecture (planning docs only).
- **No milestone boundary, scope, or approved decision altered.**
