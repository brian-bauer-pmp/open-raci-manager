# SME PERSONAS — Open RACI Manager

> **STATUS: DRAFT** — subject-matter expert roles for validation
> and UAT, pending Brian's approval.

Subject matter experts are not application user personas; they are
stakeholders who validate domain correctness.

## SME-01: RACI Methodology Expert

- Validates RACI assignment rules (e.g., single Accountable,
  appropriate C/I usage).
- Reviews reconciliation outcomes and ownership-transfer rules.
- Participates in UAT scenarios in `docs/testing/UAT_PLAN.md`.

## SME-02: Import/Reconciliation SME

- Provides representative spreadsheet formats.
- Validates suggested-match quality and reconciliation UX.
- Confirms that human confirmation is required for matches.

## SME-03: Security/Compliance Reviewer

- Reviews authorization model and audit immutability.
- Confirms no confidential data is committed.
- Validates AI safety constraints.

## SME-04: Accessibility Reviewer

- Validates WCAG 2.2 AA conformance of UI deliverables.
- Reviews keyboard navigation, screen-reader support, and contrast.
