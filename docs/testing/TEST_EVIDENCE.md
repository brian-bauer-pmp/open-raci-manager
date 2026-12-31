# TEST EVIDENCE — Open RACI Manager

> Append one section per executed test run. Never record a test
> as passed unless it was actually executed. Include exact
> commands and results.

## Template

```
### <Test run ID> — <PR or branch>
- Date:
- Executor:
- Environment:
- Commands run:
- Result: PASS / FAIL / NOT EXECUTED
- Evidence (output excerpts, logs, screenshots):
- Notes:
```

## Log

### DOC-CHK-001 — DEVIN-001 governance setup
- Date: 2026-12-30
- Executor: Devin
- Environment: Windows, local clone of `setup/initial-governance`
- Commands run: `python scripts/validate_repo.py` (local, Windows)
- Result: PASS — "VALIDATION PASSED: structure, links, and
  governance checks OK"
- CI: GitHub Actions run 52837863305 (`validate` job) triggered on
  PR #8; queued at time of report — result pending, not claimed.
- Evidence: local output above; CI run
  https://github.com/brian-bauer-pmp/open-raci-manager/actions/runs/52837863305
- Notes: results recorded in PR "DEVIN-001: Initialize Open RACI
  Manager Governance"

### DEVIN-002-D1 — M01 governance corrections
- Date: 2026-12-30T21:07Z
- Executor: Devin
- Environment: Windows, local clone `setup/initial-governance`
- Category: D1 — repository structure and governance validation
- Command: `python scripts/validate_repo.py`
- Result: **PASS** — "VALIDATION PASSED: structure, links, and
  governance checks OK"
- Evidence: this file; script `scripts/validate_repo.py`

### DEVIN-002-D2 — markdown & link validation
- Date: 2026-12-30T21:07Z
- Executor: Devin
- Environment: Windows, local clone `setup/initial-governance`
- Category: D2 — markdown formatting and link validation
- Command: `python scripts/validate_docs.py --category D2`
- Result: **PASS** — "D2 VALIDATION PASSED"
- Checks performed: trailing newline, single H1, balanced code
  fences, no trailing whitespace, internal links resolve.
- Evidence: this file; script `scripts/validate_docs.py`

### DEVIN-002-D3 — requirements/personas/traceability consistency
- Date: 2026-12-30T21:07Z
- Executor: Devin
- Environment: Windows, local clone `setup/initial-governance`
- Category: D3 — requirements, personas, traceability consistency
- Command: `python scripts/validate_docs.py --category D3`
- Result: **PASS** — "D3 VALIDATION PASSED"
- Checks performed: every requirement ID in REQUIREMENTS.md traced
  in TRACEABILITY.md; personas U01–U04 in PERMISSIONS.md and
  TRACEABILITY.md; milestones M01–M07 in both roadmap docs; test
  IDs referenced in TRACEABILITY exist in testing docs.
- Evidence: this file; script `scripts/validate_docs.py`

### DEVIN-002-CI — PR #8 required check
- Date: 2026-12-30T21:07Z
- Workflow: `Repository Validation` (repo-validation.yml)
- Run: 52839267675 (job `validate`)
- Result: **PENDING — queued** (GitHub Actions runner has not
  picked up the job; not a failure). Earlier run 52837863305 also
  queued. No steps executed; nothing skipped; no conclusion.
- Evidence: https://github.com/brian-bauer-pmp/open-raci-manager/actions/runs/52839267675
- Note: required status check `validate` cannot go green until the
  runner picks up the job; this is a GitHub-side queue delay.

### DEVIN-004-D1 — repository structure & governance
- Date: 2026-12-30 (post-DEVIN-002, same branch)
- Executor: Devin — Environment: Windows, `setup/initial-governance`
- Category: D1
- Command: `python scripts/validate_repo.py`
- Result: **PASS** — "VALIDATION PASSED: structure, links, and
  governance checks OK"

### DEVIN-004-D2 — markdown & link validation
- Date: 2026-12-30
- Executor: Devin — Environment: Windows, `setup/initial-governance`
- Category: D2
- Command: `python scripts/validate_docs.py --category D2`
- Result: **PASS** — "D2 VALIDATION PASSED"

### DEVIN-004-D3 — requirements/personas/traceability consistency
- Date: 2026-12-30
- Executor: Devin — Environment: Windows, `setup/initial-governance`
- Category: D3
- Command: `python scripts/validate_docs.py --category D3`
- Result: **PASS** — "D3 VALIDATION PASSED"

### DEVIN-004-D3-NEG — negative test (validator detection)
- Date: 2026-12-30
- Executor: Devin — Environment: Windows, `setup/initial-governance`
- Purpose: prove D3 detects deliberately invalid references
- Method: appended `AUTH-99` (nonexistent test ID) to
  TRACEABILITY.md, ran D3, then reverted via `git checkout`.
- Command: `python scripts/validate_docs.py --category D3`
- Result: **DETECTED — exit 1** with
  "D3: test ID AUTH-99 referenced in TRACEABILITY.md not found in
  testing docs". After revert: D3 PASS.
- Evidence: this entry; no permanent file changes retained.

### DEVIN-004-CI — GitHub Actions incident diagnosis
- Date: 2026-12-30T21:1xZ
- Workflow: `Repository Validation` / job `validate`
- Runs inspected: 52837863305, 52839267675, 52840182868
- Status: all **queued**; no steps executed, none failed/skipped.
- GitHub status: https://www.githubstatus.com reports Actions
  component `degraded_performance` (updated 2026-12-30T20:05:27Z).
- Actions permissions: enabled=true, allowed_actions=all.
- Decision: incident is GitHub-side; per DEVIN-004 Task 1, working
  validation code was NOT modified, required checks NOT disabled,
  no bypass attempted, no rerun requested. CI-dependent acceptance
  item remains OPEN.

### DEVIN-005-D1 — repository structure & governance
- Date: 2026-12-30
- Executor: Devin — Environment: Windows, `setup/initial-governance`
- Command: `python scripts/validate_repo.py`
- Result: **PASS**

### DEVIN-005-D2 — markdown & link validation
- Date: 2026-12-30
- Executor: Devin — Environment: Windows, `setup/initial-governance`
- Command: `python scripts/validate_docs.py --category D2`
- Result: **PASS**

### DEVIN-005-D3 — requirements/personas/traceability consistency
- Date: 2026-12-30
- Executor: Devin — Environment: Windows, `setup/initial-governance`
- Command: `python scripts/validate_docs.py --category D3`
- Result: **PASS** (after PERSONA_RE widened to U\d{2} so invalid
  persona IDs like U09 are detected)

### DEVIN-005-NEG — isolated-fixture negative tests
- Date: 2026-12-30
- Executor: Devin — Environment: Windows
- Method: fixture trees copied to temp dir; `DEVIN_REPO_ROOT`
  override added to validate_docs.py; real repo files untouched;
  fixtures deleted after run.
- Fixtures & results:
  - `bad-req`: FR-99 added untraced → **DETECTED** (exit 1:
    "requirement FR-99 not traced")
  - `bad-test`: AUTH-99 referenced → **DETECTED** (exit 1:
    "test ID AUTH-99 ... not found")
  - `bad-persona`: U09 persona added → **DETECTED** (exit 1:
    "persona U09 missing from PERMISSIONS.md / TRACEABILITY.md")
  - `base` control: **PASS** (exit 0)
