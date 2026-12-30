# REQUIREMENTS — Open RACI Manager

> **STATUS: DRAFT — NOT APPROVED**
>
> The complete approved requirements document was not available in
> the repository at the time of DEVIN-001. The requirements below are
> derived from the DEVIN-001 governance preamble and are **proposed
> drafts pending Brian Bauer's approval**. They must not be treated
> as approved requirements until explicitly confirmed.
>
> Missing information to be supplied by Brian:
> - Functional requirements for spreadsheet import formats.
> - Matching/reconciliation algorithm requirements.
> - Audit retention and immutability requirements detail.
> - Non-functional requirements (performance, scale targets).

## Functional requirements (draft)

### FR-01: RACI matrix management

- FR-01.1: Create, edit, and view RACI matrices composed of
  activities, roles, and persons.
- FR-01.2: Assign exactly one Accountable per activity.
- FR-01.3: Support standard RACI assignments plus explicit
  "Not Responsible" / unassigned states.

### FR-02: Versioning and immutability

- FR-02.1: Every published RACI version is immutable.
- FR-02.2: Historical versions remain accessible and auditable.
- FR-02.3: Publishing requires human authorization; AI may never
  publish.

### FR-03: Spreadsheet import and reconciliation

- FR-03.1: Import RACI data from spreadsheets (format TBD).
- FR-03.2: Produce suggested matches between imported rows and
  existing records.
- FR-03.3: Require human confirmation of every suggested match.
- FR-03.4: Support reconciliation of discrepancies.

### FR-04: Ownership transfer

- FR-04.1: Support ownership transfer workflows.
- FR-04.2: Require sign-off recorded before a transfer is effective.
- FR-04.3: AI may never approve ownership changes.

### FR-05: Audit

- FR-05.1: Record all mutations with actor, timestamp, and change.
- FR-05.2: Audit records are immutable.

### FR-06: Authorization

- FR-06.1: Enforce server-side authorization for every operation.
- FR-06.2: Permissions are defined per persona
  (see `docs/personas/PERMISSIONS.md`).

### FR-07: AI readiness

- FR-07.1: AI features exist behind a disabled-by-default flag.
- FR-07.2: AI recommendations require human authorization before
  taking effect.
- FR-07.3: AI may not approve ownership changes or publish versions.

## Non-functional requirements (draft)

- NFR-01: Target WCAG 2.2 Level AA accessibility.
- NFR-02: Modular monolith architecture with documented boundaries.
- NFR-03: Documented and versioned API contracts.
- NFR-04: Consistent terminology per `docs/governance/GLOSSARY.md`.
