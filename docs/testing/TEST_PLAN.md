# TEST PLAN — Open RACI Manager

> **STATUS: DRAFT** — pending Brian's approval.

## Test categories (mandatory per PR)

### Application changes — T1, T2, T3

- **T1 Unit testing:** module-level tests; fast, isolated, no I/O.
- **T2 Integration testing:** API contracts, module boundaries,
  database interactions, authorization enforcement.
- **T3 End-to-end testing:** critical user journeys per persona.

### Documentation-only changes

Three appropriate documentation verification categories:

- **D1 Link & structure validation:** all referenced files exist,
  markdown renders, no broken links.
- **D2 Consistency check:** terminology per GLOSSARY, no
  contradictions between docs.
- **D3 Governance check:** required sections present, statuses
  accurately labeled (draft vs approved).

### Additional categories when applicable

- **Security:** negative authorization tests per persona.
- **Accessibility:** WCAG 2.2 AA checks on UI changes.
- **Data integrity:** immutability of published versions and audit
  records.
- **Regression:** rerun affected prior tests.
- **AI safety:** see `AI_SAFETY_TEST_PLAN.md`.
- **Performance:** see `PERFORMANCE_TEST_PLAN.md`.

## Strategy

- Automated tests run in CI via `.github/workflows/`.
- Test evidence recorded in `TEST_EVIDENCE.md` per PR.
- Manual tests require exact step-by-step instructions in the PR.
- Never report a test as passed unless executed; label unexecuted
  tests explicitly.
- Synthetic test data only — no real names, emails, or confidential
  data.

## Personas under test

U01 Administrator (TPM), U02 Executive, U03 Reader, U04 Contributor
(see `docs/personas/`).

## Signatory authorization tests (SIGN-*)

Defined in `docs/testing/TEST_CASES.md`. Mandatory positive and
negative coverage: designated U04 may sign; undesignated signers
across all personas are denied; proposer/initiator self-sign is
denied; sign-offs are timestamped and attributed. Signatory
authority is independent of application role (FR-04.6–04.9).
