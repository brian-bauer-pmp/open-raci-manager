# ISSUE LOG — Open RACI Manager

Tracks repository issues and their status. Keep synchronized with
GitHub Issues.

| Issue | Title | Milestone | Status | GitHub # |
|-------|-------|-----------|--------|----------|
| DEVIN-001 | Initialize Open RACI Manager Governance | M01 | In Review | PR pending |

## Initial development backlog

| ID | Item | Milestone | Priority | GitHub Issue |
|----|------|-----------|----------|--------------|
| BL-01 | Approve draft requirements (REQUIREMENTS.md) | M01/M02 | High | #1 |
| BL-02 | Select technology stack | M02 | High | #2 |
| BL-03 | Define supported spreadsheet formats | M03 | High | #4 |
| BL-04 | Finalize permission matrix | M02 | High | #3 |
| BL-05 | Define performance targets | M07 | Medium | #5 |
| BL-06 | Assign SME participants for UAT | M07 | Medium | #6 |
| BL-07 | Configure/enforce branch protection | M01 | High | #7 — CLOSED 2026-12-30 (API-verified) |
| BL-08 | GitHub Project board | M01 | High | Done — Project #4 created, issues #1–#7 added with workflow statuses |

## M02 backlog (prepared DEVIN-004, issues #9–#23)

**DEVIN-008 planning update:** M02 planning docs complete (PROPOSED);
issue #4 reassigned M03→M02 with spec comment; #16 linked; #2/#9
closed (ADR-005 approved). Open decisions Q1–Q10 in
`docs/architecture/M02_DECISION_PACKAGE.md`.

**DEVIN-009 update:** Q1–Q10 directionally approved by Brian —
crosswalk at `docs/architecture/M02_DECISION_CROSSWALK.md`;
planning docs revised accordingly on branch
`m02/architecture-planning`. Remaining sub-decisions (retention
durations, perf numbers, quorum default, platform, IdP/KMS) still
open. Implementation issues #10–#23 stay open/Backlog.

| Issue | Item | Dependencies | Acceptance |
|-------|------|--------------|------------|
| #9 M02-01 | Technology stack selection | none | Brian approves ADR-005 |
| #10 M02-02 | Modular monolith finalization | #9 | Approved ARCHITECTURE.md |
| #11 M02-03 | Database schema design | #9, #10 | Approved DATA_MODEL.md + migrations plan |
| #12 M02-04 | AuthN/AuthZ model | #9, #11 | Approved permission model |
| #13 M02-05 | RACI entity relationships | #11 | Approved ER model |
| #14 M02-06 | Immutable versioning design | #11, #13 | Approved versioning design |
| #15 M02-07 | Audit-event architecture | #11 | Approved audit design |
| #16 M02-08 | Spreadsheet integration contracts | #9, #11 | Approved format spec + API contract |
| #17 M02-09 | Reconciliation interfaces | #16 | Approved interface contracts |
| #18 M02-10 | Ownership approval state machine | #13, #15 | Approved state machine |
| #19 M02-11 | Scalability/performance targets | #9 | Approved targets |
| #20 M02-12 | AI-ready extension interfaces | #10, #18 | Approved ai-gateway spec |
| #21 M02-13 | Accessibility design architecture | #9 | Approved a11y design + test mapping |
| #22 M02-14 | Security requirements | #12 | Approved security requirements |
| #23 M02-15 | Automated architecture testing | #10, #12 | Approved test-architecture approach |


**DEVIN-011 update:** Brian merged PR #24 into
`setup/initial-governance` (5b4df97) — M02 planning docs now on
the baseline branch. PR #8 still open → `main`. P1–P7/RPO/RTO +
G1–G9 recorded on `m02/planning-finalization`. Retention
durations, vendors (IdP/KMS), platform, approver rosters remain
open. Implementation issues stay open.


