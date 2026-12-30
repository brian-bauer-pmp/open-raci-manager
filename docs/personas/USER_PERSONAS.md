# USER PERSONAS — Open RACI Manager

> **STATUS: DRAFT** — persona definitions derived from the governance
> preamble; details pending Brian's approval.

## U01: Administrator (TPM)

- Technical Program Manager responsible for RACI governance.
- Manages users, matrices, imports, and publishes versions.
- Performs reconciliation and ownership transfers.
- Needs: full operational access, audit visibility, publish rights.

## U02: Executive

- Senior stakeholder needing oversight of accountability.
- Read-only access to published RACI versions and reports.
- Needs: dashboards, export, historical visibility.
- Must not modify matrices.

## U03: Reader

- General user consulting published RACI assignments.
- Read-only access to published matrices they are authorized to see.
- Needs: search, filter, clear display of responsibilities.

## U04: Contributor

- Team member proposing updates to RACI assignments.
- Can create/edit drafts subject to approval workflow.
- Cannot publish versions.
- **May sign an ownership-transfer request when explicitly
  designated as an authorized signatory** — signatory authority is
  independent of the Contributor role (corrected DEVIN-005).

## Traceability

Permissions for each persona are defined in
`docs/personas/PERMISSIONS.md`; tests per persona are listed in
`docs/testing/TEST_CASES.md` and `docs/requirements/TRACEABILITY.md`.
