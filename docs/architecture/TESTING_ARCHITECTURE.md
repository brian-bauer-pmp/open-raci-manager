# TESTING ARCHITECTURE — M02 (PROPOSED)

> **STATUS: APPROVED — Brian's DEVIN-022 ratification (2026-12-31); see docs/governance/M02_DOCUMENT_RATIFICATION_PACKETS.md (issue #23; Q10 originally
> directional DEVIN-009).** Approach + tooling ratified as
> implemented. **Residual:** `pytest` required-check promotion
> remains APPROVED-but-NOT-APPLIED — tracked as issue #53 /
> D-04; Brian admin action required.
> Preserves all testing obligations deferred from M01 (N/A
> dispositions were app-level only).

## Test layers

| Layer | Tool | Scope | Category |
|-------|------|-------|----------|
| Unit | pytest | Module logic, validators, state machine | T1 |
| Integration | pytest + test DB (Postgres service container) | API + DB, module boundaries, authz | T2 |
| Contract | OpenAPI snapshot + schemathesis/pytest | API conforms to spec | T2 |
| Authz negative | pytest parametric per persona | Every restricted capability × U01–U04 | T2 + security |
| Signatory | pytest state-machine tests | SIGN-01…08 | T2 + security |
| DB integrity | pytest + triggers inspection | Immutability, constraints, audit append-only | T2 + data-integrity |
| Spreadsheet round-trip | pytest + openpyxl/odfpy | XLSX/ODS import/export lossless | T2 |
| Accessibility | axe-core + Playwright | WCAG 2.2 AA automated checks | E2E a11y |
| E2E | Playwright | Persona journeys U01–U04 | T3 |
| Security | pytest + OWASP ZAP (scheduled) | Auth, injection, file-upload attacks | security |
| Performance | k6/locust (deferred to M07) | Targets in SECURITY_SCALABILITY.md | perf |
| UAT | manual per UAT_PLAN.md | Human sign-off | UAT |
| AI safety | pytest | AI-01…07 | AI-safety |
| UI visual regression | screenshot diff (Playwright) — P12 | Component/page snapshots | visual (M04+) |
| UI responsive/cross-browser | Playwright projects — P12 | Desktop/tablet/mobile × browsers | visual (M04+) |
| UI interaction E2E | Playwright — P12 | RACI grid edit/search/filter/sort, forms, states | E2E (M04+) |
| Frontend performance | Lighthouse/Web Vitals — P12 | LCP, INP, CLS with documented env + thresholds | perf (M07) |

## Frontend experience quality gates (P12 — DEVIN-012 addendum)

P12 (Principal Frontend Experience and Interaction Architect) owns
visual excellence, interaction quality, design-system consistency,
and frontend responsiveness; P08/V04 retain WCAG 2.2 AA ownership —
P12 reviews accessibility in coordination, never overrides it.
The canonical rubric UI-01…UI-17, milestone gates, acceptance
rules, and per-persona review matrix live in
`docs/testing/UI_QUALITY_CHECKLIST.md`.

- **M02 (now):** review frontend scaffold + proposed design-system
  architecture only. UI-only tests are **NOT YET TESTABLE** —
  deferred honestly, never reported as PASS.
- **M04:** visual regression baselines, responsive matrix
  (desktop/tablet/mobile), cross-browser E2E, task-based usability
  sessions, interaction tests for grid editing/search/filter/sort,
  loading/empty/error states, keyboard/touch alternatives,
  high-contrast/zoom/reduced-motion checks.
- **M07:** Core Web Vitals (LCP, INP, CLS) measured in a documented
  environment against approved thresholds; usability evidence per
  UAT_PLAN. Thresholds and environments must be recorded before
  tests run.
- Thresholds/environments for all UI checks are **OPEN** — proposed
  at M04 planning; no numeric targets invented here.

## Requirement → test mapping (summary)

| Req group | Primary tests | Milestone |
|-----------|---------------|-----------|
| FR-01 RACI mgmt | unit + E2E | M04 |
| FR-02 versioning/immutability | DB integrity + unit | M06 |
| FR-03 spreadsheet | round-trip + import E2E | M03 |
| FR-04 ownership/signatory | state machine + SIGN-* | M06 |
| FR-05 audit | integrity + append-only | M06 |
| FR-06 authz | negative matrix all personas | M04 |
| FR-07 AI | AI-01…07 | M05+ (flag-gated) |
| NFR-01 a11y | axe + Playwright a11y | M04 |
| NFR-05 themes/fonts | unit + E2E prefs | M04 |
| NFR-07 concurrency | optimistic-lock tests | M03/M05 |

## CI integration (Q10 — progressive gates, DEVIN-009)

Approved direction (G9, DEVIN-011): progressive CI — unit and
integration checks become **required** no earlier than M03, and
only after they exist and run reliably; every check must be
runnable before it is added; the existing `validate` check stays
required and is never weakened. Proposed gate schedule:

| Milestone | CI checks (proposed) |
|-----------|---------------------|
| M01 (now) | `validate` (D1/D2/D3 doc validators) — existing required check |
| M02 | + schema-lint job (SQL draft syntax check, non-required initially) |
| M03 | + unit tests, spreadsheet round-trip, contract tests |
| M04 | + integration tests, Playwright E2E + a11y, authz negative suite |
| M05 | + security scan (ZAP baseline), AI-safety suite |
| M06 | + full audit-integrity tests |
| M07 | + performance suite (k6), UAT evidence checklist |

- Jobs are added to the existing `repo-validation.yml` workflow (or
  sibling workflows) and must demonstrate reliable runs **before**
  being proposed as required protection contexts; extending
  required checks needs Brian's explicit approval, no earlier
  than M03 per G9.
- The existing required check `validate` remains the gate
  throughout; nothing is weakened or bypassed.

## Test data

Synthetic only: generated personas (`user01@example.test`),
synthetic RACI fixtures, no real names/emails/confidential data.

## Deferred-from-M01 obligations (preserved)

- AUTH-* negative authorization tests → M04.
- SIGN-01…08 → M06.
- A11Y-01…03 → M04.
- UAT-01…05 → M07 (and per-milestone as applicable).
- AI-01…07 → before any AI enablement.
- Performance targets → M07 (targets need Brian approval first).
