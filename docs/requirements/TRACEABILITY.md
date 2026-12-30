# TRACEABILITY — Open RACI Manager

> **STATUS: DRAFT** — based on draft requirements pending approval.

Traceability links requirements → modules → tests. Update this
matrix whenever requirements, architecture, or tests change.

## Requirement → Module → Test traceability

| Req ID | Requirement (summary) | Module | Test categories | Test references |
|--------|----------------------|--------|-----------------|-----------------|
| FR-01 | RACI matrix management | raci-core | T1, T2, T3 | TBD (M04) |
| FR-02 | Versioning & immutability | raci-core, audit | T1, T2, T3 + data-integrity | TBD (M06) |
| FR-03 | Spreadsheet import & reconciliation | import, matching | T1, T2, T3 | TBD (M03, M05) |
| FR-04 | Ownership transfer & sign-off | raci-core, audit | T1, T2, T3 + security | TBD (M06) |
| FR-05 | Audit logging | audit | T1, T2 + data-integrity | TBD (M06) |
| FR-06 | Server-side authorization | authz | T1, T2, T3 + security | TBD (M04) |
| FR-07 | AI readiness (disabled by default) | ai-gateway | T1, T2 + AI-safety | TBD (M05+) |
| NFR-01 | WCAG 2.2 AA accessibility | frontend | E2E accessibility | TBD (M04) |
| NFR-02 | Modular monolith | all | architecture review | TBD |
| NFR-03 | API contracts & versioning | api | T2 contract tests | TBD |

## Persona → permission → test traceability

| Persona | Key permissions | Prohibited actions | Test refs |
|---------|-----------------|--------------------|-----------|
| U01 Administrator (TPM) | Manage matrices, users, publish versions | Merge PRs (process rule) | TBD |
| U02 Executive | Read published matrices, reports | Modify matrices, publish | TBD |
| U03 Reader | Read published matrices | Modify anything | TBD |
| U04 Contributor | Propose edits, submit for approval | Publish, approve own changes | TBD |

## Governance rule traceability

| Rule | Enforcement | Evidence |
|------|-------------|----------|
| No direct pushes to main | Branch protection | `.github/workflows/` + GitHub settings |
| No Devin merges | Branch protection + policy | PR review by Brian only |
| Human confirmation of matches | FR-03.3 | Matching tests (M05) |
| Ownership sign-off | FR-04.2 | Transfer tests (M06) |
| Server-side authorization | FR-06 | Negative authz tests (M04+) |
| AI disabled by default | FR-07.1 | AI-safety tests |