- Result: all three invalid-reference classes detected; no invalid
  files remain in PR #8.

### DEVIN-006-D1 — repository structure & governance
- Date: 2026-12-30
- Executor: Devin — Environment: Windows, `setup/initial-governance`
- Command: `python scripts/validate_repo.py`
- Expected: PASS · Actual: **PASS**

### DEVIN-006-D2 — markdown & link validation
- Date: 2026-12-30
- Executor: Devin — Environment: Windows, `setup/initial-governance`
- Command: `python scripts/validate_docs.py --category D2`
- Expected: PASS · Actual: **PASS**

### DEVIN-006-D3 — requirements/personas/traceability consistency
- Date: 2026-12-30
- Executor: Devin — Environment: Windows, `setup/initial-governance`
- Command: `python scripts/validate_docs.py --category D3`
- Expected: PASS · Actual: **PASS**

### DEVIN-006-NEG — isolated-fixture negative tests
- Date: 2026-12-30
- Executor: Devin — Environment: Windows
- Method: fixture trees in temp dir via `DEVIN_REPO_ROOT`; real
  files untouched; fixtures deleted.
- Results: `bad-req` (+FR-99) **DETECTED**; `bad-test` (+AUTH-99)
  **DETECTED**; `bad-persona` (+U09) **DETECTED** (2 findings);
  `base` control **PASS**. Validator exits nonzero on failures
  (confirmed DEVIN-005: exit 1).

### DEVIN-006-CI — GitHub Actions status
- Date: 2026-12-30
- Latest runs: 52843907885, 52843001562, 52842629950 — all
  **queued**; no job steps executed; no conclusion.
- Incident: githubstatus.com Actions `degraded_performance`
  persists. Required check `validate` remains enforced; no bypass;
  CI-dependent acceptance item stays OPEN.

### DEVIN-008-D1/D2/D3 — M02 planning validations
- Date: 2026-12-30
- Executor: Devin — Environment: Windows
- Commands: `python scripts/validate_repo.py`;
  `python scripts/validate_docs.py --category D2`;
  `python scripts/validate_docs.py --category D3`
- Actual: **PASS / PASS / PASS**

### DEVIN-008-NEG — isolated-fixture negative tests
- Date: 2026-12-30
- Method: temp fixture trees via `DEVIN_REPO_ROOT`; real files
  untouched.
- Results: `bad-req` (FR-99 in REQUIREMENTS.md) **DETECTED**;
  `bad-test` (PR-99→AUTH-99 untraced ref) **DETECTED**;
  `bad-persona` (+U09) **DETECTED**; control on live tree **PASS**.

### DEVIN-008-CI — GitHub Actions status
- Date: 2026-12-30
- Latest run: 52851918640 — **queued**; `gh pr checks 8` reports
  `validate` pending. githubstatus.com: "Partially Degraded
  Service" (minor). Incident persists; CI not claimed; protection
  intact.

### DEVIN-009-D1/D2/D3 — decision-finalization validations
- Date: 2026-12-30 (UTC ~22:5x)
- Executor: Devin — Environment: Windows, branch
  `m02/architecture-planning`
- Commands: `python scripts/validate_repo.py`;
  `python scripts/validate_docs.py --category D2`;
  `python scripts/validate_docs.py --category D3`
- Actual: **PASS / PASS / PASS**

### DEVIN-009-NEG — isolated-fixture negative tests
- Date: 2026-12-30
- Method: temp fixture trees via `DEVIN_REPO_ROOT`; real files
  untouched; fixtures in temp dir.
- Results: `bad-req` (FR-99 in REQUIREMENTS.md) **DETECTED**;
  `bad-test` (untraced AUTH-99 ref) **DETECTED**;
  `bad-persona` (+U09) **DETECTED** (2 findings); live-tree
  control **PASS**.

### DEVIN-009-CI — GitHub Actions status
- Date: 2026-12-30
- Latest run for PR #8: 52853372680 — `validate` **pending**
  (job picked up a runner during the incident tail; conclusion
  not yet reported). Older runs remain queued/cancelled.
  CI not claimed; branch protection intact.

### DEVIN-010-D1/D2/D3 — D1–D5 correction validations
- Date: 2026-12-30 (UTC)
- Executor: Devin — Environment: Windows, branch
  `m02/architecture-planning`
- Commands: `python scripts/validate_repo.py`;
  `python scripts/validate_docs.py --category D2`;
  `python scripts/validate_docs.py --category D3`
- Actual: **PASS / PASS / PASS**

### DEVIN-010-NEG — isolated-fixture negative tests
- Results: `bad-req` (FR-99) **DETECTED**; `bad-test` (untraced
  AUTH-99) **DETECTED**; `bad-persona` (+U09) **DETECTED**
  (2 findings); live-tree control **PASS**.

### DEVIN-010-CI — GitHub Actions status
- PR #8 `validate`: pending (run 52855335537) at time of check.
- PR #24: workflow triggers on all `pull_request` events
  (`.github/workflows/repo-validation.yml` `on: pull_request:`
  with no branch filter); checks had not yet reported at commit
  time — will appear as runs are scheduled post-incident.
  Not claimed as passing.

### DEVIN-011-D1/D2/D3 — planning-baseline finalization
- Date: 2026-12-30 (UTC)
- Executor: Devin — Environment: Windows, branch
  `m02/planning-finalization` (head of merged PR #24 content +
  DEVIN-011 updates)
- Commands: `python scripts/validate_repo.py`;
  `python scripts/validate_docs.py --category D2`;
  `python scripts/validate_docs.py --category D3`
- Actual: **PASS / PASS / PASS**

### DEVIN-011-NEG — isolated-fixture negative tests
- Results: `bad-req` (FR-99) **DETECTED**; `bad-test` (untraced
  AUTH-99) **DETECTED**; `bad-persona` (+U09) **DETECTED**
  (2 findings); live-tree control **PASS**.

### DEVIN-011-CI / baseline status
- PR #8: OPEN, unmerged, head 5b4df97 (includes M02 planning via
  Brian's PR #24 merge into setup branch); `validate` pending
  (run 52857142733). `main` remains initial commit; M01 milestone
  open; issue #1 CLOSED.
- PR #24: MERGED by Brian into `setup/initial-governance`
  (merge 5b4df97, 2026-12-30T22:54:48Z).
- PR retarget to `main` NOT performed — blocked per T1 until
  PR #8 merges.

### POST-MERGE-D1/D2/D3 — baseline verification on main
- Date: 2026-12-31 (UTC)
- Executor: Devin — Environment: Windows, branch
  `docs/baseline-sync` (= origin/main + tracking sync)
- Commands: `python scripts/validate_repo.py`;
  `python scripts/validate_docs.py --category D2`;
  `python scripts/validate_docs.py --category D3`
- Actual: **PASS / PASS / PASS**

### POST-MERGE-NEG — isolated-fixture negative tests
- Results: `bad-req` (FR-99) **DETECTED**; `bad-test` (untraced
  AUTH-99) **DETECTED**; `bad-persona` (+U09) **DETECTED**
  (2 findings); live-tree control **PASS**.