**Baseline sync (2026-12-31):** PR #8 merged to `main`
(9c355b5) with `validate` PASS — M01 governance + full M02
planning package now on `main`. M01 milestone closed. PRs #24/#25
merged into the baseline branch beforehand. R-14 resolved.
Awaiting Brian's M02 planning acceptance.


**DEVIN-012 update (2026-12-31):** Brian authorized M02
implementation Cycle 1 — foundation skeleton delivered on
`m02/foundation-cycle1` (backend + migrations + publish service +
foundation APIs + 20 passing tests + frontend scaffold). P12
persona addendum applied (roster now 21). PR pending; not merged.
M02 issues #3–#6, #10–#23 remain open; later cycles require
separate authorization.


**DEVIN-013 update (2026-12-31):** Cycle 2 in progress on
`m02/foundation-cycle2` — ownership-transfer schema foundations,
DB-enforced signature↔revision binding, hardened authz scope,
API error/pagination alignment, 42 tests passing. PR pending
Brian review; issues #3–#6, #10–#23 remain open.


**DEVIN-013 corrections update (2026-12-31):** Brian authorized
targeted corrections on PR #28. Added: explicit cross-request
signature-revision rejection + superseded-signature binding tests,
per-field approval_request_guard freeze tests, routing-field freeze
limitation pinned as known M06 item, deterministic lock-contention
test + 3-round barrier race (46/46 tests pass), authoritative
Cycle-2 21-persona matrix (12 PASS / 9 CONDITIONAL). No scope
expansion; no merge.


**DEVIN-014 update (2026-12-31):** Cycle 3 authorized and in
progress on `m02/foundation-cycle3` (baseline PR #28 merged,
c67bddf). Delivered: user/role admin APIs + signatory-grant
admin APIs under scoped-U01 coverage, migration 0003 grant
uniqueness fix, OpenAPI snapshot contract test, non-required
backend pytest CI workflow, /drafts decision recommendation.
62/62 tests pass. PR pending Brian review; issues remain open.

**DEVIN-014 CI update:** PR #29 opened (head 948f383+). `validate`
PASS; non-required `backend-tests` pytest job PASS on first run
(31s, run 52901324636) — G9 evidence accumulating, still not
required.

## DEVIN-015 update (2026-12-31) — Cycle 4 + governance addenda

- Cycle 4 in progress on `m02/foundation-cycle4` (baseline PR #29
  merged, 98866b4): multi-scope role grants (migration 0004),
  admin denial auditing, U04 draft-edit authorization,
  /me + /me/preferences, OpenAPI→TS types, pytest CI reliability
  eval, closure-readiness matrix. 75/75 tests. PR pending.
- **New issues:** #30 M03 tracking, #31 M04 tracking,
  #32 M05 tracking, #33 M06 tracking — first issues filed for
  milestones M03–M06 (previously none). All `MVP`+`document`,
  Backlog on Project #4.
- **Labels (canonical, per addendum):** created `Defect`,
  `document`, `MVP`; reused existing `enhancement`. All open
  issues classified (see change ledger in PR/report).
- **Project #4 sync:** #1 → Done (was stale Brian Review);
  #11/#12/#14/#15/#18/#23 → In Progress (active Cycle evidence);
  #30–#33 added Backlog; PRs #27/#28/#29 added as Done items.
- No issues closed; no milestones closed; M02 remains open.

- **Control-log addendum (same cycle):** versioned architecture
  diagrams (`docs/architecture/diagrams/` ×4), persona review
  register (`docs/personas/PERSONA_REVIEW_REGISTER.md`,
  reconciled 21 IDs + Cycle-4 column), and `project/CONTROL_LOG.md`
  added per Brian's DEVIN-015 addendum. CTRL-001 (/drafts)
  corrected to PENDING — no written approval on record.

- **Final approval (2026-12-31):** Brian approved all DEVIN-015
  Cycle-4 decisions incl. /drafts ratification (CTRL-005,
  DECISION_LOG M02-IMPL-6). Mandatory change-log/test-plan rules
  adopted (CTRL-006). No issues closed; M02 remains open.

