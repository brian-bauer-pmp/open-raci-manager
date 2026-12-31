# M03 PLANNING PACKET — Spreadsheet Integration
Version: 0.2 | Status: PLANNING ONLY — nothing implemented |
Owner: Brian Bauer | Prepared by: Devin | Date: 2026-12-31
**Update (DEVIN-024):** elaborated into M03_REQUIREMENTS.md
(29 REQs), M03_ARCHITECTURE.md, M03_TEST_MATRIX.md,
M03_ACCEPTANCE_PACKET.md, and M02_POST_CLOSURE_RECONCILIATION.md
(WP0 addendum — full M02 carryforward audit; M02 stays CLOSED,
all residuals documented). This packet remains the milestone-
level summary.
Baseline: `main` @ 9f3e7ba (M02 CLOSED — milestone #2, 18/18
issues closed). Scope: DEVIN-023 WP3 — **planning handoff
only**. Every requirement/decision below is **PROPOSED** until
Brian approves. No application features, migrations, or schema
changes are included or authorized by this packet.

## 1. Objective (from milestone #3)

Import RACI data from agreed spreadsheet formats; deliverables:
import module, format specs, ingestion tests, error reporting.

## 2. In-scope proposal (all PROPOSED)

| # | Item | Proposal | Depends on |
|---|---|---|---|
| M03-01 | Format support | XLSX + ODS per SPREADSHEET_SPEC.md (DEFERRED→now active); CSV evaluation deferred to Brian decision | Brian format confirmation (#4) |
| M03-02 | Template contract | Downloadable blank/standard RACI templates (PR-18); round-trip: export → edit → re-import fidelity | API_CONTRACTS (DEFERRED→M03) |
| M03-03 | Validation & error reporting | Row-level validation errors with line numbers, severity (error/warning), and downloadable error report; no partial silent imports | ImportJob entity (exists, 0001) |
| M03-04 | Identity & timestamping | Every import records uploader identity + timestamp (PR-05/06) — already modeled | users, import_jobs |
| M03-05 | Immutable history | Imports never mutate published RACI versions; imports land as drafts pending human review | versioning (M02, closed) |
| M03-06 | Suggested matches | MatchSuggestion entities exist (0002); human-confirmation gate design per reconciliation interfaces (#17) | #17 design → M05 build |
| M03-07 | Scale | Async import job strategy per approved provisional targets (SECURITY_SCALABILITY P1–P7) | D-06 thresholds later |

## 3. Explicitly out of scope for M03

- Reconciliation/matching *workflow* build → M05 (#17, #32)
- GUI → M04 (#31)
- Ownership-transfer workflow → M06 (#33)
- AI-assisted import → M05/M07 (#20 deferred)

## 4. Architecture dependencies (as-built, verified)

- `import_jobs` table exists (migration 0001) — ingestion state
  machine needs design only.
- `match_suggestions` table exists (0002) — M03 creates
  suggestions optionally; confirmation UI is M04/M05.
- API contracts doc exists (PROPOSED→needs M03 ratification).
- Authz: importer role permissions per APPROVED PERMISSIONS.md.
- Audit: every import event → audit_events (approved design).

## 5. Security / privacy / accessibility considerations

- **Security:** file-upload validation (type/size/malware
  scanning decision needed); formula-injection guard for XLSX
  exports; no macro execution; server-side parsing only.
- **Privacy (X02):** imported files may contain personal data —
  retention inherits D-02/#51 OPEN decision; source files should
  be treated per privacy packet data classes.
- **Accessibility:** error-report UX is M04 scope; M03 must
  emit machine-readable error payloads usable by any UI.

## 6. Risks (proposed register entries)

| Risk | Level | Mitigation |
|---|---|---|
| Malformed/hostile spreadsheet files | Medium | strict parser limits, size caps, sandboxed parsing, fuzz tests |
| Round-trip fidelity loss (format quirks) | Medium | golden-file fixtures per format; export→import diff tests |
| Large-file memory exhaustion | Medium | streaming parser; async job + progress events |
| Personal data in imports | Medium | D-02 retention decision before production imports |

## 7. Proposed issues (for Brian approval — not yet created)

- M03-01 format spec finalization + Brian format confirmation
- M03-02 import pipeline implementation (parser, validation,
  error report)
- M03-03 template download/export endpoints
- M03-04 ingestion + round-trip test suite (golden files)
- M03-05 import audit-event integration

## 8. Test strategy (proposed)

- **Automated:** parser unit tests per format; validation
  negative fixtures (bad types, duplicates, missing Accountable);
  golden-file round-trip; API contract snapshot update; authz
  negatives (unauthorized import attempt).
- **Manual (documented steps):** Brian imports a real sanitized
  XLSX/ODS sample; verifies error report readability.
- **D1/D2/D3:** repo validators, doc consistency, traceability —
  same gates as M02.

## 9. Sequencing proposal

M03-01 (spec) → M03-02/03 (pipeline+templates parallel) →
M03-04 (tests) → M03-05 (audit) → milestone review. Estimated
dependency: none blocking except Brian's format confirmation
and any D-02 timing for production data.

## 10. Brian decisions needed before M03 authorization

1. Confirm XLSX+ODS scope (and whether CSV is in/out).
2. Approve/reject this planning packet.
3. D-02 retention timing for import source files (#51).
4. Any format-specific constraints (templates, column order).