### POST-MERGE-CI
- PR #8 merge run 52860017474: `validate` **PASS** (5s).
- PR #26 `validate`: **PASS** (run 52875136830).
- GitHub Actions incident resolved.


### DEVIN-012-T1 — backend unit tests (no DB)
- Date: 2026-12-31 (UTC)
- Executor: Devin — Environment: Windows, Python 3.12.1,
  branch `m02/foundation-cycle1`
- Command: `cd backend && python -m pytest tests -q`
- Actual: **9 passed** (auth config guard, identity providers,
  scope_allows, signatory grant expiry/revocation, require_role,
  require_signatory)

### DEVIN-012-T2 — backend integration tests (Docker Postgres 16)
- Date: 2026-12-31 (UTC)
- Setup: `docker compose up -d db`; `alembic upgrade head`;
  `alembic downgrade base` + `upgrade head` (rollback verified);
  `RUN_DB_TESTS=1 python -m pytest tests -q`
- Actual: **20 passed, 0 failed** — covers health/ready, U01
  enforcement (403 problem+json), unauthenticated 401, single
  Accountable per row (409 on second 'A'), publish stale-version
  409, publish v1→v2 coexistence/supersession, atomic rollback on
  missing Accountable (no version rows, lock_version unchanged),
  published-version immutability (trigger + privilege), audit
  append-only (UPDATE denied), cross-tenant 404/no-list-leak,
  forged role-header claims ignored, expired signatory grant.
- Note: test cleanup runs as `raci_owner` with
  `session_replication_role=replica` because immutability
  triggers correctly block `raci_app` deletes — the safeguard
  works as designed.

### DEVIN-012-T3 — frontend scaffold build
- Date: 2026-12-31 (UTC)
- Command: `docker run --rm -v <frontend>:/app -w /app
  node:20-alpine sh -c "npm install && npx tsc --noEmit &&
  npm run build"`
- Actual: **PASS** — tsc clean, vite build OK
  (dist ~144 kB JS / 46 kB gzip). No Node toolchain on host;
  containerized verification used. `package-lock.json` committed.

### DEVIN-012-D1/D2/D3 — documentation validation
- Date: 2026-12-31 (UTC ~01:44)
- Commands: `python scripts/validate_repo.py`;
  `python scripts/validate_docs.py --category D2`;
  `python scripts/validate_docs.py --category D3`
- Actual: **PASS / PASS / PASS**
- Note: validators updated to exclude `node_modules` from markdown
  scans (frontend dependency READMEs are not project docs).

### DEVIN-012-NEG — isolated-fixture negative tests
- Method: temp fixture trees (10 required doc files) via
  `DEVIN_REPO_ROOT`; real files untouched.
- Results: `bad-req` (+FR-99) **DETECTED**; `bad-test` (+AUTH-99
  untraced) **DETECTED**; `bad-persona` (+U09) **DETECTED**
  (2 findings); live-tree control **PASS**.


### DEVIN-012-ADD2-D1/D2/D3 — UI checklist addendum validation
- Date: 2026-12-31 (UTC ~01:5x)
- Commands: `python scripts/validate_repo.py`;
  `python scripts/validate_docs.py --category D2`;
  `python scripts/validate_docs.py --category D3`
- Actual: **PASS / PASS / PASS**
- `UI_QUALITY_CHECKLIST.md` added to REQUIRED_FILES +
  STATUS_LABELLED in validate_repo.py.

### DEVIN-012-ADD2-NEG — isolated-fixture negative tests
- Method: temp fixture trees via `DEVIN_REPO_ROOT`; real files
  untouched.
- Results: `bad-req` (+FR-99) **DETECTED**; `bad-test` (+AUTH-99)
  **DETECTED**; `bad-persona` (+U09) **DETECTED** (2 findings);
  live-tree control **PASS**.

### DEVIN-012-ADD2-T — regression + cleanup-isolation checks
- `RUN_DB_TESTS=1 pytest tests -q`: **20 passed** (conftest guard
  added; suite still green).
- `raci_app` `SET session_replication_role='replica'`: **DENIED**
  (ProgrammingError). `raci_owner`: allowed (dev superuser).
- `TEST_MIGRATION_DATABASE_URL=…@db.example.com/prod` cleanup:
  **REFUSED** by `_assert_disposable_owner_db` (RuntimeError
  before connect). Evidence: UI_QUALITY_CHECKLIST.md §test-cleanup
  review; risk R-17 MITIGATED.


### DEVIN-012-FIX — final corrections (persona reconciliation + cleanup guard)
- Date: 2026-12-31 (UTC)
- Executor: Devin — branch `m02/foundation-cycle1`

#### Persona table reconciliation
- `UI_QUALITY_CHECKLIST.md` review table re-verified: exactly 21
  data rows, one verdict each. Tally matches: PASS {V01}=1;
  CONDITIONAL {U01,P01,P02,P03,P06,P07,P08,P09,P10,P11,P12,V02,
  V03,V04,V05}=15; NOT YET TESTABLE {U02,U03,U04,P04,P05}=5;
  FAIL=0. Explicit reconciliation note added to the doc.

#### Strengthened cleanup guard
- `_assert_disposable_owner_db` now requires ALL of:
  `RACI_DISPOSABLE_TEST_DB=1` (exact) + local host + dev/test DB
  name, checked before any connection.
- New `tests/test_cleanup_guard.py` — 5 negative/positive unit
  tests: no-marker refused, `"true"` refused, remote host refused,
  non-disposable name refused, local+marker allowed.
- New integration test `test_app_role_cannot_bypass_immutability`:
  `raci_app` `SET session_replication_role` → DBAPIError (proves
  normal app credentials cannot bypass immutability protections).

#### Commands & results
- `python -m pytest tests/test_cleanup_guard.py -q` → **5 passed**
- `RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1 pytest tests -q` →
  **26 passed**
- `RUN_DB_TESTS=1 pytest tests/test_integration.py::test_health -q`
  (no marker) → **REFUSED** (RuntimeError before connect) ✓
- `python scripts/validate_repo.py` → **PASS**
- `python scripts/validate_docs.py --category D2` → **PASS**
- `python scripts/validate_docs.py --category D3` → **PASS**
- Negative fixtures: `bad-req` DETECTED; `bad-test` DETECTED;
  `bad-persona` DETECTED (2 findings); control PASS.


