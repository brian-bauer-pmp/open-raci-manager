# ADR-005: Technology Stack Selection

- **Date:** 2026-12-30
- **Status:** **APPROVED ARCHITECTURE DIRECTION for M02 planning**
  (per DEVIN-006 authorization, 2026-12-30). Final implementation
  details remain subject to validation (e.g., ODS round-trip
  testing per ADR-006, framework versions at implementation time).
  No application functionality implemented during M01.
- **Milestone:** M02
- **Related issues:** #2, #9 (M02-01)

## Context

M02 requires a technology stack for the modular monolith. The stack
must support: server-side authorization, immutable versioning,
XLSX/ODS import-export, an accessible HTML interface with
themes/font sizing, pytest/Playwright-compatible testing, Docker
development, GitHub Actions CI, and a clean boundary for future AI
integration.

## Evaluation

### Candidate stack (per DEVIN-004 Task 8)

| Layer | Choice | Rationale |
|-------|--------|-----------|
| Frontend | React + TypeScript | Mature ecosystem, strong accessibility libraries (react-aria, axe-core), large hiring/AI-tooling pool, static build suits WCAG 2.2 AA work |
| Backend | Python + FastAPI | FastAPI gives typed OpenAPI contracts (supports NFR-03/API_STANDARDS), easy modular structure matching our module boundaries, excellent pytest integration, strong AI/ML library adjacency for future ai-gateway |
| Database | PostgreSQL | Relational fit for RACI entity model, JSONB for flexible audit payloads, row-level security option for defense-in-depth authz, mature backup/immutability patterns |
| Dev environment | Docker | Reproducible dev/CI parity, containerized Postgres, simple onboarding |
| Testing | pytest + Playwright | pytest: unit/integration/API contract tests; Playwright: E2E + accessibility scanning (axe) across browsers |
| Automation | GitHub Actions | Already in use (`repo-validation.yml`); native PR checks integrate with required `validate` status check |
| Spreadsheets | openpyxl (XLSX, MIT) + odfpy (ODS, dual GPL-2.0+/Apache-2.0 — Apache-2.0 elected per ADR-006) | openpyxl is the standard XLSX library; odfpy is the de facto ODS standard (pandas dependency) |

### Evaluation criteria

| Criterion | Assessment |
|-----------|------------|
| Technical suitability | Strong — FastAPI+Postgres fit relational RACI model and audit immutability |
| Scalability | Strong — stateless API, Postgres scales vertically then read-replicas; module extraction path preserved |
| Maintainability | Strong — typed contracts (TS + Pydantic), conventional structure |
| Security | Strong — server-side authz natural in FastAPI dependencies; parameterized queries via SQLAlchemy/SQLModel |
| Accessibility | Good — React + ARIA + axe-core; requires discipline, covered by A11Y tests |
| Licensing | All permissive OSS (MIT/Apache/PostgreSQL license) — no cost barriers |
| Devin compatibility | Strong — Python/TS are Devin's strongest languages; pytest/Playwright well-supported |
| AI readiness | Strong — Python AI ecosystem (future ai-gateway), feature-flag boundary already designed |
| Dev complexity | Moderate — two languages (TS/Python) but clear frontend/backend split; Docker mitigates env drift |

### Alternatives considered

- **Django + HTMX:** simpler, but weaker API contract tooling and
  less alignment with future AI services.
- **Node/TypeScript end-to-end (NestJS + React):** single language
  benefit, but Python's data/spreadsheet/AI ecosystem is stronger
  for this domain.
- **SQLite:** insufficient for concurrent-change detection and
  audit integrity at target scale.

## Decision (proposed)

Adopt: **React + TypeScript · Python + FastAPI · PostgreSQL ·
Docker · pytest + Playwright · GitHub Actions · openpyxl + ezodf**

## Consequences

- Two-language codebase requires clear module/interface discipline —
  enforced by ARCHITECTURE.md boundaries and contract tests.
- ODS handled by `odfpy` under Apache-2.0 election (ADR-006);
  round-trip tests mandatory in M03.
- ADR-005 direction approved for M02 planning; issues #2/#9 track it.

## Open questions for Brian

1. Approve stack as proposed or amend?
2. ODS export required, or is ODS import-only acceptable? (PR-17
   currently says import **and** export for both formats.)
3. Any organizational constraint on languages/frameworks?
