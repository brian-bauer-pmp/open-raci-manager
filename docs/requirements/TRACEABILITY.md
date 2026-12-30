# TRACEABILITY — Open RACI Manager

> **STATUS: DRAFT** — based on draft requirements pending approval.
> Updated DEVIN-002: PR-01…PR-16 preserved product requirements
> from the approved preamble are now mapped.

Traceability links requirements → modules → tests. Update this
matrix whenever requirements, architecture, or tests change.

## Requirement → Module → Test traceability

### Preserved product requirements (PR-xx, approved preamble)

| Req ID | Requirement (summary) | Module | Test categories | Test references |
|--------|----------------------|--------|-----------------|-----------------|
| PR-01 | Immutable historical RACI records | raci-core, audit | T2, T3 + data-integrity | RACI-03/05, AUD-02 |
| PR-02 | Permanent change tracking | audit | T2 + data-integrity | AUD-01/02 |
| PR-03 | Human-confirmed matching | matching | T2, T3 + AI-safety | MAT-01/02, AI-05/06 |
| PR-04 | XLSX and ODS import support | import | T2, T3 | IMP-01/02 (extend for ODS) |
| PR-05 | Timestamped imports | import | T1, T2 | IMP-01 (assert timestamp) |
| PR-06 | Uploader identity on imports | import, authz | T2 | IMP-01 (assert uploader) |
| PR-07 | Locked RACI protection | raci-core, authz | T1, T2, T3 | RACI-* (add LOCK-*) |
| PR-08 | Ownership-transfer sign-offs | ownership, audit | T2, T3 | OWN-02/03 |
| PR-09 | Secondary signatories | ownership | T2 | OWN-* (add SEC-SIGN-*) |
| PR-10 | Controlled admin reassignment | ownership, authz | T2 + security | AUTH-* (add ADMIN-REASSIGN-*) |
| PR-11 | Server-side authorization | authz | T1, T2, T3 + security | AUTH-01…07 |
| PR-12 | Accessible HTML interface | frontend | E2E accessibility | A11Y-01…03 |
| PR-13 | Configurable themes/font sizes | frontend | T1, E2E | A11Y-* + UI tests (add THM-*) |
| PR-14 | Persona-linked acceptance testing | testing | UAT | UAT-04, TEST_CASES.md |
| PR-15 | Scalable modular architecture | all | architecture review | ADR-002 |
| PR-16 | AI readiness, disabled by default | ai-gateway | T1, T2 + AI-safety | AI-01…07 |

### Draft functional/non-functional requirements

| Req ID | Requirement (summary) | Module | Test categories | Test references |
|--------|----------------------|--------|-----------------|-----------------|
| FR-01 | RACI matrix management (incl. FR-01.4 lock) | raci-core | T1, T2, T3 | RACI-01/02, LOCK-* |
| FR-02 | Versioning & immutability | raci-core, audit | T1, T2, T3 + data-integrity | RACI-03/04/05 |
| FR-03 | Spreadsheet import & reconciliation (XLSX/ODS, timestamp, uploader) | import, matching | T1, T2, T3 | IMP-01/02, MAT-01…03 |
| FR-04 | Ownership transfer, secondary signatories, admin reassignment | ownership, audit | T1, T2, T3 + security | OWN-01…04, AUTH-* |
| FR-05 | Audit logging | audit | T1, T2 + data-integrity | AUD-01/02 |
| FR-06 | Server-side authorization | authz | T1, T2, T3 + security | AUTH-01…07 |
| FR-07 | AI readiness (disabled by default) | ai-gateway | T1, T2 + AI-safety | AI-01…07 |
| NFR-01 | WCAG 2.2 AA accessibility | frontend | E2E accessibility | A11Y-01…03 |
| NFR-02 | Modular monolith | all | architecture review | ADR-002 |
| NFR-03 | API contracts & versioning | api | T2 contract tests | TBD |
| NFR-04 | Terminology consistency | docs | D2/D3 | validate_docs.py |
| NFR-05 | Themes & font sizes | frontend | T1, E2E | THM-* (to add) |
| NFR-06 | Change tracking | audit | T2 + data-integrity | AUD-01/02 |

## Persona → permission → test traceability

| Persona | Key permissions | Prohibited actions | Test refs |
|---------|-----------------|--------------------|-----------|
| U01 Administrator (TPM) | Manage matrices, users, publish versions, controlled admin reassignment (PR-10) | Merge PRs (process rule) | AUTH-*, OWN-*, UAT-01/02/03 |
| U02 Executive | Read published matrices, reports | Modify matrices, publish | AUTH-01, UAT-04 |
| U03 Reader | Read published matrices | Modify anything | AUTH-02/05, UAT-04 |
| U04 Contributor | Propose edits, propose transfers | Publish, approve own changes, sign off | AUTH-03/04, UAT-03/04 |

## Governance rule traceability

| Rule | Enforcement | Evidence |
|------|-------------|----------|
| No direct pushes to main | Branch protection (verified 2026-12-30) | ADR-001, GitHub API |
| No Devin merges | Policy + Brian's required approval | PR #8 settings |
| Human confirmation of matches | FR-03.4 / PR-03 | MAT-01/02, AI-05/06 |
| Ownership sign-off + secondary signatories | FR-04.2/04.3 / PR-08/09 | OWN-02/03 |
| Locked RACI protection | FR-01.4 / PR-07 | LOCK-* (to add) |
| XLSX/ODS + timestamped, attributed imports | FR-03.1/03.2 / PR-04/05/06 | IMP-* |
| Server-side authorization | FR-06 / PR-11 | AUTH-01…07 |
| AI disabled by default | FR-07 / PR-16 | AI-01…07 |
| WCAG 2.2 AA + themes/fonts | NFR-01/05 / PR-12/13 | A11Y-*, THM-* |
| Persona-linked acceptance testing | PR-14 | UAT-04, TEST_CASES.md |