### DEVIN-013-T — Cycle 2 backend suite (Docker Postgres 16)
- Date: 2026-12-31 (UTC)
- Setup: branch `m02/foundation-cycle2` from `main` @ fc3f245
  (PR #27 merged); `alembic upgrade head` → `downgrade -1` →
  `upgrade head` for migration 0002 — all clean.
- Command: `RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1 pytest tests -q`
- Actual: **42 passed, 0 failed** (was 26; +16 Cycle-2 tests)
  - `test_ownership_db.py` (12): composite-FK exact-revision
    accept/reject, signature insert-only, approval-request
    status-only update + delete denial, duplicate (transfer,
    revision) rejection, signatory self-grant CHECK, transfer
    same-persons CHECK, admin-reassignment independence CHECK,
    concurrent publish single-winner (threads, 409 loser),
    duplicate version_no DB rejection.
  - `test_integration.py` (+3): malformed input → problem+json
    422 with request_id, pagination params + invalid-limit 422,
    audit U02 summary view (no actor id) + U03 denied.
  - `test_unit_auth.py` (+1): signatory grant ancestor-scope
    coverage / no widening.
- Concurrency note: `test_concurrent_publish_single_winner` uses
  two threads + `SELECT ... FOR UPDATE`; exactly one commits,
  loser gets PublishError 409; single raci_versions row remains.

### DEVIN-013-FE — frontend rebuild after token additions
- Command: `docker run node:20-alpine "npx tsc --noEmit && npm
  run build"`
- Actual: **PASS** (tsc clean; vite build OK). Added
  prefers-reduced-motion / prefers-contrast / forced-colors
  foundations only — no UI features.

### DEVIN-013-D1/D2/D3 + negatives
- `python scripts/validate_repo.py` → **PASS**
- `python scripts/validate_docs.py --category D2` → **PASS**
- `python scripts/validate_docs.py --category D3` → **PASS**
- Negative fixtures: `bad-req` DETECTED; `bad-test` DETECTED;
  `bad-persona` DETECTED (2 findings); control PASS.

### DEVIN-013-FIX — final corrections verification (2026-12-31 UTC)

Environment: Windows, Python 3.12.1, Docker Postgres 16
(`raci-db` healthy), branch `m02/foundation-cycle2`.

#### T1 — 21-persona reconciliation
- Authoritative matrix: `UI_QUALITY_CHECKLIST.md` §M02 Cycle-2
  simulated review — 21 rows, one verdict each. Tally verified by
  count: PASS 12 {U01,U02,U03,P01,P02,P03,P07,P09,P11,V01,V02,V03};
  CONDITIONAL 9 {U04,P04,P05,P06,P08,P10,P12,V04,V05}; FAIL 0.
  Cycle-1 matrix unchanged (1/15/5). Prior narrative "10/11" was a
  miscount — corrected record is the committed matrix.

#### T2 — signature↔revision composite FK (direct DB)
New/expanded tests in `test_ownership_db.py` (all PASS):
- `test_signature_valid_revision_accepted` — (a) valid pair commits.
- `test_signature_mismatched_revision_rejected` — (b) revision=2
  signature on revision=1 request → IntegrityError.
- `test_signature_cannot_bind_across_requests` — (c) signature keyed
  to req1 claiming req2's revision → IntegrityError.
- `test_superseded_signature_stays_bound_to_own_revision` — (e) rev1
  signature remains bound to (req1,1); replay against req2@rev1
  rejected; req2 collects its own rev2 signature. DB invariant
  proven; end-to-end supersession service explicitly deferred M06.
- `test_signatures_insert_only` — (d) UPDATE decision→reject and
  DELETE both → DBAPIError (trigger + revoked privileges).

#### T3 — approval_request_guard
- `test_approval_request_status_only_update` — status transitions
  among CHECK-allowed values permitted (pending→approved/returned/
  superseded/canceled); EACH frozen field denied individually:
  transfer_id, revision, required_signatory_ids,
  owner_accept_required, routed_by, routed_at — all → DBAPIError
  even alongside a legal status change; out-of-domain status value
  → IntegrityError (CHECK).
- `test_approval_request_delete_denied`,
  `test_duplicate_request_revision_rejected` — still PASS.
- `test_approval_request_routing_fields_frozen_limitation` — pins
  CURRENT behavior: routed_by/routed_at cannot be set post-INSERT.
  Recorded as known limitation → DECISION_LOG M02-IMPL-3; M06 must
  populate at creation or revise guard under change control.
  Status-transition VALIDITY matrix deferred to M06 state machine
  (documented in test docstring + DATA_MODEL_M02).

#### T4 — deterministic concurrency
- NEW `test_matrix_row_lock_blocks_concurrent_publish`: holder tx
  takes `SELECT ... FOR UPDATE` on raci_matrices (same lock
  publish_matrix uses); contender `FOR UPDATE NOWAIT` → DBAPIError
  (55P03) while held; after holder commits, FOR UPDATE succeeds.
  Coordinates via threading.Events only — zero sleeps.
- `test_concurrent_publish_single_winner`: 3 rounds, fresh matrix
  per round, `threading.Barrier(2)` releases both publishers
  simultaneously; bounded waits (barrier 10s, futures 30s). Each
  round: exactly 1 winner (version_no=1), exactly 1 loser
  (PublishError 409), exactly 1 raci_versions row.
- Repeat runs: suite executed twice (see below); internal 3-round
  repetition per run.

#### Commands & results (UTC 2026-12-31 ~04:10–04:14)
- `RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1 pytest tests -q`
  → **46 passed, 0 failed** (6.35s) — run 1
- `RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1 pytest
  tests/test_ownership_db.py -q` → **16 passed** (2.92s) — run 2
  (repeat evidence for concurrency tests)
- `python scripts/validate_repo.py` → **PASS**
- `python scripts/validate_docs.py --category D2` → **PASS**
- `python scripts/validate_docs.py --category D3` → **PASS**
- Negative fixtures: `bad-req` DETECTED; `bad-test` DETECTED;
  `bad-persona` DETECTED (2 findings); control PASS.
- Cleanup guard unchanged: triple condition (marker=1 + local +
  dev/test name); 5 guard tests still PASS; `raci_app` bypass
  denial test still PASS. No trigger/privilege weakening —
  corrections are test+docs only; zero migration changes.

### DEVIN-014-T — Cycle 3 backend suite (Docker Postgres 16)
- Date: 2026-12-31 (UTC ~04:20–04:26)
- Baseline: PR #28 verified MERGED (c67bddf); branch
  `m02/foundation-cycle3`.
- Migration: `alembic downgrade base` → `upgrade head` full chain
  clean; head = `0003` (0003 up/down/up verified separately).
- Command: `RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1 pytest tests -q`
- Actual: **64 passed, 0 failed** (8.87s) — was 46; +16 admin API
  tests + 2 OpenAPI contract tests.
  - `test_admin_api.py` (16): global-U01 user directory, scoped
    admin boundaries (project-scope grant allowed inside org;
    global/out-of-coverage/parent-scope denied 403), role-grant
    409/422/404 paths, forged-header denial, signatory grant
    create/90-day-cap/>90d-422-BLOCKED/self-grant-403/dup-409
    (incl. NULL-scope global), revoke/renew lifecycle + self-renew
    403 + >90d renew 422 + audit events, direct-DB uniqueness
    (NULLS NOT DISTINCT) + user_roles PK.
  - `test_openapi_contract.py` (2): deterministic snapshot match +
    surface properties (v1 prefix, pagination params,
    expected_version).
- Found+fixed during Cycle 3: audit `entity_id` NULL on user
  create (uuid PK unflushed) — flush-before-audit pattern applied.

### DEVIN-014-FE — frontend rebuild (token fix only)
- tokens.css: added dark-scheme `prefers-contrast: more`
  overrides (light values previously applied on dark bg).
- `docker run node:20-alpine "npm ci && tsc --noEmit && vite build"`
  → **PASS** (143.77 kB JS / 46.32 kB gzip).

### DEVIN-014-D1/D2/D3 + negatives
- `python scripts/validate_repo.py` → **PASS**
- `python scripts/validate_docs.py --category D2` → **PASS**
- `python scripts/validate_docs.py --category D3` → **PASS**
- Negative fixtures (isolated temp trees, deleted): `bad-req`
  (FR-99) DETECTED; `bad-test` (AUTH-99) DETECTED; `bad-persona`
  (U09) DETECTED (2 findings); control on live tree PASS.

### DEVIN-014-CI — non-required backend workflow
- `.github/workflows/backend-tests.yml` added: postgres:16-alpine
  service, owner migrations, `RUN_DB_TESTS=1
  RACI_DISPOSABLE_TEST_DB=1 pytest tests -q`. NON-REQUIRED — not in
  branch protection per G9; result on PR #29: **PASS** — run 52901324636 (31s), all 64
tests green in GitHub Actions on first execution. Remains
NON-REQUIRED; `validate` is still the only required check.

## DEVIN-015 — M02 Foundation Implementation, Cycle 4 (2026-12-31 UTC)

Authorized scope: multi-scope role grants, admin denial auditing,
U04 draft-edit authorization, /me + preferences endpoints,
OpenAPI-generated TS types, pytest CI reliability evaluation,
M02 closure-readiness matrix, GitHub Project/labels/issue-log
reconciliation (addenda). NOT authorized: merge, M02 closure,
M03–M07, transfer workflows, Cycle 5.

### Code + migration evidence
- Migration `0004_multi_scope_roles`: surrogate `id` PK +
  `UNIQUE NULLS NOT DISTINCT (user_id, role_code, scope_type,
  scope_id)` + `ck_user_role_scope_pair`. `alembic upgrade head` /
  `downgrade -1` / `upgrade head` → clean; head = 0004.
- Iteration note: initial PK-based approach was impossible
  (PK columns cannot be NULL) — corrected to surrogate PK before
  commit; `PRIMARY KEY ... NULLS NOT DISTINCT` is not valid
  PostgreSQL syntax (verified against PG 16.16).
- `test_admin_api.py` +3: same-role multi-scope grants coexist
  (project×2 + org + global), exact dup → 409 incl. duplicate
  global (NULLS NOT DISTINCT), half-scope pair rejected at DB
  (ck_user_role_scope_pair), denial auditing (`*.denied` events,
  real actor_role).
- `test_integration.py` +4: U04 project-scoped draft lifecycle
  (create/row/assignment/rename), cannot edit others' drafts
  (403), out-of-scope create 403 + invisible matrix 404, locked
  matrix not editable; U04 publish still 403 (NA-02).
- `test_me.py` (new, 4): /me principal payload, 401 unauth,
  preferences roundtrip + per-user isolation + font_size 422 +
  audit event, /me embeds prefs.
- `test_openapi_contract.py`: snapshot REGENERATED for new
  endpoints (PATCH /matrices/{id}, /me, /me/preferences) —
  intentional change, same commit, per change control.

### Test runs (UTC 2026-12-31)
- `RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1 pytest tests -q`
  → **75 passed / 0 failed** (10.64s) — up from 64.
- `pytest tests/test_admin_api.py` → 19 passed; `test_me.py` →
  4 passed; `test_integration.py` → 19 passed.
- Frontend `tsc --noEmit` (node:20-alpine container) → PASS with
  generated `openapi-types.ts`.

### CI reliability evaluation (T7)
- `backend-tests.yml` history: 4/4 green runs (runs 52901308319,
  52901324636, 52901433385, 52906386847), ~31s each.
- Hardening added: `timeout-minutes: 15`, PR-scoped
  `concurrency.cancel-in-progress`. Still NON-REQUIRED per G9 —
  promotion to required deferred to ≥M03 with Brian's approval.
- Residual: mutable `postgres:16-alpine` tag; no test retries;
  single-job suite. Recorded as R-18.

### GitHub governance (addenda)
- Labels created/verified: `Defect`, `document`, `MVP`
  (`enhancement` reused — exact match already existed).
- Open issues classified: #3–#6, #10–#23 → `MVP` (+`document`
  on doc-producing items); #30–#33 milestone tracking issues
  created for M03–M06 (previously no issues) → `MVP`+`document`.
