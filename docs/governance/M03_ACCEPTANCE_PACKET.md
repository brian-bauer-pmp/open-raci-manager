# M03 ACCEPTANCE PACKET — Planning Deliverables Review
Version: 0.1 | Status: **PROPOSED — awaiting Brian review** |
Owner: Brian Bauer | Author: Devin | Date: 2026-12-31
Baseline: `main` @ da48b2b | Cycle: DEVIN-024 (planning/review
only — NO implementation authorized or performed)

## 1. Purpose

Packet for Brian's review of the M03 *planning* deliverables.
This is NOT milestone acceptance — M03 implementation has not
begun and cannot begin until Brian authorizes it and resolves
the decisions in §4.

## 2. Deliverables under review

| Artifact | Content | Status |
|---|---|---|
| docs/requirements/M03_REQUIREMENTS.md | 29 requirements (M03-REQ-01..29), 8 areas, unique IDs, ACs, negative behavior, deps, risk refs, test map, persona owners | PROPOSED |
| docs/architecture/M03_ARCHITECTURE.md | Module boundaries, canonical row model, import state machine, error taxonomy, security controls, dependency assessment, Mermaid diagrams | PROPOSED |
| docs/testing/M03_TEST_MATRIX.md | ~120 PLANNED test cases (D1/D2/D3), fixture corpus plan, EXECUTED-evidence section separated | PLANNED |
| docs/personas/DEVIN-024_GOVERNANCE_REVIEW.md | 22-persona independent review + WP0 issue-level consensus | 8 PASS / 14 CONDITIONAL / 0 FAIL |
| docs/governance/M02_POST_CLOSURE_RECONCILIATION.md | WP0 addendum: full M02 inventory, dispositions, carryforward register | VC19/CF14/DP5 reconciled; 0 unapproved mutations |
| docs/governance/COMPLETED_VS_REMAINING.md | Addendum WP1: M01–M07 completion matrix | DV/DD/PA/PL/BL/DF/NYT per item |
| docs/personas/DEVIN-024_FULL_PERSONA_REVIEW.md | Addendum WP2: 22-persona roadmap review | per-workstream verdicts; dissent preserved |
| docs/governance/RECOMMENDATION_DISPOSITION_REGISTER.md | Addendum WP3: rec triage | 15 recs, 5 dispositions |
| docs/governance/M03_M07_REBASELINE.md | Addendum WP4: revised plan | gates + critical path; no boundary changes |
| project/CONTROL_LOG.md CTRL-042..044 | Change records | IMPLEMENTED |
| GitHub comments | #4, #16, #17 updated in place — no duplicate issues | DONE |

## 3. Verification summary (2026-12-31)

- REQ IDs unique & sequential (script-verified)
- 29/29 requirements PROPOSED; zero fabricated approvals
- All REQs mapped to planned tests; gaps flagged (PRIV↔#51,
  PERF↔D-06)
- Validators: validate_repo / D2 / D3 / persona-parity = PASS ×4
- CI on PR: validate + pytest (both required checks)
- Negatives: no duplicate IDs, no auto-accept path, no
  deferred-marked-complete, no silent-loss path

## 4. Decisions required from Brian (blocking M03 implementation)

| # | Decision | Ledger | **Recorded status (Brian, 2026-12-31)** |
|---|---|---|---|
| B-01/D-17 | Format scope | XLSX+ODS | **APPROVED DIRECTION** — versions/fidelity limits need acceptance evidence |
| B-02/D-18 | ODS library | prefer odfpy | **CONDITIONAL DIRECTION** — pending compatibility/security/license review + tests; NOT install approval |
| B-03/D-19 | File storage | controlled temp staging | **APPROVED DIRECTION** — min-access + cleanup; mechanism details open |
| B-04/D-20 | Match depth | records-only | **APPROVED DIRECTION** — M05 keeps workflow; never auto-accept |
| B-05/D-22 | Source-file retention | inherits D-02/#51 | **OPEN / BLOCKED FOR PRODUCTION** — fail closed; synthetic tests may proceed |
| B-06/D-21 | Resource defaults | 10MB/50k rows | **PROPOSED ONLY** — candidates, not approved limits |

Carried open decisions still relevant: #51 retention durations,
#36 LICENSE, #37 threat-model timing, D-05 metrics, D-06
thresholds, D-07 platform.

## 5. Persona review outcome

8 PASS / 14 CONDITIONAL / 0 FAIL. All CONDITIONALs map to named
decisions (§4) or future milestones (M04 GUI, M05 workflow,
M06 approvals) — none indicate a planning defect. P02 recorded a
genuine dissent: M03's 29 requirements may exceed one reviewable
cycle; optional split M03a (formats+import) / M03b (export+
round-trip) is Brian's sequencing choice at authorization.

## 6. Boundary confirmations

- No code, migration, schema, or dependency change made
- No issue or milestone closed; no duplicates created
- Historical persona verdicts and decision logs preserved
- M02 CLOSED status unchanged; M03 NOT authorized for build
- All proposed performance figures remain provisional (D-06)

**WP0 gate status:** M02 carryforward blockers affecting M03 are
fully documented (B-01..B-06/D-17..D-22, #51 for REQ-22) —
M03 implementation remains NOT authorized until Brian rules.

**License correction (WP1):** earlier draft wrongly called ezodf
"GPL-family" — corrected: ezodf is MIT (ADR-006; unmaintained
~2015, rejected on maintenance); odfpy is dual GPL-2.0+/Apache-2.0
with Apache-2.0 elected; openpyxl MIT. See M03_ARCHITECTURE §6.

## 7. Recommended next step

Brian reviews PR → rules on B-01..B-06 (D-17..D-22) → issues
explicit M03 implementation authorization (or requests changes
/ split per P02 dissent).
