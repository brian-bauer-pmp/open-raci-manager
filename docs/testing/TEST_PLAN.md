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

## Cycle-4 execution record (DEVIN-015, 2026-12-31 UTC)

Environment: local Docker `raci-db` (postgres:16) + GitHub Actions
`backend-tests.yml` (ubuntu-latest, postgres:16-alpine). Guard:
`RUN_DB_TESTS=1 RACI_DISPOSABLE_TEST_DB=1`. All automated unless
noted; full step detail lives in test docstrings.

| Test ID | Req | CTRL | Objective | Expected | Actual | Result | Auto/Manual | File::test | Date UTC | Evidence |
|---------|-----|------|-----------|----------|--------|--------|-------------|------------|----------|----------|
| GRANT-01 | PR-24 | CTRL-004 | Multi-scope same-role grants | 201×4 distinct scopes; dup scope 409 | as expected | PASS | Auto | test_admin_api.py::test_same_role_multiple_scopes_allowed | 2026-12-31 | TEST_EVIDENCE DEVIN-015; CI run 52908304708 |
| GRANT-02 | PR-24/D3 | CTRL-004 | Duplicate global grant | 409 API + IntegrityError DB | as expected | PASS | Auto | test_admin_api.py::test_duplicate_global_grant_rejected_at_db + API dup case | 2026-12-31 | same |
| GRANT-03 | Q2/A2 | CTRL-004 | Half-scope pair rejected | IntegrityError on ck_user_role_scope_pair | as expected | PASS | Auto | test_admin_api.py::test_user_role_half_scope_rejected_at_db | 2026-12-31 | same |
| DENY-01 | FR-05/06 | CTRL-004 | Denial auditing | `*.denied` events w/ real actor_role | as expected | PASS | Auto | test_admin_api.py::test_denied_privileged_attempts_are_audited | 2026-12-31 | same |
| DRAFT-01 | FR-06 | CTRL-004 | U04 own-draft edit lifecycle | create/row/assign/rename 2xx; publish 403 | as expected | PASS | Auto | test_integration.py::test_u04_draft_edit_lifecycle | 2026-12-31 | same |
| DRAFT-02 | FR-06 | CTRL-004 | U04 denial paths | others' draft 403; out-of-scope 403/404; locked 403 | as expected | PASS | Auto | test_integration.py::test_u04_cannot_edit_others_draft / ::test_u04_out_of_scope_denied / ::test_u04_locked_matrix_not_editable | 2026-12-31 | same |
| DRAFT-03 | AUTH-04 | CTRL-004 | U04 publish denied | 403 | as expected | PASS | Auto | test_integration.py::test_u04_draft_edit_lifecycle (publish step) | 2026-12-31 | same |
| ME-01 | API contract | CTRL-004 | /me principal payload | 200 w/ roles+grants+prefs; 401 unauth | as expected | PASS | Auto | test_me.py::test_me_returns_principal / ::test_me_unauthenticated | 2026-12-31 | same |
| ME-02 | API contract | CTRL-004 | Own-prefs upsert + validation + audit | roundtrip; per-user isolation; font_size 422; audit row | as expected | PASS | Auto | test_me.py::test_preferences_roundtrip_and_scope / ::test_preferences_are_per_user | 2026-12-31 | same |
| D1/D2/D3 + negatives | governance | CTRL-002/003 | Repo/docs/traceability validators | PASS; bad-req/bad-test/bad-persona DETECTED | as expected | PASS | Auto+manual | scripts/validate_*.py; persona-ID/mermaid/link manual checks | 2026-12-31 | TEST_EVIDENCE DEVIN-015(+ADDENDUM) |

Suite totals: **75 passed / 0 failed** local; `pytest` CI job PASS
(34s). Regression: all Cycle-1–3 tests re-run unchanged.
Defects/risks: none opened this cycle; R-18/R-19 recorded.

## DEVIN-016 execution record (documentation/governance)

- **Scope:** docs-only — Governance PRD publication, new
  governance artifacts, agile inventory, PMI/Agile alignment
  matrix, drift fixes, tracking sync. No code/schema/API change.
- **Applicable test categories:** D1 (repo structure/versions/
  links), D2 (accuracy/PMI alignment), D3 (requirements→tests→
  decisions traceability), negative fixtures for validators.
  Unit/integration/security/concurrency/a11y/perf categories:
  **NOT APPLICABLE** — no executable code changed (documented
  per GOV PRD FR-04 N/A rule).