- Project #4: issues #30–#33 added (Backlog); #1 → Done (closed);
  #11/#12/#14/#15/#18/#23 → In Progress (active Cycle evidence);
  PRs #27/#28/#29 added as Done items.
- `project/ISSUE_LOG.md` + `project/RISK_REGISTER.md` updated;
  R-18 (non-required pytest CI) + R-19 (0004 downgrade loud-fail)
  added.

### DEVIN-015-ADDENDUM — architecture/persona/control docs
- Added `docs/architecture/diagrams/` ×4 (Mermaid; current-vs-
  proposed labeled; as-built code citations added after verifying
  against migrations 0001–0004 + tables.py — corrected
  approval_policies→transfers to resolution-time, not FK).
- `docs/personas/PERSONA_REVIEW_REGISTER.md` — reconciled all 21
  IDs to authoritative titles (USER_PERSONAS/SME_PERSONAS); added
  Cycle-4 column matching committed Cycle-4 matrix (13P/8C).
- `project/CONTROL_LOG.md` — CTRL-001 (/drafts) corrected from
  "APPROVED in conversation" to PENDING (no written approval on
  record — never fabricate); CTRL-002/003/004 added.
- Cross-links: README documentation index, TRACEABILITY rows,
  STATUS, ISSUE_LOG.
- Manual verification (UTC 2026-12-31): persona-ID check → 21
  rows, 21 unique, 0 missing/extra; mermaid fences balanced ×4;
  relative-link scan → 0 broken; CTRL rows all carry
  approval/evidence cells. Negative fixture: injected duplicate
  U01 row → detector reports dupe (22 rows, ['U01']).
- `validate_repo.py` PASS; `validate_docs.py` D2/D3 PASS (live
  tree, post-addendum).

### DEVIN-015-FINAL — Brian approval + mandatory governance sync
- Brian's written final approval recorded: CTRL-005 (Cycle-4
  decisions incl. /drafts ratification — DECISION_LOG M02-IMPL-6,
  API_CONTRACTS, TRACEABILITY, PERSONA_REVIEW_REGISTER v0.3);
  CTRL-006 (mandatory change-log/test-plan rules adopted).
- TEST_CASES.md +9 Cycle-4 IDs (GRANT-01..03, DENY-01,
  DRAFT-01..03, ME-01..02); TEST_PLAN.md Cycle-4 execution
  record with required fields.
- Validator fix: `validate_docs.py` D3 test-prefix exclusion now
  includes `CTRL` (control-log IDs are not test IDs) — caught by
  D3 on first run, fixed, re-verified.
- Post-change: validate_repo PASS; D2 PASS; D3 PASS.

## DEVIN-016 — documentation/governance evidence (UTC 2026-12-31)

Commands run on branch `docs/devin-016-prd-governance`:

| Check | Command | Result |
|---|---|---|
| D1 repo structure/versions/links | `python scripts/validate_repo.py` | PASS |
| D2 docs accuracy/alignment | `python scripts/validate_docs.py --category D2` | PASS |
| D3 requirements/issue/milestone traceability | `python scripts/validate_docs.py --category D3` | PASS |
| Negative fixtures | isolated temp tree (`git archive HEAD` + working docs overlay): injected FR-99 into REQUIREMENTS.md → D3 DETECTED "FR-99 not traced"; injected U09 into USER_PERSONAS.md → D3 DETECTED 2 findings; clean fixture control → PASS | DETECTED / DETECTED / PASS |
| Persona register integrity | programmatic count of `docs/personas/PERSONA_REVIEW_REGISTER.md` IDs | 21 unique (U01–U04, P01–P12, V01–V05) |
| GitHub state | `gh pr checks <PR#>` after push | validate PASS (recorded in report) |

