# MODULES — Open RACI Manager (M02 Planning)

> **STATUS: APPROVED — Brian's DEVIN-022 ratification (2026-12-31); see docs/governance/M02_DOCUMENT_RATIFICATION_PACKETS.md (issue #10).**
> Implements ADR-005 stack direction. No code in M01/M02-planning.

## Module map

| # | Module | Responsibility | Data ownership |
|---|--------|----------------|----------------|
| 1 | `identity-access` | Authentication, sessions, user accounts, role assignment, signatory grants | users, roles, sessions, signatory_grants |
| 2 | `raci-management` | Matrices, rows/activities, assignments, drafts, lock state | raci_matrices, raci_rows, assignments, drafts |
| 3 | `versioning` | Published baselines, version snapshots, comparison | raci_versions, version_snapshots |
| 4 | `spreadsheet` | XLSX/ODS import/export, template generation, original-file preservation | import_jobs, original_files |
| 5 | `matching` | Suggested matches, reconciliation proposals, conflict detection | match_proposals, reconciliation_items |
| 6 | `ownership` | Transfer state machine, signatures, admin reassignment | ownership_transfers, signatures, approval_requests |
| 7 | `audit` | Append-only audit events, retention policy hooks | audit_events |
| 8 | `reporting` | Read models, dashboards, exports for U02 | read models (derived) |
| 9 | `preferences` | User prefs: theme, colors, font size, a11y settings | user_preferences |
| 10 | `ai-gateway` | Feature-flagged AI recommendations (disabled by default) | ai_recommendations (metadata only) |

## Per-module detail

### 1. identity-access

- **Responsibilities:** authenticate users (see AUTHZ_MODEL.md),
  issue sessions, resolve role + signatory grants per request.
- **Interfaces:** `authenticate()`, `resolve_principal()`,
  `grant_signatory()`, `revoke_signatory()`.
- **Dependencies:** none (foundation module).
- **Authorization boundary:** produces the `Principal` consumed by
  all other modules; no module re-implements authn.
- **Failure handling:** auth failures → 401; grant conflicts → 409.
- **Tests:** unit (token/session), integration (login flows),
  negative authz per persona.

### 2. raci-management

- **Responsibilities:** CRUD for matrices/rows/assignments,
  draft revisions, lock/unlock enforcement (PR-07).
- **Interfaces:** matrix/row/assignment services; emits
  `raci.changed` domain events to audit.
- **Dependencies:** identity-access, audit.
- **Authz boundary:** every mutation checks role + lock state
  server-side.
- **Failure handling:** locked matrix → 409; invalid RACI shape
  (e.g., >1 Accountable) → 422.
- **Tests:** unit (validation), integration (CRUD+lock), E2E
  (U01/U04 flows).

### 3. versioning

- **Responsibilities:** publish drafts as immutable baselines,
  snapshot storage, version comparison.
- **Interfaces:** `publish(draft_id)`, `get_version()`,
  `compare(v1, v2)`.
- **Dependencies:** raci-management, audit.
- **Authz boundary:** publish requires U01 + explicit publish
  permission; AI cannot publish (hard rule).
- **Failure handling:** publish conflicts → 409 with diff summary.
- **Tests:** immutability tests (update/delete attempts fail),
  snapshot integrity, comparison correctness.

### 4. spreadsheet

- **Responsibilities:** parse/validate XLSX (openpyxl) and ODS
  (odfpy/Apache-2.0 per ADR-006), generate downloadable templates,
  preserve original uploaded files, record uploader + timestamp.
- **Interfaces:** `import_job_create()`, `validate()`,
  `export()`, `get_template()`.
- **Dependencies:** identity-access, audit; hands parsed rows to
  `matching`.
- **Authz boundary:** import restricted to U01.
- **Failure handling:** malformed files → structured error report;
  oversized files → reject with limit error.
- **Tests:** round-trip tests (T2), fixture files (synthetic),
  template conformance.

### 5. matching