- **Results:** recorded in TEST_EVIDENCE.md DEVIN-016 section —
  D1/D2/D3 PASS, negative fixtures DETECTED.
- **Control IDs:** CTRL-007, CTRL-008, CTRL-009.
- **Test IDs:** no new TEST_CASES IDs (no product behavior
  changed); doc-review verdicts in AGILE_DOCUMENTATION_INVENTORY.

### DEVIN-016 persona-expansion addendum

- **Scope:** documentation-only coverage analysis; no code, no
  activated personas.
- **Categories:** D1 (unique IDs/document consistency), D2
  (persona scope/overlap, acceptance completeness), D3
  (requirements→tests→risk→approval traceability), negative
  fixtures (duplicate persona IDs, missing test mappings).
- **Results:** TEST_EVIDENCE.md DEVIN-016 — validators PASS;
  X-panel simulated reviews recorded as NOT-YET-REVIEWED→
  simulated verdicts, explicitly not UAT.

## DEVIN-017 execution record (post-merge governance/persona)

- **Scope:** docs/governance only — approval recording, X02
  activation, persona coverage matrix + parity test,
  DEVIN_INSTRUCTIONS template, M02 closure-readiness audit.
  No code/schema/API change.
- **Applicable categories:** D1 (unique persona IDs — 22 active,
  21 historical preserved; versions; links; no duplicates),
  D2 (authoritative title parity, Excel/MD parity, privacy
  persona scope, PMI tailoring accuracy), D3
  (approval→control→issue→test→evidence→persona→risk→PR
  traceability), negative fixtures (duplicate persona IDs,
  missing approval reference, missing test mapping,
  Excel/companion drift).
- **New automated check:** `scripts/check_persona_matrix_parity.py`
  — xlsx↔MD cell parity + panel rules (22 active, X02 active,
  X01/X03/X04 not active, unique IDs).
- **X02 acceptance tests:** deferred by design — privacy/
  retention/export test cases activate at M03 (import PII),
  M06 (retention/audit), M07 (release sign-off); recorded as
  NOT YET TESTABLE with triggers, never PASS.
- **Unit/integration/security/concurrency/a11y/perf:** N/A —
  no executable code changed.
- **Results:** TEST_EVIDENCE.md DEVIN-017 section.
- **Control IDs:** CTRL-011, CTRL-012, CTRL-013, CTRL-014,
  CTRL-015.

## DEVIN-018 execution record (M02 governance resolution)

- **Scope:** docs/governance only — CI promotion proposal,
  privacy/retention packet, >90d grant packet, decision ledger,
  retro template, metric candidates, M02 audit v0.2, 22-persona
  governance review. No code/schema/API change.
- **Categories:** D1 (config/IDs/structure), D2 (doc completeness,
  CI-claim accuracy, persona count, versions, links), D3
  (approval→control→issue→test→evidence→persona→risk→PR
  traceability), negatives (disposable-DB guard re-verified via
  suite; missing approval reference convention; broken test
  mapping via D3 fixture).
- **Re-verified:** pytest 75/75 local (11.72s); CI history audit
  12/12 green via `gh run list`; branch protection state via
  `gh api .../protection` (validate only, enforce_admins).
- **N/A:** unit/integration/security/concurrency/a11y/perf —
  no executable change; fail-closed grant path re-proven by
  existing GRANT-01..03 tests within the 75.
- **Control IDs:** CTRL-016..019.

## DEVIN-019 execution record (M02 final governance/docs)

- **Scope:** docs/governance only — WP1 approval recording
  (D-02/D-03/D-04/D-15), WP2 issue-by-issue coverage (30 open
  issues), WP3 audit v0.3 gate detail, WP4 22-persona review.
  No code/schema/API change; no branch-protection change.
- **Categories:** D1 (issue coverage completeness vs `gh issue
  list`, unique IDs, versions, CI protection state), D2 (doc
  accuracy vs verified GitHub/code state, 22-persona
  definitions, honest scope), D3 (approval→control→issue→
  test→evidence→persona→risk→PR traceability), negatives
  (broken test mapping, missing approval reference, persona
  duplicate, grant fail-closed — existing suite).
- **N/A:** unit/integration/security/concurrency/a11y/perf —
  no executable change; grant fail-closed re-proven inside
  75-test suite (not re-run separately this docs-only cycle;
  last full local run 75/75 DEVIN-018).
- **Control IDs:** CTRL-020, CTRL-021, CTRL-022.

## DEVIN-020 execution record (M02 final acceptance + issue review)

