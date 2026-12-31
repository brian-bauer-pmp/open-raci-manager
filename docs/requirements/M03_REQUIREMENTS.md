# M03 REQUIREMENTS SPECIFICATION — Spreadsheet Integration
Version: 0.1 | Status: **PROPOSED — awaiting Brian approval** |
Owner: Brian Bauer | Author: Devin | Date: 2026-12-31
Baseline: `main` @ da48b2b (PR #56 merged; M02 CLOSED)
Scope: DEVIN-024 WP1 — planning/review only. Every requirement
is PROPOSED until Brian approves. Nothing here authorizes
implementation. Milestone: M03 (GitHub milestone #3).

Conventions: ID `M03-REQ-NN` · Decision status: PROPOSED /
APPROVED-BY-BRIAN / DEFERRED · Test IDs reference the M03 test
matrix (`docs/testing/M03_TEST_MATRIX.md`). Deferred scope is
explicit — nothing here claims M04 GUI, M05 reconciliation
workflow, or M06 approval workflow is built.

## Area 1 — Templates & formats

| ID | Requirement (summary) | User story | Acceptance criteria | Failure/negative behavior | Deps | Risk | Tests | Persona owner | Decision |
|---|---|---|---|---|---|---|---|---|---|
| M03-REQ-01 | Standardized XLSX template | As an admin I download a canonical RACI template so imports are consistent | Blank + example XLSX templates downloadable; header row fixed; column spec documented | Missing/renamed headers → row-level error, no partial import | #4 format confirmation | R-M03-01 | TPL-01..03 | P05, P06 | PROPOSED |
| M03-REQ-02 | Standardized ODS template | Same for ODS | Same as REQ-01 for .ods | Same | REQ-01, ODS library decision (WP2) | R-M03-02 | TPL-04..06 | P05 | PROPOSED |
| M03-REQ-03 | Compatibility boundaries documented | As a reviewer I know exactly what is/isn't supported | SPREADSHEET_SPEC.md updated: supported versions, features in/out (merged cells, formulas, multiple sheets), explicit non-goals | Unsupported feature encountered → documented rejection reason, not silent drop | REQ-01/02 | R-M03-03 | DOC-01 | P05, P06 | PROPOSED |
| M03-REQ-04 | Sample/fixture files versioned | As a tester I have canonical good/bad fixtures | Fixture corpus in repo: valid XLSX/ODS, each error class, Unicode edge cases | Fixture drift → CI fails | REQ-01/02 | — | FIX-01 | V02 | PROPOSED |

## Area 2 — Import, mapping & validation

| ID | Requirement | User story | Acceptance criteria | Failure/negative | Deps | Risk | Tests | Persona | Decision |
|---|---|---|---|---|---|---|---|---|---|
| M03-REQ-05 | Column mapping contract | As an admin I map spreadsheet columns to canonical fields | Explicit mapping spec; required vs optional columns; defaults documented | Unmapped required column → import blocked with actionable error | REQ-03 | R-M03-04 | MAP-01..04 | P05, P06 | PROPOSED |
| M03-REQ-06 | Row-level validation | As an admin I get per-row errors | Every row validated: types, enums (R/A/C/I), referential integrity (person/role/activity existence or create-new flag), duplicates | Any error → row rejected with line number + reason; file-level summary | REQ-05 | R-M03-05 | VAL-01..08 | P06, V03 | PROPOSED |
| M03-REQ-07 | Malformed/duplicate/ambiguous handling | As an admin ambiguous data never silently resolves | Duplicates flagged; ambiguous person matches → suggested-match queue, never auto-accept; malformed rows quarantined with report | Ambiguous match auto-accepted = FAIL | REQ-06, #17 design | R-M03-06 | VAL-09..12 | P05, P09 | PROPOSED |
| M03-REQ-08 | Safe rejection/rollback | As an admin a failed import leaves no partial state | Import is atomic at job level: all-or-nothing persistence to staging; on fatal error, zero RACI rows written; ImportJob marked FAILED with report | Partial persistence on failure = FAIL | REQ-06 | R-M03-07 | NEG-01..05 | V02, V03 | PROPOSED |
| M03-REQ-09 | Import job lifecycle | As an admin I track import progress | ImportJob states: UPLOADED→VALIDATING→REVIEW→IMPORTED/FAILED/CANCELLED; progress events; cancel supported | Job stuck/orphaned → timeout + FAILED | REQ-08 | R-M03-08 | JOB-01..05 | P10 | PROPOSED |
| M03-REQ-10 | Uploader identity + timestamp | As an auditor I know who imported what when | Every ImportJob records user_id + created_at (PR-05/06); audit_events entry per transition | Missing attribution = FAIL | auth (M02) | — | AUD-01..03 | V01 | PROPOSED |

## Area 3 — Review & matching (cross-milestone contract)

| ID | Requirement | User story | Acceptance criteria | Failure/negative | Deps | Risk | Tests | Persona | Decision |
|---|---|---|---|---|---|---|---|---|---|
| M03-REQ-11 | Suggested-match interface (contract only) | As a reviewer I confirm suggested row/person matches | MatchSuggestion records created for ambiguous rows; **interface contract defined now**; human-confirmation gate mandatory; auto-accept forbidden | Auto-accept path exists = FAIL | #17 (M05 build), M02 entities | R-M03-09 | MAT-01..03 (contract tests) | P05, P09 | PROPOSED |
| M03-REQ-12 | Review staging surface (API contract) | As a future GUI I have endpoints to list/accept/reject staged rows | API contract for staged-import review defined (PROPOSED); GUI implementation is M04 | Contract missing → M04 blocked | REQ-09, API_CONTRACTS | — | API-01..03 | P03, P06 | PROPOSED |

## Area 4 — Immutability & history

| ID | Requirement | User story | Acceptance criteria | Failure/negative | Deps | Risk | Tests | Persona | Decision |
|---|---|---|---|---|---|---|---|---|---|
| M03-REQ-13 | Imports never mutate published versions | As an owner my published RACI is untouchable | Import writes only to draft/staging entities; published raci_versions immutable (M02 invariant re-verified) | Import altering a published version = FAIL | M02 versioning | R-M03-10 | IMM-01..04 | V02 | PROPOSED |
| M03-REQ-14 | Change tracking always-on | As an auditor every import is traceable | ImportJob + staging rows + audit_events form complete chain: who/what/when/result | Untracked mutation path = FAIL | REQ-10 | — | AUD-04..06 | V01 | PROPOSED |
| M03-REQ-15 | Ownership sign-off boundary | As an owner import never changes ownership silently | Imports create drafts only; ownership transfers remain M06 workflow; no import path writes approval state | Import writing approval/signature = FAIL | M06 boundary | R-M03-11 | BND-01..03 | P04, V03 | PROPOSED |

## Area 5 — Export & round-trip

| ID | Requirement | User story | Acceptance criteria | Failure/negative | Deps | Risk | Tests | Persona | Decision |
|---|---|---|---|---|---|---|---|---|---|
| M03-REQ-16 | XLSX export | As an admin I export a RACI to XLSX | Export produces valid XLSX matching template spec; RACI semantics preserved | Corrupt/invalid output = FAIL | REQ-01 | R-M03-12 | EXP-01..04 | P05 | PROPOSED |
| M03-REQ-17 | ODS export | Same for ODS | Same | Same | REQ-02 | R-M03-13 | EXP-05..08 | P05 | PROPOSED |
| M03-REQ-18 | Round-trip fidelity contract | As a tester export→import is deterministic | Documented preservation/loss rules: formatting, formulas, metadata, Unicode, merged cells, RACI semantics; golden-file diff tests | Undocumented loss = FAIL | REQ-16/17 | R-M03-14 | RT-01..06 | V02, P05 | PROPOSED |
| M03-REQ-19 | Explicit loss rules | As a user I know what export drops | Loss manifest documented: e.g., unsupported formulas → values + warning; macros never preserved | Silent data loss = FAIL | REQ-18 | — | RT-07..09 | P06 | PROPOSED |

## Area 6 — Security & privacy

| ID | Requirement | User story | Acceptance criteria | Failure/negative | Deps | Risk | Tests | Persona | Decision |
|---|---|---|---|---|---|---|---|---|---|
| M03-REQ-20 | Hostile-file defenses | As a security reviewer malicious files can't harm the system | No macro execution, no external-link resolution, no formula injection on export, entity-expansion (zip bomb) limits, strict MIME+content validation | Any bypass = FAIL | parser choice | R-M03-15 | SEC-01..08 | P07, V03, X02 | PROPOSED |
| M03-REQ-21 | Resource limits | As an operator huge files can't DoS | Max file size, max rows, max columns, parse timeout — configurable, documented defaults | Oversized file accepted = FAIL | REQ-20 | R-M03-16 | SEC-09..11 | P07, P10 | PROPOSED |
| M03-REQ-22 | Sensitive metadata handling | As a privacy reviewer personal data in files is governed | Import files may contain personal data; retention follows D-02/#51 (OPEN); metadata (author names in file props) stripped or flagged; access via existing authz | Un governed retention = BLOCKED until #51 | #51 | R-M03-17 | PRIV-01..04 | X02, P07 | PROPOSED — blocked on #51 for production data |
| M03-REQ-23 | Path & upload safety | As a security reviewer uploads can't traverse paths | Files stored outside web root / object storage; sanitized filenames; no path injection | Traversal = FAIL | REQ-20 | R-M03-18 | SEC-12..14 | V03 | PROPOSED |
| M03-REQ-24 | Import permissions | As an admin only authorized roles import | Import endpoints require approved roles per PERMISSIONS.md; denials audited | Unauthorized import succeeds = FAIL | PERMISSIONS.md | — | AUTHZ-01..04 | P07, V03 | PROPOSED |

## Area 7 — Accessibility & usability

| ID | Requirement | User story | Acceptance criteria | Failure/negative | Deps | Risk | Tests | Persona | Decision |
|---|---|---|---|---|---|---|---|---|---|
| M03-REQ-25 | Machine-readable error payloads | As a future GUI I render validation errors accessibly | Error report is structured JSON+downloadable CSV/PDF-ready; every error has code, line, field, message, severity | Unstructured-only errors = FAIL | REQ-06 | — | UX-01..03 | P08, P12 | PROPOSED |
| M03-REQ-26 | Progress/cancel/recovery UX contract | As a user I can cancel and retry safely | Job progress events; cancel → safe terminal state; retry creates new job (no state corruption) | Cancel leaves partial state = FAIL | REQ-09 | R-M03-08 | JOB-06..08 | P08, P10 | PROPOSED |
| M03-REQ-27 | WCAG 2.2 AA goals | As an auditor the import UI meets AA | Applies to M04 GUI; M03 must not preclude AA (semantic error codes, keyboard-operable review contract) | M03 design blocking AA = FAIL | M04 | — | A11Y-01 (design review) | P08, P12, V04 | PROPOSED |

## Area 8 — Scale & performance

| ID | Requirement | User story | Acceptance criteria | Failure/negative | Deps | Risk | Tests | Persona | Decision |
|---|---|---|---|---|---|---|---|---|---|
| M03-REQ-28 | Async import for large files | As an operator large imports don't block | Imports above threshold run async with progress; streaming parse where feasible | Synchronous-only large import = FAIL | REQ-09 | R-M03-16 | PERF-01..03 (planned) | P10, V05 | PROPOSED — thresholds D-06 OPEN |
| M03-REQ-29 | Performance targets | As a stakeholder I know the targets | Uses approved provisional targets (SECURITY_SCALABILITY P1–P7); measurable thresholds remain D-06 OPEN — **no fabricated numbers** | Claiming unmeasured performance = FAIL | D-06 | — | PERF-04 (planned) | P10, V05 | PROPOSED |

## Milestone boundary summary

- **M03 owns:** formats/templates, parsing, validation,
  staging, import job lifecycle, export, round-trip, security
  of file handling, error contracts, match-suggestion records.
- **M04 owns:** GUI for upload/review/error display (REQ-12/25/27 are contracts only).
- **M05 owns:** reconciliation/matching workflow build (REQ-11 is contract only).
- **M06 owns:** approval workflow, audit hash-chain, >90d
  grants (REQ-15 boundary only).
- **M07 owns:** UAT, release, LICENSE (#36), metrics (D-05).

## Open decisions for Brian (discrete)

**Status update (Brian's DEVIN-024 final corrections,
2026-12-31):** directions recorded — details remain open where
marked. Nothing below authorizes implementation or dependency
installation.

| # | Decision | Options | Trade-offs | Status / direction | Deferral consequence |
|---|---|---|---|---|---|
| B-01 | Format scope | XLSX+ODS / +CSV / XLSX only | CSV cheap to add but spec surface grows | **APPROVED DIRECTION — XLSX+ODS** import/export/template compatibility; specific versions + fidelity limits still need acceptance evidence | Blocks REQ-01..04 build |
| B-02 | ODS library | ezodf / odfpy / pandas+odf | license ≠ maintenance; see ADR-006 | **CONDITIONAL DIRECTION — prefer odfpy** pending compatibility/security/license review + round-trip tests; NOT a dependency install approval | Blocks REQ-02/17 final selection |
| B-03 | File storage | local staging / object storage | platform undecided (D-07) | **APPROVED DIRECTION — controlled temporary staging** w/ minimum-necessary access + cleanup; mechanism/policy details remain design/test decisions | Blocks REQ-23 impl details |
| B-04 | Match-suggestion depth in M03 | records-only / auto-suggest | workflow is M05 | **APPROVED DIRECTION — records-only** ingestion/mapping interfaces; interactive reconciliation + user-confirmed match workflow stay M05; never auto-accept ambiguous matches | Keeps M03 lean; addresses P02 scope-split concern partially |
| B-05 | Retention of uploaded source files | per D-02/#51 (OPEN) | legal review pending | **OPEN / BLOCKED FOR PRODUCTION** — fail closed for production imports; synthetic fixture-based design/tests may proceed | REQ-22 production gate |
| B-06 | Max file size/rows defaults | 10MB/50k rows candidate | security vs usability | **PROPOSED ONLY** — candidate defaults NOT approved enforcement limits; feasibility + threat/resource testing required, Brian final approval before implementation | REQ-21/28 limits |

## Requirement counts

29 requirements (REQ-01..29) across 8 areas · 0 approved ·
29 proposed · test mappings to M03_TEST_MATRIX.

**Decision status (2026-12-31, Brian's final corrections):**
B-01 APPROVED DIRECTION · B-02 CONDITIONAL DIRECTION (prefer
odfpy) · B-03 APPROVED DIRECTION · B-04 APPROVED DIRECTION ·
B-05 OPEN/BLOCKED FOR PRODUCTION · B-06 PROPOSED ONLY.
Directions ≠ requirement approval — all 29 REQs remain PROPOSED
pending M03 implementation authorization.

## M03a implementation status (DEVIN-025, 2026-12-31)

Internal split per Brian's R-05 acceptance: **M03a** = parsing,
validation, templates, ephemeral staging (implemented, tests
executed); **M03b** = export, round-trip, production entrypoints,
persistence (NOT authorized). REQ-level mapping:

- REQ-01/02 templates: PARTIAL — generators implemented
  (XLSX+ODS); download endpoint is M03b.
- REQ-03 boundaries: PARTIAL — documented in scope map; full
  SPREADSHEET_SPEC update pending M03b.
- REQ-04 fixtures: PARTIAL — synthetic in-test fixtures; versioned
  corpus pending.
- REQ-05/06/07 mapping/validation/ambiguity: PARTIAL — engine +
  tests done; directory lookup is injectable stub (real matching M05).
- REQ-08 safe rejection: PARTIAL — in-memory staging, no partial
  persistence proven; durable job state is M03b+schema.
- REQ-09 job lifecycle: PARTIAL — ImportSession state machine
  (in-memory); persistence/events M03b.
- REQ-10/14 audit: NOT STARTED — no persistence by design (M03b/M06).
- REQ-11/12 matching/review contracts: NOT STARTED (M05/M04).
- REQ-13/15 immutability/ownership: INHERITED — M03a writes nothing.
- REQ-16..19 export/round-trip: NOT STARTED (M03b).
- REQ-20/21/23 security/limits/path: PARTIAL — guards + tests;
  limits provisional (B-06); production upload path M03b.
- REQ-22 retention: BLOCKED — #51 (unchanged).
- REQ-24 import permissions: NOT STARTED — no endpoint exists.
- REQ-25 error payloads: PARTIAL — machine-readable implemented.
- REQ-26 progress/cancel: PARTIAL — session states only.
- REQ-27/28/29 a11y/perf: NOT STARTED / gated (M04/D-06).
