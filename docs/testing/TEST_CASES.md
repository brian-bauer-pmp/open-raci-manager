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

## Signatory authorization tests (SIGN-*)

Signatory authority is independent of application role; only
explicitly designated signatories may sign, and self-approval is
prohibited (FR-04.6–04.9, PR-09/PR-21/PR-24).

| ID | Persona | Scenario | Expected | Req |
|----|---------|----------|----------|-----|
| SIGN-01 | U04 Contributor | Sign transfer while designated signatory | Allowed; timestamped, attributed | FR-04.7 |
| SIGN-02 | U04 Contributor | Sign transfer with NO designation | 403 Forbidden | FR-04.8 |
| SIGN-03 | U01 Administrator | Sign transfer with NO designation | 403 Forbidden | FR-04.8 |
| SIGN-04 | U02 Executive | Sign transfer while designated | Allowed | FR-04.7 |
| SIGN-05 | U03 Reader | Sign transfer while designated | Allowed | FR-04.7 |
| SIGN-06 | Any proposer | Sign own initiated transfer (self-approval) | 403 Forbidden | FR-04.8 |
| SIGN-07 | Any | Verify sign-off records timestamp + signatory identity | Audit entry complete | FR-04.8, PR-21 |
| SIGN-08 | U01 Admin | Admin reassignment without independent authorization | 403 Forbidden | FR-04.5, PR-22 |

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

## M02 foundation tests — Cycle 4 (DEVIN-015, backend/API)

IDs stable; executed results recorded in TEST_PLAN.md §Cycle-4
execution record and TEST_EVIDENCE.md DEVIN-015.

| ID | Description | Category | Req / control |
|----|-------------|----------|---------------|
| GRANT-01 | Same role at multiple DISTINCT scopes allowed; exact duplicate -> 409 | T2 | PR-24, Q2/A2, CTRL-004 |
| GRANT-02 | Duplicate GLOBAL grant rejected (NULLS NOT DISTINCT, scope_id NULL) | T2 | PR-24, D3, CTRL-004 |
| GRANT-03 | Half-scoped grant (scope_type XOR scope_id) rejected at DB CHECK | T2 | Q2/A2, CTRL-004 |
| DENY-01 | Admin authz/policy denials write `<action>.denied` audit events with real actor_role | T2/security | FR-05, FR-06, CTRL-004 |
| DRAFT-01 | U04 project-scoped own-draft lifecycle: create/row/assignment/rename | T2/T3 | FR-06, AUTHZ U04, CTRL-004 |
| DRAFT-02 | U04 denied: others' draft, out-of-scope, locked matrix | T2/security | FR-06, CTRL-004 |
| DRAFT-03 | U04 publish attempt denied (NA-02; publish U01-only) | T2/security | AUTH-04, CTRL-004 |
| ME-01 | GET /me returns principal identity, roles, grants, prefs | T2 | API_CONTRACTS, CTRL-004 |
| ME-02 | PUT /me/preferences own-only partial upsert; font_size validated; audited | T2 | API_CONTRACTS, CTRL-004 |

Categories not applicable this cycle: T3 browser E2E (no UI
changes — M04), accessibility automated scans (no UI), performance
(load testing deferred — PERF plan M07), AI safety (no AI surface).
Concurrence/regression: existing deterministic concurrency and
immutability suites re-run unchanged (75/75 PASS).

## DEVIN-017 additions — persona/privacy test mapping

No new executable test cases (docs-only cycle). X02's future
acceptance tests are provisionally mapped and remain NOT YET
TESTABLE until their milestones:

| Proposed ID | Persona | Requirement | Objective | Status |
|---|---|---|---|---|
| PRIV-01 | X02 | R-07 / retention policy | Retention-deletion vs immutable-history coherence evidence | NOT YET TESTABLE — M06 |
| PRIV-02 | X02 | data minimization | Personal-data inventory completeness review | NOT YET TESTABLE — M03/M06 |
| PRIV-03 | X02 | export control | Export authorization negative tests | NOT YET TESTABLE — M05/M06 |
| PRIV-04 | X02 | AI boundaries | No unreviewed PII path to AI features | NOT YET TESTABLE — M05/M07 |

These IDs are reserved placeholders; promote to full test-case
definitions when their milestone scope is authorized.

## DEVIN-024 additions — M03 planned test cases

No new executable test cases (docs-only cycle). M03 acceptance
tests are fully enumerated as PLANNED in
`docs/testing/M03_TEST_MATRIX.md` (~120 cases across D1/D2/D3:
TPL/FIX/MAP/VAL/NEG/JOB/AUD/MAT/API/IMM/BND/EXP/RT/SEC/PRIV/
UX/A11Y/PERF/DOC/AUTHZ families). Status: **PLANNED — none
executed**; promotion to executable cases occurs only after
Brian authorizes M03 implementation. PRIV-01..04-style
retention tests remain gated on #51; PERF thresholds gated on
D-06. Placeholder reservation only — IDs are not yet bound to
test functions.