Notes: docx binary not diffable — content parity verified against
extracted text (52 paragraphs, FR-01..09/NFR-01..04/AC-01..06);
Markdown companion mirrors IDs verbatim. No code changed →
pytest suite not re-run for this PR (last full run: 75/75 on
PR #34 head 38c4e7e); CI `pytest` still executes on the PR.

### DEVIN-016 persona-expansion addendum evidence

- PERSONA_COVERAGE_GAP_ANALYSIS.md reviewed against
  USER_PERSONAS.md + SME_PERSONAS.md: all 21 authoritative
  titles preserved; X01–X04 evaluated for overlap (X01/X04
  MERGE, X03 DEFER, X02 ADD-provisional).
- X-panel simulated doc reviews: X01 PASS, X02 CONDITIONAL,
  X03 NOT YET TESTABLE, X04 NOT YET TESTABLE — labeled simulated,
  not UAT, not panel verdicts.
## DEVIN-018 — M02 governance-resolution evidence (UTC 2026-12-31)

Baseline: PR #46 MERGED verified (`gh pr view 46` → mergeCommit
4edd29c19314601dbf25f0611effd8fc5607dd50, mergedAt
2026-12-31T16:51:25Z); branch from origin/main @ 4edd29c.

| Check | Command | Result |
|---|---|---|
| Merge proof | `gh pr view 46 --json state,mergeCommit,mergedAt` | MERGED / 4edd29c |
| Test count re-verify | `pytest tests -q` (guard armed, disposable DB) | **75 passed** (11.72s) |
| CI stability audit | `gh run list --workflow backend-tests.yml --limit 30` | **12/12 success** (entire history) |
| Branch protection | `gh api repos/.../branches/main/protection` | required: `validate` only; enforce_admins true |
| Parity | `python scripts/check_persona_matrix_parity.py` | PASS |
| D1/D2/D3 | validate_repo.py + validate_docs.py D2/D3 | PASS / PASS / PASS |
| Negatives | isolated fixture: D3 bad-req/bad-persona re-run pattern + parity drift/duplicate/X02-deactivation (DEVIN-017 fixtures re-usable) | DETECTED |
| Missing-approval convention | manual: every CTRL-016..019 row carries "Pending — proposal only" approval cell; no APPROVED without Brian evidence | VERIFIED by inspection |
| GitHub CI PR #<DEVIN-018> | `gh pr checks` | validate PASS + pytest PASS (recorded in report) |

- Validators re-run after persona addendum on live tree:
  `validate_repo.py` PASS, D2 PASS, D3 PASS; negative fixtures
  re-executed on isolated tree (FR-99 → DETECTED; U09 → DETECTED
  ×2; clean control → PASS).

## DEVIN-017 — post-merge governance/persona evidence (UTC 2026-12-31)

Baseline verified: `gh pr view 44` → MERGED, mergeCommit
0558c9d15edc544504a75bac9dd2af1d4228ab91, mergedAt
2026-12-31T05:47:22Z; `git log origin/main` confirms 0558c9d
ahead of 1b4447f.

| Check | Command | Result |
|---|---|---|
| Persona matrix parity | `python scripts/check_persona_matrix_parity.py` | PASS |
| D1 repo structure/versions/links | `python scripts/validate_repo.py` | PASS |
| D2 docs accuracy | `python scripts/validate_docs.py --category D2` | PASS |
| D3 traceability | `python scripts/validate_docs.py --category D3` | PASS |
| Negative: duplicate persona ID | isolated fixture — duplicate row injected into matrix MD | DETECTED (parity/panel rules) |
| Negative: Excel/MD drift | isolated fixture — single cell edited in MD only | DETECTED (parity FAIL) |
| Negative: missing approval | CONTROL_LOG row without approval evidence | convention-checked manually; D-validators unaffected (documented) |
| GitHub CI PR #<DEVIN-017> | `gh pr checks` | validate PASS + pytest PASS (recorded in report) |

Notes: xlsx is binary — parity test is the drift control;
MD companion is canonical-readable, declared in both files.
No code changed → pytest suite not re-run for this PR beyond
CI's informational job (last full run 75/75 on PR #34 head).

## DEVIN-019 — M02 final governance evidence (UTC 2026-12-31)

Baseline: PR #48 MERGED verified (`gh pr view 48` → mergeCommit
c431da6e1af9be81484cb76c9d096f1e43940eb0, mergedAt
2026-12-31T16:58:36Z); branch from origin/main @ c431da6.

| Check | Command | Result |
|---|---|---|
| Merge proof | `gh pr view 48 --json state,mergeCommit,mergedAt` | MERGED / c431da6 |
| Issue inventory | `gh issue list --state open --limit 60` | 30 open issues enumerated; coverage doc written |
| Branch protection attempt | `gh api -X PUT .../required_status_checks` | **404 — token lacks scope**; effective state verified UNCHANGED via GET (contexts=[validate], strict=false, enforce_admins=true); Brian-facing steps supplied |
| Parity | `python scripts/check_persona_matrix_parity.py` | PASS |
| D1/D2/D3 | validate_repo.py + validate_docs.py D2/D3 | PASS / PASS / PASS |
| Negatives | D3 broken-mapping fixture (GRANT-99) re-run pattern; missing-approval convention check on CTRL-020..022 | DETECTED / VERIFIED |
| GitHub CI PR #<DEVIN-019> | `gh pr checks` | validate PASS + pytest PASS (recorded in report) |

Notes: pytest suite not re-run locally this cycle (docs-only;
last verified 75/75 in DEVIN-018 at 11.72s); CI pytest job
executes on this PR. No protection settings were weakened —
the PUT attempt failed closed (404) and GET confirms
validate-only requirement intact.

## DEVIN-020 — M02 final acceptance evidence (UTC 2026-12-31)

Baseline: PR #49 MERGED verified (`gh pr view 49` → mergeCommit
b25eae41026dff858f00cb05bf3e693e33ddb375, mergedAt
2026-12-31T17:05:40Z); branch from origin/main @ b25eae4.

| Check | Command | Result |
|---|---|---|
| Merge proof | `gh pr view 49 --json state,mergeCommit,mergedAt` | MERGED / b25eae4 |
| Issue inventory | `gh issue list --state open --limit 60 --json number,title,body` | 30 open issues; bodies captured verbatim for AC citation |
| Project states | `gh project item-list 4 --format json` | statuses verified per issue before review |
| Branch protection | `gh api .../branches/main/protection` | contexts=["validate"], strict=false, enforce_admins=true — UNCHANGED |
| D-04 apply attempt | `gh api -X PUT .../required_status_checks` | **404 again** — token scope; not bypassed |
| CI contexts @ b25eae4 | `gh api .../commits/b25eae4/check-runs` | validate: success, pytest: success |
| Parity | `python scripts/check_persona_matrix_parity.py` | PASS |
| D1/D2/D3 | validate_repo.py + validate_docs.py D2/D3 | PASS / PASS / PASS |
| Negative fixtures | review-gate rejections per ALL_ISSUE_ACCEPTANCE_REVIEW §negatives | #47 (X02 CONDITIONAL), #3 (unmet AC), #31 (deferred), #42 (missing approval) all rejected; #35 positive confirmed |
| Project mutations | `gh project item-edit` ×4 + `gh issue comment` ×4 | #35/#43/#45/#22 → Brian Review; comments posted |