- **DEVIN-016 (2026-12-31):** documentation/governance cycle on
  `docs/devin-016-prd-governance`. Governance PRD v1.0 published;
  PRODUCT_GOAL, DEFINITION_OF_DONE, SECURITY.md, CODEOWNERS
  created (PROPOSED); agile documentation inventory + PMI/Agile
  alignment matrix authored; ROADMAP drift corrected; R-20/R-21
  registered. Deferred-gap backlog issues filed for: LICENSE
  selection (Brian legal decision), threat model, CHANGELOG,
  backup/recovery runbook, CODE_OF_CONDUCT, public CONTRIBUTING,
  retrospective record, GOV PRD tracking. See
  AGILE_DOCUMENTATION_INVENTORY.md §deferred deliverables for
  authoritative mapping. No issues closed; M02 remains open.

- **DEVIN-016 persona addendum (2026-12-31):** coverage gap
  analysis added (PERSONA_COVERAGE_GAP_ANALYSIS.md). Recommendation:
  ADD X02 privacy/data-lifecycle reviewer (provisional), merge
  X01/X04 scopes into P04/P05, defer X03 to platform decision.
  Active panel unchanged at 21 pending Brian. New issue filed
  for the expansion decision; labels document+MVP; Project #4.

- **DEVIN-017 (2026-12-31):** post-merge governance/persona/
  M02-readiness cycle on `docs/devin-017-persona-m02-readiness`.
  PR #44 verified MERGED (0558c9d). Brian's DEVIN-017 decisions
  recorded: governance baseline approved (CTRL-011), X02
  activated as 22nd persona + X01/X04 merges + X03 defer
  (CTRL-012, resolves issue #43's decision request), milestone-
  gated flow approved, finance N/A, PRODUCT_GOAL structure
  approved (metrics OPEN). Delivered: PERSONA_COVERAGE_MATRIX
  xlsx+MD v0.2 + parity checker, X02 definition, register v0.4,
  DEVIN_INSTRUCTIONS v1.1 preamble/post-report, M02 closure-
  readiness audit (CONDITIONAL GO). New tracking issue filed.
  No issues closed; M02 remains open.

- **DEVIN-018 (2026-12-31):** M02 governance-resolution cycle on
  `docs/devin-018-m02-governance` (baseline main @ 4edd29c, PR
  #46 verified merged). Delivered: CI gating proposal (pytest
  promotion, NOT applied), privacy/retention decision packet
  (Option A recommended, durations OPEN), >90d signatory-grant
  approver-roster packet (Option B recommended, fail-closed
  preserved), DECISION_LEDGER (16 open decisions), retro
  template + metric candidates (PROPOSED), M02 audit v0.2
  (CONDITIONAL GO), 22-persona governance review (9P/13C/0F).
  Docs-only. New tracking issue filed; no closures; M02 open.

- **DEVIN-019 (2026-12-31):** M02 final governance/docs cycle on
  `docs/devin-019-m02-final-governance` (baseline main @
  c431da6, PR #48 verified merged). WP1: Brian's DEVIN-018
  decision approvals recorded — D-02 Option A direction, D-03
  Option B direction, D-04 pytest promotion APPROVED (gh api
  PUT → 404 token scope; effective state verified unchanged;
  Brian-facing steps + rollback supplied), D-15 M02 closure
  DEFERRED. WP2: ISSUE_DOCUMENTATION_COVERAGE.md — all 30 open
  issues with artifact/req/test/risk/persona/dep/next/approval;
  overlaps reconciled. WP3: audit v0.3 gate-by-gate
  (8 PASS/8 CONDITIONAL/1 BLOCKED-license/1 DEFERRED-closure).
  WP4: 22-persona review 9P/13C/0F. Docs-only; no closures;
  M02 remains open (deferred per Brian).

- **DEVIN-020 (2026-12-31):** M02 final acceptance + all-issue
  review on `docs/devin-020-m02-acceptance` (baseline main @
  b25eae4, PR #49 verified merged). WP1: closure recommendations
  for all 30 open issues — #35/#43/#45 CLOSE candidates,
  #22/#47 SPLIT, 13 KEEP OPEN (DRAFT/PROPOSED doc ratification
  backlog is the dominant M02 gate), 12 DEFER. Addendum:
  ALL_ISSUE_ACCEPTANCE_REVIEW.md with per-issue applicable
  persona verdicts; #35/#43/#45/#22 moved to Project #4
  Brian Review (comments posted, NOT CLOSED). WP2: D-04
  re-verified APPROVED-not-applied (404 persists). WP3:
  M02_ACCEPTANCE_PACKET.md — retention duration options table
  (values unapproved), approver-roster decision form, distinct
  open decisions, CONDITIONAL GO. WP4: 22-persona review
  9P/13C/0F. Docs-only; no closures.

- **DEVIN-023 (2026-12-31):** M02 FORMALLY CLOSED. Brian's
  written authorization: 13 issues closed with evidence
  comments (#3,#10,#11,#12,#13,#14,#15,#18,#19,#23,#42,#47,
  #53); milestone #2 state=closed (18/18); deferred issues
  retargeted (#4/#16→M03, #17/#20→M05, #21→M04); RETRO-001
  first retrospective; M03_PLANNING_PACKET.md delivered
  (planning only, all PROPOSED). Project #4 synced. 19 issues
  remain open (future milestones + open decisions).

- **DEVIN-022 corrections (2026-12-31):** Brian's final-
  verification instruction: disposition groups confirmed
  5/6/5=16 unique (#11 correctly under ACCEPT WITH
  CORRECTION); closure candidates enumerated = 11 doc issues
  + #47 = 12 total; report wording corrected in STATUS,
  register, PR body. D-04 independently re-verified
  [validate,pytest]. No decisions changed; no closures.

- **DEVIN-022 (2026-12-31):** M02 ratification implementation
  on `docs/devin-022-ratification-implementation` (baseline main
  @ c80fe58; PR #54 merged verified). Applied Brian's 16
  dispositions: 5 APPROVED as written, 6 APPROVED w/
  corrections, 5 DEFERRED; retro template v0.2 ratified (D-10
  resolved). CLOSE recommendations issued for #3,#10–#15,#18,
  #19,#23,#42 + #47 (all await Brian). D-04 4th verification:
  still validate-only (#53). Packet v0.4 CONDITIONAL GO.
  Docs-only; no closures.

- **DEVIN-021 (2026-12-31):** M02 doc ratification + final
  acceptance on `docs/devin-021-m02-ratification` (baseline
  main @ e7266a9; PR #50 merged verified; #22/#35/#43/#45
  CLOSED by Brian verified). WP1: M02_DOCUMENT_RATIFICATION_
  PACKETS.md — 16 M02 doc issues packeted (5 ACCEPT-AS-WRITTEN,
  6 ACCEPT-WITH-CORRECTION, 5 DEFER); #42 retro v0.2
  ratification-ready proposal. WP2: #47 residuals split → new
  issues #51 (D-02 durations), #52 (D-03 roster), #53 (D-04
  pytest check); #47 stays OPEN. WP3: protection still
  validate-only — BLOCKED gate, Brian steps in
  CI_GATING_PROPOSAL.md. WP4: acceptance packet v0.3 —
  CONDITIONAL GO, M02 not closed. WP5: 22-persona 9P/13C/0F.
  Docs/governance only.

- **DEVIN-020 corrections (2026-12-31):** Brian's final-corrections
  instruction applied on PR #50 branch. Corrected open-issue
  count 30→**33** (verified `gh issue list`); #23 row added to
  acceptance review (was missing); #42 explicitly classified
  KEEP OPEN (D-10 pending); #22 recommendation SPLIT→CLOSE
  (scope-limited — threat model is separate issue #37);
  #47 remains SPLIT (deliverable merged; D-02/D-03/D-04 policy
  specifics pending). Corrected tallies: CLOSE 4 (#22,#35,#43,
  #45) / SPLIT 1 (#47) / KEEP OPEN 12 / DEFER 16 = 33.
  No issue states changed; #35/#43/#45/#22 stay Brian Review.

- **DEVIN-024 (2026-12-31):** M03 planning & review cycle on
  `docs/devin-024-m03-planning` (baseline main @ da48b2b; PR #56
  merged verified; M02 closed). Delivered M03_REQUIREMENTS.md
  (29 PROPOSED REQs), M03_ARCHITECTURE.md, M03_TEST_MATRIX.md
  (~120 planned cases), DEVIN-024_GOVERNANCE_REVIEW.md (8P/14C/0F).
  Comments posted to #4, #16, #17 linking artifacts — no
  duplicates created, no issues closed, no implementation.
  Awaiting Brian: B-01..B-06 decisions + M03 implementation
  authorization.

- **DEVIN-024 WP0 addendum (2026-12-31):** Brian-approved
  mandatory pre-M03 reconciliation executed. Full M02-related
  inventory built (40 issues API-verified; milestone #2 = 18/18
  closed). Deliverable: docs/governance/
  M02_POST_CLOSURE_RECONCILIATION.md — dispositions VC 19 /
  CF 14 / DP 5 (open=19 reconciles exactly); append-only
  carryforward register; Project #4 hygiene: PR #57 → Brian
  Review (only mutation); 3 cosmetic flags (closed #35/#43/#45
  status, #4 Ready vs Backlog, #40 no milestone) left unchanged
  per open-items-only rule. No closures, no milestone changes.

- **DEVIN-024 final corrections (2026-12-31):** Brian recorded
  M03 directions B-01..B-06 (D-17..D-22): XLSX+ODS scope,
  conditional odfpy preference, temp-staging direction,
  records-only matching, retention BLOCKED for production,
  limits PROPOSED only. ezodf license corrected to MIT
  (ADR-006); odfpy dual-license nuance preserved. No closures,
  no new issues, no implementation.

- **DEVIN-024 persona/roadmap addendum (2026-12-31):** full
  M01–M07 completed-vs-remaining matrix + 22-persona review +
  recommendation register + M03–M07 rebaseline delivered on PR
  #57. 4 planning-scope recommendations applied (milestone
  checklist, person/role resolution rules, PERF expansion,
  loss-manifest rubric); 3 proposed for Brian (priority order,
  M03a/M03b split, #37 timing); 5 carried; 2 rejected; 1 blocked
  (cosmetic Project flags). No closures, no new issues.

- **DEVIN-025 (2026-12-31):** M03a spreadsheet foundation
  implemented on `feat/m03a-spreadsheet-foundation` (baseline
  main @ 99b6d51; PR #57 merge verified). New package
  backend/app/spreadsheet/ — canonical model, XLSX (openpyxl
  3.1.5, MIT, pinned) + ODS (stdlib guarded) adapters,
  IMP-* validation, in-memory staging with deterministic
  cleanup, template generators. 21 new tests EXECUTED (21/21
  local PASS); no schema/API/persistence; odfpy deferred per
  B-02; production imports impossible (no entrypoint). Threat
  model update linked to #37 (kept open). 22-persona review:
  10P/8C/4NYT/0F. PR pending; no closures.

- **DEVIN-025 social-preview addendum (2026-12-31):** stage-accurate
  preview asset created (M03a In Progress, 1280x640) under
  docs/branding/social-preview/ with provenance README +
  CURRENT_SOCIAL_PREVIEW.md pointer + recurring checklist gate in
  MILESTONE_COMPLETION_POLICY. Status: PREPARED, NOT PUBLISHED —
  Brian uploads via Settings → Social preview.
