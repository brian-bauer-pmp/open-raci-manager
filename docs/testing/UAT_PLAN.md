# UAT PLAN — Open RACI Manager

> **STATUS: DRAFT** — pending Brian's approval and SME assignment.

## Participants

- Brian Bauer (Product Owner) — final acceptance authority.
- SME-01 RACI Methodology Expert.
- SME-02 Import/Reconciliation SME.
- Additional U01–U04 persona accounts with synthetic data.

## UAT scenarios

### UAT-01: End-to-end matrix lifecycle (U01)

1. Log in as U01 Administrator.
2. Create a RACI matrix with ≥5 activities.
3. Assign R/A/C/I values; verify single-Accountable rule.
4. Publish version 1.
5. Attempt to edit the published matrix — verify it is blocked.
6. Create draft version 2, edit, publish.
7. Verify version 1 remains viewable and unchanged.

**Pass criteria:** all steps succeed; published versions immutable;
audit trail shows all actions.

### UAT-02: Spreadsheet import with match confirmation (U01 + SME-02)

1. Prepare a synthetic spreadsheet per agreed format.
2. Run import as U01.
3. Review suggested matches; confirm some, reject others.
4. Verify unconfirmed suggestions were not applied.
5. Complete reconciliation of remaining discrepancies.

**Pass criteria:** no match applied without human confirmation;
discrepancies resolved or explicitly accepted.

### UAT-03: Ownership transfer sign-off (U01 + U04)

1. As U01, initiate ownership transfer for an activity.
2. As U04 Contributor, verify inability to approve/sign off.
3. As U01, record sign-off.
4. Verify transfer becomes effective and audit records exist.

**Pass criteria:** transfer ineffective before sign-off; sign-off
attributed correctly in audit.

### UAT-04: Persona access review (all personas)

1. Exercise each row of `docs/personas/PERMISSIONS.md`.
2. Verify denied actions return authorization errors.

**Pass criteria:** every prohibited action is denied server-side.

### UAT-05: Accessibility walkthrough (SME-04)

1. Navigate key flows using keyboard only.
2. Verify with a screen reader.
3. Check contrast and focus indicators.

**Pass criteria:** WCAG 2.2 AA conformance on covered flows.

## Exit criteria

- All scenarios executed with recorded evidence.
- Defects triaged; blockers resolved or accepted by Brian.
- Brian sign-off recorded before milestone completion.