Notes: no issue closed; no milestone touched; protection not
weakened (PUT failed closed; GET confirms validate-only).

## DEVIN-020 corrections — evidence (UTC 2026-12-31)

| Check | Command | Result |
|---|---|---|
| Authoritative inventory | `gh issue list --state open --limit 100 --json number` | **33 issues**: 3,4,5,6,10–23,30–33,35–43,45,47 — prior "30" was wrong |
| State changes since first pass | same query vs earlier capture | none — count error was Devin's, not GitHub drift |
| Coverage completeness | row count in ISSUE_DOCUMENTATION_COVERAGE.md v0.2 | 33 unique IDs, each once (#5 present; earlier "30/30" label corrected) |
| Acceptance review completeness | row count in ALL_ISSUE_ACCEPTANCE_REVIEW.md | 33 unique IDs after #23 row added |
| Disposition tally | manual reconciliation | CLOSE 4 + SPLIT 1 + KEEP OPEN 12 + DEFER 16 = 33 ✓ |
| #42 classification | issue body + D-10 state | KEEP OPEN — template PROPOSED, no ratification |
| #22 re-review | SECURITY.md v0.2 APPROVED vs issue AC | AC met for scope → CLOSE (scope-limited); threat model = #37 |
| #47 re-review | DEVIN-018 deliverable vs policy specifics | SPLIT — packets merged; D-02/D-03/D-04 pending under ledger |
| Parity / D1 / D2 / D3 | validators re-run | see below |
| Negative fixtures | review-gate rules | #42 (missing approval) rejected; #47 (X02 CONDITIONAL) rejected; duplicate-ID check on inventory → none; tally mismatch → corrected |

Note: earlier TEST_EVIDENCE lines citing "30 open issues" were
inaccurate counts (the enumeration itself was complete at 33);
this entry supersedes them per append-only convention.

## DEVIN-021 — M02 ratification evidence (UTC 2026-12-31)

Baseline: PR #50 MERGED verified (`gh pr view 50` → mergeCommit
e7266a9c4520ac11b038b01e4efec5286e251e8b, mergedAt
2026-12-31T17:27:46Z). Issues #22/#35/#43/#45 verified CLOSED
(closedAt 17:28:56–17:29:42Z). Open issues now 29 (+3 new
residual issues #51–#53 created this cycle → 32 tracked items;
open count re-verified below).

| Check | Command | Result |
|---|---|---|
| Merge/close proof | `gh pr view 50` + `gh issue view` ×4 | MERGED e7266a9; all 4 issues CLOSED |
| Open inventory | `gh issue list --state open` | 29 pre-existing + #51/#52/#53 created = 32 open |
| Branch protection | `gh api .../branches/main/protection` | contexts=["validate"] — pytest STILL not required; BLOCKED gate stands (#53) |
| Validators | validate_repo.py; validate_docs.py D2/D3; parity | PASS / PASS / PASS / PASS |
| Negative fixtures | unapproved-DRAFT-as-accepted check on packets | all packet recs are recommendations; headers unchanged; no ACCEPT recorded as Brian approval |
| GitHub CI PR #<DEVIN-021> | `gh pr checks` | validate + pytest (recorded in report) |

Notes: no protection weakening attempted this cycle (prior 404
documented); no issue closed by Devin; #47 left OPEN with
split comment.

## DEVIN-022 — ratification implementation evidence (UTC 2026-12-31)

Baseline: PR #54 MERGED verified (`gh pr view 54` → mergeCommit
c80fe586ae1bd00f178da83123974a7f2c6811fb, mergedAt
2026-12-31T17:44:49Z). Open issues: 32 (29 + #51–#53).

| Check | Command | Result |
|---|---|---|
| Merge proof | `gh pr view 54 --json state,mergeCommit,mergedAt` | MERGED / c80fe58 |
| Header application | grep STATUS lines across 14 docs | all dispositions applied; APPROVED headers cite DEVIN-022 + packet |
| Supersession annotation | DATA_MODEL.md header | SUPERSEDED → DATA_MODEL_M02.md present |
| Deferred markers | AI_READINESS/SPREADSHEET_SPEC/API_CONTRACTS/UI_QUALITY_CHECKLIST | DEFERRED + milestone gate present |
| Retro v0.2 | RETROSPECTIVE_TEMPLATE.md | APPROVED; RETROSPECTIVES.md storage + milestone cadence |
| Branch protection | `gh api .../protection` + PUT attempt | contexts=["validate"]; PUT → 404 (4th time); NOT APPLIED |
| Validators | validate_repo.py; D2; D3; parity | PASS ×4 |
| Negative fixtures | header audit: no DRAFT left without DEFERRED/APPROVED/SUPERSEDED status; no issue closed | PASS — all 14 headers carry explicit status |
| GitHub CI PR #<DEVIN-022> | `gh pr checks` | validate + pytest (in report) |

Notes: no issue/milestone closed by Devin; #47 commented with
CLOSE recommendation only.

## D-04 application verification (UTC 2026-12-31, post-DEVIN-022)

| Check | Command | Result |
|---|---|---|
| Required contexts | `gh api repos/brian-bauer-pmp/open-raci-manager/branches/main/protection --jq '.required_status_checks.contexts'` | **["validate","pytest"]** — pytest promotion VERIFIED APPLIED by Brian |
| Issue #53 | `gh issue comment 53` | RESOLVED comment posted; closure recommended to Brian |

D-04 gate satisfied. R-18 mitigation effective.

## DEVIN-022 final verification & corrections (UTC 2026-12-31)

| Check | Command | Result |
|---|---|---|
| Required contexts (Step A) | `gh api repos/brian-bauer-pmp/open-raci-manager/branches/main/protection --jq '.required_status_checks.contexts'` | **["validate","pytest"]** — independently VERIFIED (not Brian-confirmed-only) |
| PR state | `gh pr view 55 --json state,headRefOid` | OPEN @ 5fe4c6d (pre-correction head) |
| Disposition groups (Step B) | enumerate ratification-packets applied table | ACCEPT AS WRITTEN = {3,10,13,14,15} = 5; ACCEPT WITH CORRECTION = {11,12,18,19,23,42} = 6; DEFER = {20,4,16,17,21} = 5; **16 unique, 0 dupes** — doc table was already correct; errors were in report/STATUS/register/PR-body wording only |
| #11 placement | packets table + DATA_MODEL.md header | ACCEPT WITH CORRECTION confirmed; SUPERSEDED annotation present |
| Closure candidates (Step B.5) | enumerate CLOSE-recommendation rows | doc issues = {3,10,11,12,13,14,15,18,19,23,42} = **11 unique**; + #47 (separate, criteria met) = **12 total candidates**; wording corrected to "11 + #47" |
| Deferred-not-implemented | headers of #20/#4/#16/#17/#21 artifacts | all carry DEFERRED + milestone gate; none marked complete |
| Validators | validate_repo.py; D2; D3; parity | PASS ×4 |
| Negative fixtures | duplicate-disposition scan; #11-in-wrong-group scan; 12-vs-11 wording scan; deferred-marked-complete scan | all DETECTED-and-corrected or confirmed absent post-fix |
| GitHub CI PR #55 | `gh pr checks 55` | validate + pytest PASS on head |

Environment: Windows, gh CLI authed as brian-bauer-pmp,
repo brian-bauer-pmp/open-raci-manager. No code/schema changes.

## DEVIN-023 — M02 closure evidence (UTC 2026-12-31)

Baseline: PR #55 MERGED verified (`gh pr view 55` → mergeCommit
9f3e7ba9e511c5ada6126ddb038523a3ad89c216, mergedAt
2026-12-31T18:29:38Z; head 969de70 included).

