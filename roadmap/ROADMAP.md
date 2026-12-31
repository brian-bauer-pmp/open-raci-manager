# ROADMAP — Open RACI Manager

> **STATUS: DRAFT** — milestone sequence approved per DEVIN-001;
> no dates assigned pending Brian's prioritization.

## Milestones

| ID | Milestone | Scope | Status |
|----|-----------|-------|--------|
| M01 | Repository Governance | This setup: policies, docs, tracking, CI checks | Closed (PR #8, 2026-12-30; see MILESTONES.md) |
| M02 | Architecture and Data Model | Finalize architecture, data model, API contracts; foundation implementation cycles 1–4 merged (PRs #24–#34); all 16 doc dispositions ratified (DEVIN-022); 13 issues closed (DEVIN-023) | **Closed 2026-12-31** — milestone #2, Brian-authorized (DEVIN-023); see MILESTONES.md + project/RETROSPECTIVES.md RETRO-001 |
| M03 | Spreadsheet Integration | Import pipeline, formats, ingestion | Not Started |
| M04 | RACI GUI | Web UI for matrices, personas, accessibility | Not Started |
| M05 | Matching and Reconciliation | Suggested matches, human confirmation | Not Started |
| M06 | Governance and Audit | Audit trail, immutability, ownership sign-off | Not Started |
| M07 | Integrated MVP | End-to-end integration, UAT, release candidate | Not Started |

## Sequencing notes

- M01 precedes all application work.
- M02 decisions gate M03–M06 implementation details.
- M05 depends on M03 import pipeline.
- M06 audit foundations may begin in M02 and complete before M07.
- M07 requires all prior milestones and UAT sign-off.

## Open inputs needed from Brian

- ~~Technology stack~~ — RESOLVED: ADR-005 approved direction
  (React+TS, FastAPI, PostgreSQL, Docker, pytest+Playwright,
  openpyxl+ODS library); ODS library per ADR-006 = odfpy under
  Apache-2.0 election (ezodf evaluated and rejected on
  maintenance grounds — MIT license, unmaintained since ~2015);
  implemented in M02 foundation.
- ~~Spreadsheet formats~~ — DIRECTION RECORDED (B-01/D-17,
  2026-12-31): XLSX+ODS import/export/template; versions +
  fidelity limits still need acceptance evidence. See
  docs/governance/M03_M07_REBASELINE.md for revised M03–M07 plan.
- Priority ordering within milestones.
- Target release timeframe (for planning only).
