# TEST CASES — Open RACI Manager

> **STATUS: DRAFT** — test cases derived from draft requirements.
> IDs are stable; link each to requirements and personas.

## Authorization tests (negative — mandatory)

| ID | Persona | Action attempted | Expected | Req |
|----|---------|------------------|----------|-----|
| AUTH-01 | U02 Executive | Edit a matrix | 403 Forbidden | FR-06 |
| AUTH-02 | U03 Reader | Publish a version | 403 Forbidden | FR-06 |
| AUTH-03 | U04 Contributor | Approve own draft | 403 Forbidden | FR-06 |
| AUTH-04 | U04 Contributor | Publish version | 403 Forbidden | FR-06 |
| AUTH-05 | U03 Reader | Access audit records | 403 Forbidden | FR-05 |
| AUTH-06 | Any | Modify published version | 403/409 | FR-02 |
| AUTH-07 | Any | Modify audit record | 403 | FR-05 |

## RACI core tests

| ID | Description | Category | Req |
|----|-------------|----------|-----|
| RACI-01 | Create matrix with activities and assignments | T1/T3 | FR-01 |
| RACI-02 | Enforce single Accountable per activity | T1/T2 | FR-01.2 |
| RACI-03 | Publish creates immutable version | T2/T3 | FR-02 |
| RACI-04 | Historical versions remain readable | T2/T3 | FR-02.2 |
| RACI-05 | Attempt to edit published version fails | T2 | FR-02.1 |

## Import & matching tests

| ID | Description | Category | Req |
|----|-------------|----------|-----|
| IMP-01 | Import valid spreadsheet | T2/T3 | FR-03.1 |
| IMP-02 | Malformed spreadsheet rejected with errors | T2 | FR-03.1 |
| MAT-01 | Suggested match requires human confirmation | T2/T3 | FR-03.3 |
| MAT-02 | Unconfirmed suggestion is not applied | T2 | FR-03.3 |
| MAT-03 | Reconciliation resolves discrepancies | T3 | FR-03.4 |

## Ownership transfer tests

| ID | Description | Category | Req |
|----|-------------|----------|-----|
| OWN-01 | Initiate transfer requires valid parties | T2 | FR-04.1 |
| OWN-02 | Transfer not effective without sign-off | T2/T3 | FR-04.2 |
| OWN-03 | Sign-off recorded in audit trail | T2 | FR-04.2, FR-05 |
| OWN-04 | AI cannot approve transfer (flag off) | AI-safety | FR-04.3 |

## Audit tests

| ID | Description | Category | Req |
|----|-------------|----------|-----|
| AUD-01 | Mutation produces audit record with actor/timestamp | T2 | FR-05.1 |
| AUD-02 | Audit records cannot be updated or deleted | T2 | FR-05.2 |

## Accessibility tests

| ID | Description | Category | Req |
|----|-------------|----------|-----|
| A11Y-01 | Keyboard navigation of matrix UI | E2E a11y | NFR-01 |
| A11Y-02 | Screen-reader labels on interactive elements | E2E a11y | NFR-01 |
| A11Y-03 | Contrast ratios meet WCAG 2.2 AA | Automated a11y | NFR-01 |
