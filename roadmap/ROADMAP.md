# ROADMAP — Open RACI Manager

> **STATUS: DRAFT** — milestone sequence approved per DEVIN-001;
> no dates assigned pending Brian's prioritization.

## Milestones

| ID | Milestone | Scope | Status |
|----|-----------|-------|--------|
| M01 | Repository Governance | This setup: policies, docs, tracking, CI checks | In Progress |
| M02 | Architecture and Data Model | Finalize architecture, data model, API contracts | Not Started |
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

- Technology stack: ADR-005 proposal ready (React+TS, FastAPI,
  PostgreSQL, Docker, pytest+Playwright, openpyxl+ezodf) — awaiting
  Brian's approval (issue #2 / #9).
- Spreadsheet formats to support.
- Priority ordering within milestones.
- Target release timeframe (for planning only).