- **Scope:** docs/governance only — WP1 closure recommendations
  + all-issue acceptance review (30 issues, per-persona
  applicability/verdicts), WP2 D-04 re-verification, WP3 M02
  acceptance packet, WP4 22-persona review, Project #4 status
  mutations (#35/#43/#45/#22 → Brian Review).
- **Categories:** D1 (issue inventory completeness vs `gh issue
  list` + Project #4 states, branch-protection state, unique
  IDs), D2 (acceptance evidence matches deliverables, persona
  applicability rationale, milestone boundaries), D3
  (acceptance criterion → evidence → test → decision → PR
  traceability), negatives (CONDITIONAL-persona issue, unmet-AC
  issue, deferred milestone, missing approval — all must be
  rejected from Brian Review; positive fixture must pass).
- **N/A:** unit/integration/security/concurrency/a11y/perf — no
  executable change; pytest not re-run locally (docs-only; last
  75/75 DEVIN-018; CI pytest executes on this PR).
- **Control IDs:** CTRL-023, CTRL-024, CTRL-025.

## DEVIN-020 corrections record (issue-inventory fixes)

- **Scope:** docs/governance corrections only — recount open
  issues (33 not 30), add missing #23 row, classify #42,
  re-decide #22 (scope-limited CLOSE) and #47 (SPLIT), reconcile
  disposition totals, sync affected docs.
- **Categories:** D1 (open-issue count = 33, 1:1 ID uniqueness,
  tally sums, Project statuses unchanged), D2 (acceptance
  evidence per corrected dispositions, milestone boundaries),
  D3 (issue→AC→evidence→persona→PR traceability), negatives
  (duplicate ID, omitted #42, mismatched total, missing
  evidence, CONDITIONAL→Brian-Review rejection — all must fail;
  positive fixture passes).
- **N/A:** unit/integration/security/concurrency/a11y/perf —
  docs-only corrections; CI pytest executes on PR.
- **Control ID:** CTRL-026.

## DEVIN-021 execution record (M02 ratification + final acceptance)

- **Scope:** docs/governance only — WP1 ratification packets
  (16 M02 doc issues), #42 retro v0.2 proposal, WP2 #47 split
  (issues #51–#53 created, #47 commented, not closed), WP3
  protection verification, WP4 acceptance packet v0.3, WP5
  22-persona review.
- **Categories:** D1 (merge/close baseline proof, doc paths/
  versions, unique IDs, issue states, CI protection state),
  D2 (architecture/code/doc accuracy, approved-vs-proposed,
  milestone boundaries), D3 (req→control→issue→test→evidence→
  persona→risk→approval→PR), negatives (false-closed baseline,
  unapproved DRAFT marked accepted, missing test evidence,
  duplicate persona ID, missing required CI check — all must
  be detected; positive fixture passes).
- **N/A:** unit/integration/security/concurrency/a11y/perf —
  docs-only; backend suite unchanged (75/75 last verified
  DEVIN-018); CI pytest executes on this PR.
- **Control IDs:** CTRL-027..031.

## DEVIN-022 execution record (ratification implementation)

- **Scope:** docs/governance only — WP1 applied 16 Brian-approved
  dispositions to document headers (5 APPROVED / 6 APPROVED w/
  corrections / 5 DEFERRED), retro template v0.2, per-issue
  closure recommendations; WP2 D-04 re-verification (404);
  WP3 #47 CLOSE recommendation comment; WP4 packet v0.4;
  WP5 22-persona review.
- **Categories:** D1 (merge baseline proof, doc version/header
  integrity, issue states, protection state), D2 (approved/
  proposed/deferred labeling accuracy, code-doc consistency,
  milestone boundaries), D3 (disposition→doc change→issue→
  evidence→persona→PR traceability), negatives (wrong approval
  status, missing supersession annotation, deferred marked
  complete, missing required pytest, missing test mapping,
  duplicate persona ID — all must be detected; positive control).
- **N/A:** unit/integration/security/concurrency/a11y/perf —
  docs-only; CI pytest executes on this PR.
- **Control IDs:** CTRL-032..035.

## DEVIN-023 execution record (M02 closure + M03 planning)

- **Scope:** WP1 13 Brian-authorized issue closures (each with
  evidence comment first), deferred-issue milestone retarget,
  WP2 M02 milestone closure + RETRO-001, WP3 M03 planning
  packet (planning only), WP4 22-persona review, WP5 sync.
- **Categories:** D1 (merge/close baseline proof, issue states,
  milestone state, protection contexts, unique IDs), D2 (doc/
  decision consistency, approval labels, deferred-vs-complete),
  D3 (issue→AC→comment→close→Project→milestone traceability),
  negatives (unmet-AC closure attempt must fail — none
  attempted; deferred-marked-complete scan; missing-evidence
  scan).
- **N/A:** unit/integration/security/concurrency/a11y/perf —
  no code change; CI pytest executes on this PR.
- **Control IDs:** CTRL-038..041.

## DEVIN-024 execution record (M03 planning & review)

- **Scope:** WP1 M03 requirements spec (29 REQs), WP2 architecture
  proposal + Mermaid diagrams, WP3 requirements-to-tests matrix +
  test-data plan, WP4 22-persona planning review, WP5 issue sync +
  governance sync, WP6 acceptance packet + PR.
- **Categories:** D1 (baseline merge/closed-milestone proof,
  unique-ID audit, doc/header integrity, validator runs), D2
  (PROPOSED-vs-APPROVED labeling, deferred-vs-complete scan,
  security/privacy requirement coverage), D3 (REQ→test→fixture→
  persona→decision traceability), negatives (duplicate REQ ID,
  fabricated approval, silent-loss path, auto-accept match —
  all must be absent/detected).
- **N/A:** unit/integration/security-exec/a11y/perf — docs-only
  cycle; ~120 M03 test cases are PLANNED (see M03_TEST_MATRIX),
  none executed; CI pytest still runs on this PR.
- **Control IDs:** CTRL-042..044.

## DEVIN-024 WP0 addendum record (M02 reconciliation)

- **Scope:** full M02-related inventory + dispositions +
  Project #4 hygiene + issue-level persona consensus.
- **Categories:** D1 (API-backed counts, merge/close proofs,
  protection re-verify), D2 (disposition uniqueness, milestone
  parity, approved-vs-proposed labels), D3 (issue→evidence→
  carryforward→register traceability), negatives (orphaned-M02-
  requirement scan, unsupported-closure scan, deferred-as-
  complete scan, erased-approval scan — all clean).
- **N/A:** unit/integration/security-exec/a11y/perf — docs-only.
- **Control IDs:** CTRL-045.

## DEVIN-024 final-corrections record

- **Scope:** license-evidence correction + B-01..B-06 decision
  recording + persona decision-review + WP0 integrity check.
- **Categories:** D1 (decision→ledger→requirements→packet
  traceability, unique IDs), D2 (consistent statuses across docs;
  correct license citations; inventory counts unchanged), D3
  (REQ→test mapping intact; persona history append-only),
  negatives (no GPL-only ezodf claim; no conditional dep marked
  final; no invented retention; no 10MB/50k marked approved; no
  M05 functionality marked M03-complete; no persona overwrite).
- **N/A:** unit/integration/security-exec/a11y/perf — docs-only.
- **Control IDs:** CTRL-046.

## DEVIN-024 persona/roadmap addendum record

- **Scope:** WP1 completion matrix, WP2 22-persona review, WP3
  disposition register, WP4 rebaseline, WP5 test/UAT improvements,
  WP6 sync.
- **Categories:** D1 (baseline counts, traceability, unique IDs),
  D2 (status consistency, decision labels, inventory parity),
  D3 (rec→disposition→file traceability; persona history
  append-only), negatives (no simulated-UAT-as-real, no planned-
  as-executed, no dropped recommendation — register accounts for
  all 15).
- **N/A:** unit/integration/security-exec/a11y/perf — docs-only.
- **Control IDs:** CTRL-047.

## DEVIN-025 execution record (M03a implementation)

- **Scope:** WP1 scope map, WP2 bounded components, WP3 threat
  model, WP4 D1/D2/D3 tests, WP5 persona review, WP6 sync.
- **Categories:** D1 (template/example import clean both formats,
  Unicode preservation, deterministic re-import, cleanup),
  D2 (missing headers, invalid role, duplicates, multi-A,
  corrupt/unsupported/oversized/macro/DTD files, ambiguity
  never-auto-accept, machine-readable payloads), D3 (no
  filesystem writes, state-machine legality, context-manager
  cleanup, provisional-limit labeling, existing suite regression).
- **Executed:** `pytest tests/test_spreadsheet_m03a.py` = 21/21
  PASS local; full suite 38 pass + 58 DB-skipped local (CI runs
  DB tests); validators PASS ×4.
- **N/A:** UAT (no UI), perf thresholds (D-06 open), a11y (M04).
- **Control IDs:** CTRL-048.