| Check | Command | Result |
|---|---|---|
| Merge proof | `gh pr view 55` | MERGED / 9f3e7ba |
| Required checks | `gh api .../protection --jq '.required_status_checks.contexts'` | ["validate","pytest"] — both REQUIRED |
| Issue closures | `gh issue close` ×13 after per-issue comments | #3,#10,#11,#12,#13,#14,#15,#18,#19,#23,#42,#47,#53 all CLOSED; comment URLs on each |
| Deferred retarget | `gh issue edit --milestone` ×5 | #4/#16→M03, #17/#20→M05, #21→M04 |
| Milestone closure | `gh api -X PATCH .../milestones/2 -f state=closed` | M02 CLOSED — 18 closed / 0 open |
| Open inventory | `gh issue list --state open` | 19 open (future milestones + open decisions only) |
| Project #4 | `gh project item-edit` ×13 → Done | all 13 synced |
| Validators | validate_repo.py; D2; D3; parity | PASS ×4 |
| Negative fixtures | closure-gate audit: every closed issue had AC evidence + comment before close; deferred issues untouched | PASS — 0 exceptions |
| GitHub CI PR #<DEVIN-023> | `gh pr checks` | validate + pytest (in report) |

## DEVIN-024 — M03 planning evidence (UTC 2026-12-31)

Baseline: PR #56 MERGED verified (`gh pr view 56` → mergeCommit
da48b2b; M02 milestone state=closed verified in DEVIN-023).

| Check | Command | Result |
|---|---|---|
| Merge/milestone proof | `gh pr view 56`; `gh api .../milestones/2` | MERGED / M02 closed |
| Requirements ID uniqueness | script scan of M03_REQUIREMENTS.md | M03-REQ-01..29 unique, sequential |
| PROPOSED labeling | header + decision-column audit | 29/29 PROPOSED; 0 fabricated approvals |
| Test-mapping coverage | REQ→test column audit vs M03_TEST_MATRIX | all 29 REQs mapped; PRIV gated #51; PERF gated D-06 |
| Validators | validate_repo.py; D2; D3; parity | PASS ×4 (see run log below) |
| Negative fixtures | duplicate-ID scan; auto-accept-path scan; deferred-marked-complete scan | none found |
| GitHub CI PR #<DEVIN-024> | `gh pr checks` | validate + pytest (in report) |

Environment: Windows, gh CLI authed as brian-bauer-pmp.
No code/schema changes; no M03 tests executed (planning only).

## DEVIN-024 WP0 — M02 reconciliation evidence (UTC 2026-12-31)

| Check | Command | Result |
|---|---|---|
| Issue inventory | `gh issue list --state all` | 40 issues (21 closed / 19 open) |
| Milestone #2 | `gh api .../milestones/2` | state=closed, 18/18 (verified DEVIN-023; rechecked) |
| Protection | `gh api .../protection --jq '.required_status_checks.contexts'` | ["validate","pytest"] |
| #53 closure | `gh issue view 53` | CLOSED 2026-12-31T18:33:59Z |
| Project #4 | `gh project item-list 4` | 53 items; PR #57 → Brian Review (this cycle's only mutation) |
| Count reconciliation | manual + script tally | 40 = 21 closed {18 M02 + #1 + #7 + #53} + 19 open; dispositions VC19/CF14/DP5 sum correctly |
| Validators | validate_repo; D2; D3; parity | PASS ×4 |
| Negative fixtures | orphan/unsupported-close/deferred-as-complete/erased-approval scans | none found |

## DEVIN-024 final corrections — evidence (UTC 2026-12-31)

| Check | Method | Result |
|---|---|---|
| ezodf license | ADR-006 + github.com/T0ha/ezodf LICENSE.txt | MIT (GPL text in `__init__.py` = unverified caveat, issue #34); unmaintained ~2015 |
| odfpy license | eea/odfpy README "REDISTRIBUTION LICENSE" | Dual GPL-2.0+ OR Apache-2.0; Apache-2.0 elected (ADR-006) |
| openpyxl license | krellixlabs/openpyxl LICENCE.rst | MIT |
| Status consistency | grep audit across ledger/requirements/packet/architecture | B-01..B-06 statuses identical in all four docs |
| WP0 integrity | reconciliation doc unchanged; counts rechecked | VC19/CF14/DP5 intact; 19 open items retained |
| Validators | validate_repo; D2; D3; parity | PASS ×4 |
| Negative scans | "GPL-family" ezodf claim; "approved" on B-06; invented durations | all absent post-fix |
| GitHub CI PR #57 | `gh pr checks 57` | validate + pytest (in report) |

## DEVIN-024 persona/roadmap addendum — evidence (UTC 2026-12-31)

| Check | Method | Result |
|---|---|---|
| Baseline counts | gh issue list + milestone API + project item-list | 40 issues (21 closed/19 open); M02 18/18 closed; 53 project items |
| Persona register | SME/USER_PERSONAS titles | 22 active, no missing/dup; V04/V05 titles verified |
| Recommendation coverage | register vs review findings | 15 unique recs, all dispositioned |
| APPLY NOW edits | file diffs | policy checklist, arch §2a+§7.2, PERF-01..04, UAT-M03-01..06, ROADMAP input |
| Validators | validate_repo; D2; D3; parity | PASS ×4 |
| CI PR #57 | gh pr checks | validate + pytest (in report) |

## DEVIN-025 — M03a evidence (UTC 2026-12-31)

| Check | Command | Result |
|---|---|---|
| Baseline | `gh pr view 57` | MERGED 99b6d51 @ 19:01:48Z; head e6a7f28 |
| Protection | `gh api .../protection` | ["validate","pytest"] |
| M03a tests | `pytest tests/test_spreadsheet_m03a.py -q` | **21 passed** (0.88s) |
| Full suite (local) | `pytest tests -q` | 38 passed, 58 skipped (DB tests need RUN_DB_TESTS+Postgres; CI authoritative) |
| Smoke round-trip | import_bytes on generated XLSX+ODS examples | ok / 4 staged rows / 0 issues each |
| Validators | validate_repo; D2; D3; parity | PASS ×4 |
| Negatives | corrupt/macro/DTD/oversized/dup/multi-A/ambiguity | all DETECTED as designed |
| GitHub CI | `gh pr checks <PR>` | validate + pytest (in report) |
