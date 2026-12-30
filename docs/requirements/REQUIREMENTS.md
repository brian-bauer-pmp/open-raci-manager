# REQUIREMENTS — Open RACI Manager

> **STATUS: APPROVED BASELINE — pending merge of PR #8**
>
> Brian Bauer approved PR-01 through PR-25 as the M01 requirements
> baseline on 2026-12-30 (recorded in `project/DECISION_LOG.md`,
> DEVIN-007). Approval is **subject to final verification and the
> actual merge of PR #8** — this baseline becomes effective on
> `main` only when PR #8 merges. Issue #1 tracks this.
>
> The FR/NFR draft sections below remain **DRAFT** pending detailed
> elaboration in M02; the PR-xx preserved requirements are the
> approved baseline. Open items (matching algorithm detail, audit
> retention, NFR targets) remain OPEN — see issue #1 notes.

## Approved product requirements (to preserve)

The following requirements are **preserved product requirements**
sourced from the approved DEVIN-002/DEVIN-004/DEVIN-006 preambles.
**Brian approved PR-01…PR-25 as the M01 requirements baseline on
2026-12-30** (effective upon PR #8 merge).

| ID | Requirement | Source |
|----|-------------|--------|
| PR-01 | Immutable historical RACI records | DEVIN-002 preamble |
| PR-02 | Permanent change tracking | DEVIN-002 preamble |
| PR-03 | Human-confirmed matching (no auto-apply) | DEVIN-002 preamble |
| PR-04 | Excel XLSX and OpenDocument ODS import support | DEVIN-002 preamble |
| PR-05 | Timestamped spreadsheet imports | DEVIN-002 preamble |
| PR-06 | Uploader identity recorded on imports | DEVIN-002 preamble |
| PR-07 | Locked RACI protection (locked matrices cannot be modified) | DEVIN-002 preamble |
| PR-08 | Ownership-transfer sign-offs | DEVIN-002 preamble |
| PR-09 | Secondary signatories for transfers | DEVIN-002 preamble |
| PR-10 | Controlled administrative reassignment | DEVIN-002 preamble |
| PR-11 | Server-side authorization | DEVIN-002 preamble |
| PR-12 | Accessible HTML interface | DEVIN-002 preamble |
| PR-13 | Configurable themes and font sizes | DEVIN-002 preamble |
| PR-14 | Persona-linked acceptance testing | DEVIN-002 preamble |
| PR-15 | Scalable modular architecture | DEVIN-002 preamble |
| PR-16 | AI readiness with AI disabled by default | DEVIN-002 preamble |
| PR-17 | XLSX **and ODS import and export** | DEVIN-004 preamble |
| PR-18 | Downloadable RACI-specific templates | DEVIN-004 preamble |
| PR-19 | Line-by-line reconciliation | DEVIN-004 preamble |
| PR-20 | Concurrent-change detection | DEVIN-004 preamble |
| PR-21 | Timestamped ownership-transfer sign-offs | DEVIN-004 preamble |
| PR-22 | Independently authorized administrative reassignment | DEVIN-004 preamble |
| PR-23 | Configurable colors, themes, and font sizes | DEVIN-004 preamble |
| PR-24 | Application roles separate from signatory authority | DEVIN-004 preamble |
| PR-25 | Human approval required for AI recommendations | DEVIN-004 preamble |

## Functional requirements (draft)

### FR-01: RACI matrix management

- FR-01.1: Create, edit, and view RACI matrices composed of
  activities, roles, and persons.
- FR-01.2: Assign exactly one Accountable per activity.
- FR-01.3: Support standard RACI assignments plus explicit
  "Not Responsible" / unassigned states.
- FR-01.4: Support **locked RACI** state; locked matrices cannot be
  modified (PR-07). Unlock rules TBD.

### FR-02: Versioning and immutability

- FR-02.1: Every published RACI version is immutable.
- FR-02.2: Historical versions remain accessible and auditable.
- FR-02.3: Publishing requires human authorization; AI may never
  publish.

### FR-03: Spreadsheet import and reconciliation

- FR-03.1: Import RACI data from spreadsheets in **XLSX and ODS**
  formats (PR-04/PR-17); CSV support TBD.
- FR-03.2: **Export** RACI data to XLSX and ODS (PR-17).
- FR-03.3: Provide **downloadable RACI-specific templates** for
  import (PR-18).
- FR-03.4: Every import records a **timestamp** (PR-05) and the
  **uploader identity** (PR-06).
- FR-03.5: Produce suggested matches between imported rows and
  existing records.
- FR-03.6: Require human confirmation of every suggested match
  (PR-03); no auto-apply.
- FR-03.7: Support **line-by-line reconciliation** of imported data
  against existing records (PR-19).
- FR-03.8: Detect **concurrent changes** during import/reconciliation
  and surface conflicts (PR-20).

### FR-04: Ownership transfer

- FR-04.1: Support ownership transfer workflows.
- FR-04.2: Require sign-off recorded before a transfer is effective
  (PR-08); sign-offs are **timestamped** (PR-21).
- FR-04.3: Support **secondary signatories** on transfers (PR-09);
  quorum rules TBD.
- FR-04.4: Support **controlled administrative reassignment** of
  ownership outside the standard transfer flow, with audit
  recording (PR-10); authorization rules TBD.
- FR-04.5: Administrative reassignment requires **independent
  authorization** separate from the initiating actor (PR-22).
- FR-04.6: Application **roles are separate from signatory
  authority** — holding a role does not confer sign-off rights;
  signatory authority is granted explicitly per transfer (PR-24).
- FR-04.7: A **Contributor (U04) may sign an ownership-transfer
  request when explicitly designated as an authorized signatory**;
  signatories may be designated from any of the four personas.
- FR-04.8: **Undesignated signing is prohibited** for all personas;
  **self-approval is prohibited** (proposer/initiator may not sign);
  sign-offs are timestamped and recorded with signatory identity.
- FR-04.9: AI may never approve ownership changes.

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

- NFR-01: Target WCAG 2.2 Level AA accessibility (PR-12).
- NFR-02: Modular monolith architecture with documented boundaries
  (PR-15).
- NFR-03: Documented and versioned API contracts.
- NFR-04: Consistent terminology per `docs/governance/GLOSSARY.md`.
- NFR-05: HTML interface supports **configurable colors, themes,
  and font sizes** (PR-13/PR-23).
- NFR-06: Permanent change tracking / audit history (PR-01, PR-02)
  — detail TBD.
- NFR-07: Concurrent-change detection on shared records (PR-20) —
  mechanism TBD (e.g., optimistic concurrency/version checks).
