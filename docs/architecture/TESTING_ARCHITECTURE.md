# TESTING ARCHITECTURE — M02 (PROPOSED)

> **STATUS: PROPOSED — pending Brian's approval.**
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

## CI integration

- GitHub Actions: pytest (unit+integration) on every PR;
  Playwright E2E on PRs touching frontend; contract tests on API
  changes; doc validators (D1/D2/D3) always.
- Required check `validate` remains the gate; additional checks
  added as jobs under the same workflow (names recorded before
  being made required — needs Brian approval to extend
  protection contexts).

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