- **Responsibilities:** generate match proposals between import
  rows and existing records; human-confirmation gate (PR-03);
  line-by-line reconciliation (PR-19); concurrent-change
  detection (PR-20/NFR-07).
- **Interfaces:** `propose_matches()`, `confirm()`, `reject()`,
  `reconcile()`.
- **Dependencies:** spreadsheet, raci-management, audit.
- **Authz boundary:** confirm/reject restricted to U01; proposals
  never auto-apply.
- **Failure handling:** low-confidence → flag for manual entry;
  concurrent edits → conflict record, no silent overwrite.
- **Tests:** matching accuracy fixtures, confirmation-gate tests,
  concurrency tests.

### 6. ownership

- **Responsibilities:** transfer state machine (see
  OWNERSHIP_STATE_MACHINE.md), signature capture, secondary
  signatories, admin reassignment with independent authorization.
- **Interfaces:** `propose_transfer()`, `sign()`, `reject()`,
  `admin_reassign()`.
- **Dependencies:** raci-management, identity-access (signatory
  grants), audit.
- **Authz boundary:** sign requires explicit designation;
  self-approval prohibited; admin reassign requires independent
  authorizer.
- **Failure handling:** invalid transitions → 409; missing
  required signature → stays pending.
- **Tests:** state-machine transition tests, SIGN-01…08 cases.

### 7. audit

- **Responsibilities:** append-only audit events for every
  mutation; actor, timestamp, before/after refs; retention hooks.
- **Interfaces:** `record(event)`, `query(filters)` — append-only;
  no update/delete API.
- **Dependencies:** none.
- **Authz boundary:** query restricted (U01 full, U02 summary).
- **Failure handling:** audit write failure blocks the mutation
  (fail-closed).
- **Tests:** immutability tests, event completeness checks.

### 8. reporting

- **Responsibilities:** read models and exports for executives
  (U02) and readers; no write path.
- **Interfaces:** `get_summary()`, `get_matrix_report()`.
- **Dependencies:** raci-management, versioning (read-only).
- **Authz boundary:** read-only; scoped to published versions.
- **Tests:** read-model correctness, authorization scoping.

### 9. preferences

- **Responsibilities:** per-user theme, colors, font size,
  accessibility settings (PR-13/PR-23).
- **Interfaces:** `get_prefs()`, `update_prefs()`.
- **Dependencies:** identity-access.
- **Authz boundary:** users edit own prefs only.
- **Tests:** persistence, a11y-safe value validation.

### 10. ai-gateway

- **Responsibilities:** feature-flagged AI recommendations;
  disabled by default; every output requires human authorization;
  cannot approve ownership changes or publish.
- **Interfaces:** `recommend()` → proposal objects only; no
  mutation path to domain state.
- **Dependencies:** feature flags, audit (records AI provenance).
- **Authz boundary:** hard-coded prohibitions enforced
  server-side, not configurable.
- **Tests:** AI-01…07 safety suite (mandatory before enablement).

## Dependency direction

```
identity-access ─┬─> raci-management ─┬─> versioning
                │                   ├─> ownership
                │                   └─> reporting (read)
                ├─> audit (all modules emit events)
                ├─> spreadsheet ──> matching
                ├─> preferences
                └─> ai-gateway (proposals only)
```

Rules: no module bypasses `identity-access` for authn or `audit`
for mutation events; `ai-gateway` has no write path to domain
modules; `reporting` is read-only.

## Architecture diagram specification

A C4-style container diagram is specified for M02 documentation:

- **Level 1 (context):** users (U01–U04) → Open RACI Manager →
  PostgreSQL, object storage (original files).
- **Level 2 (containers):** React SPA (static) → FastAPI modular
  monolith (10 modules above) → PostgreSQL; async workers for
  import/matching jobs.
- **Level 3 (components):** per-module internals deferred to
  implementation PRs.

Rendered diagram to be produced in M02 documentation PR or as
`docs/architecture/diagram.md` (text/Mermaid).
