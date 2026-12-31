# DECISION LOG — Open RACI Manager

Architectural and governance decisions. Superseded decisions are
retained, not deleted.

## Brian's approved decisions — recorded DEVIN-007 (2026-12-30)

Per DEVIN-007 authorization, Brian accepted the DEVIN-006
recommendations:

1. **Requirements baseline:** PR-01…PR-25 approved as the M01
   requirements baseline, **subject to final verification and the
   actual merge of PR #8**. Baseline is not "merged" until PR #8
   lands on `main`. Tracked via issue #1.
2. **ADR-005:** approved M02 architecture direction confirmed —
   React+TypeScript, Python+FastAPI, PostgreSQL, Docker,
   pytest+Playwright, GitHub Actions, openpyxl, odfpy (preferred
   ODS candidate). Issue #2 acceptance criteria satisfied.
3. **ADR-006:** odfpy confirmed as preferred ODS candidate;
   Apache License 2.0 selected; final compatibility acceptance
   requires M03 testing; XLSX/ODS import/export remain mandatory.
4. **M01 test applicability:** N/A accepted for acceptance
   criteria 4–6 **limited to application-level testing** not
   applicable to repository governance. Functional, authorization,
   security, accessibility, and UAT obligations are preserved for
   implementation milestones.

## ADR-001: Branch protection for `main`

- **Date:** 2026-12-30
- **Status:** Implemented and verified via GitHub API (2026-12-30)
- **Context:** Governance requires PR-only changes, no force pushes,
  no deletion of `main`, merge authority reserved for Brian.
- **Decision:** Configure GitHub branch protection / ruleset on
  `main` requiring pull requests and status checks, blocking force
  pushes and deletions. Devin never merges.
- **Enforced settings:** require PR + 1 approval (stale reviews
  dismissed), required status check `validate`, enforce admins,
  no force pushes, no deletions, conversation resolution required.
- **Limitation:** GitHub cannot distinguish Devin's token from
  Brian's; "Devin never merges" is enforced by policy and by the
  requirement that every merge has Brian's approval. If Brian's
  account approves, either identity could technically click merge.
- **Verification caveat:** the required check context `validate`
  must match the CI job name; verify after the first workflow run.

## ADR-002: Modular monolith architecture

- **Date:** 2026-12-30
- **Status:** Draft — pending Brian's approval
- **Context:** Governance requires modular monolith initially,
  documented boundaries, future scalability, AI readiness.
- **Decision:** Single deployable with bounded modules
  (`api`, `authz`, `raci-core`, `import`, `matching`, `ownership`,
  `audit`, `ai-gateway`) per `docs/architecture/ARCHITECTURE.md`.
- **Consequences:** Module interfaces must be documented; hot
  modules may be extracted later; AI integrates only via
  `ai-gateway`.

## ADR-003: Immutable published versions and audit records

- **Date:** 2026-12-30
- **Status:** Draft — pending Brian's approval
- **Context:** Governance rules 15–17 require immutable historical
  RACI records and sign-off for ownership transfers.
- **Decision:** `RaciVersion` and `AuditRecord` are append-only;
  corrections are new records; transfers require recorded sign-off.
- **Consequences:** No update/delete paths for these entities;
  data-retention policy needed (see RISK R-07).

## ADR-006: ODS library selection (APPROVED DIRECTION)

- **Date:** 2026-12-30 (licensing corrected DEVIN-006)
- **Status:** Approved direction — odfpy preferred candidate under
  **Apache License 2.0** election; final acceptance conditional on
  M03 compatibility/round-trip testing. ezodf rejected
  (unmaintained since 2015; MIT per LICENSE.txt).
- **Correction:** odfpy is dual-licensed GPL-2.0+ OR Apache-2.0
  (upstream README verified), NOT GPL-only. ezodf is MIT, not
  ambiguous (residual: GPL text reported in `__init__.py`, issue
  #34, unverified — moot unless ezodf reconsidered).
- **Full analysis:** `docs/decisions/ADR-006-ods-library.md`

## ADR-005: Technology stack (APPROVED DIRECTION)

- **Date:** 2026-12-30
- **Status:** Approved architecture direction for M02 planning per
  DEVIN-006 authorization; implementation details pending validation
- **Decision:** React+TypeScript frontend; Python+FastAPI backend;
  PostgreSQL; Docker dev environment; pytest+Playwright testing;
  GitHub Actions CI; openpyxl (XLSX) + odfpy/Apache-2.0 (ODS).
- **Full analysis:** `docs/decisions/ADR-005-technology-stack.md`

## ADR-004: AI disabled by default with human authorization

- **Date:** 2026-12-30
- **Status:** Draft — pending Brian's approval
- **Context:** Governance architecture requirements on AI.
- **Decision:** AI behind feature flags (default off); recommendations
  require human authorization; AI cannot approve ownership changes
  or publish versions; server-side enforcement.
- **Consequences:** `ai-gateway` module; AI-safety test plan applies
  to any enablement PR.

## M02-PLAN: Architecture decision package submitted (PROPOSED)

- **Date:** 2026-12-30
- **Status:** Pending Brian's review — NOT approved
- **Context:** DEVIN-008 M02 planning produced 10 PROPOSED docs +
  M02_DECISION_PACKAGE.md with open questions Q1–Q10.
- **Decision needed:** approve/amend each proposal; answer Q1–Q10
  (authn, scoping, signatory delegation, quorum, retention,
  perf targets, platform, encryption, CSV exclusion, CI checks);
  then authorize M02 implementation separately.

## M02-Q: Q1–Q10 directional decisions approved (DEVIN-009)

- **Date:** 2026-12-30
- **Status:** Directional approvals recorded; numeric/policy
  sub-decisions remain OPEN
- **Context:** Brian reviewed the DEVIN-008 decision package via
  Copilot and approved meanings for all ten questions.
- **Decision:** OIDC-primary authn w/ dev-only local accounts;
  org/project/RACI scoping; explicit time-limited signatory
  delegation; configurable quorum + mandatory owner acceptance
  (numeric default open); configurable retention classes (durations
  open); provisional perf targets (numbers open); Docker dev +
  deployment-neutral (platform open); encryption in transit+at rest
  w/ managed keys; CSV excluded; progressive CI by milestone.
- **Evidence:** docs/architecture/M02_DECISION_CROSSWALK.md;
  updated AUTHZ_MODEL, DATA_MODEL_M02, OWNERSHIP_STATE_MACHINE,
  AUDIT_RETENTION, SECURITY_SCALABILITY, SPREADSHEET_SPEC,
  TESTING_ARCHITECTURE, M02_DECISION_PACKAGE, M02_PLANNING_LEDGER.
- **Branch note:** M02 planning moved to `m02/architecture-planning`;
  M02 commit reverted from PR #8 (27daf1f) to keep the M01 baseline
  PR clean.

## M02-D: D1–D5 architecture corrections approved (DEVIN-010)

- **Date:** 2026-12-30
- **Status:** Approved directions recorded; numeric/policy
  sub-decisions remain OPEN
- **Decision:** D1 version-scoped single-Accountable (normalized
  version tables + atomic publish); D2 mandatory incoming-owner
  acceptance + configurable quorum + exact-revision signature
  binding (numeric default open); D3 delegation capped at 90 days
  default with authorized audited renewal; D4 provider-neutral
  OIDC/SSO + provider-neutral managed encryption keys, dev-only
  local accounts; D5 independently approved deletion, append-only
  audit, integrity verification (hash-chain vs manifest open).
- **Evidence:** DATA_MODEL_M02, OWNERSHIP_STATE_MACHINE,
  AUTHZ_MODEL, AUDIT_RETENTION, SECURITY_SCALABILITY,
  M02_DECISION_CROSSWALK §D1–D5, M02_PLANNING_LEDGER.

## M02-PG: Performance targets + G1–G9 approved (DEVIN-011)

- **Date:** 2026-12-30
- **Status:** Approved (provisional targets; governance rules)
- **Decision:** P1–P7 latency/throughput/concurrency + RPO ≤15min
  + RTO ≤4h approved as PROVISIONAL planning targets subject to
  M07 benchmarking — not demonstrated results. G1 quorum default
  (1 primary + owner acceptance + 0 secondary); G2 retention
  durations OPEN + legal review before deployment; G3 platform →
  M07; G4/G5 vendor-neutral OIDC/KMS; G6 hash-chain audit
  integrity approved; G7 purge independence (no admin bypass,
  emergency exceptions need separate approval); G8 >90-day
  delegation needs independent authorization; G9 progressive CI,
  required checks no earlier than M03 once reliable.
- **Topology:** Brian merged PR #24 into `setup/initial-governance`
  (5b4df97); PR #8 remains OPEN → `main`; baseline NOT on main.
- **Evidence:** M02_DECISION_CROSSWALK §P/G, SECURITY_SCALABILITY,
  OWNERSHIP_STATE_MACHINE, AUTHZ_MODEL, AUDIT_RETENTION,
  TESTING_ARCHITECTURE, M02_PLANNING_LEDGER.

## GOV-EX: Consolidated-baseline exception approved (post-merge verification)

- **Date:** 2026-12-31
- **Status:** Approved by Brian's actions + this record
- **Context:** Brian merged PR #24 and PR #25 into
  `setup/initial-governance` before merging PR #8, so the M01
  baseline PR carried the full M02 *planning* package (docs only,
  all PROPOSED/approved-direction marked) rather than M01 content
  alone. M02 planning acceptance remains a separate, uncompleted
  gate; implementation is still unauthorized.
- **Decision:** Accept the consolidated baseline — M01 governance
  and M02 planning documentation merged to `main` together via
  PR #8 (9c355b5). Recorded as an explicit exception to strict
  milestone separation, limited to planning artifacts.

## M02-IMPL-1: Foundation implementation Cycle 1 authorized (DEVIN-012)

- **Date:** 2026-12-31
- **Status:** Approved by Brian (DEVIN-012 assignment)
- **Decision:** Authorize M02 implementation Cycle 1 on branch
  `m02/foundation-cycle1`: modular-monolith skeleton (FastAPI +
  React/TS), Docker dev setup, foundational Alembic migrations
  with safe run/rollback, one-Accountable-per-row-and-version
  enforcement, atomic publish + immutable history, 4 roles +
  scoped signatory grants, dev-only identity refused in deployed
  mode, minimal foundation APIs, tests (D1/D2/D3 + negatives +
  unit/integration/authz + smoke). Explicitly NOT authorized:
  M03–M07 features, spreadsheet processing, GUI workflows,
  deployment, merges.
- **Evidence:** DEVIN-012 assignment; M02_PLANNING_LEDGER
  §DEVIN-012.

## P12-ADD: Principal Frontend Experience and Interaction Architect added (DEVIN-012 addendum)

- **Date:** 2026-12-31
- **Status:** Approved by Brian (addendum to DEVIN-012)
- **Decision:** Expand simulated review roster from 20 to **21
  personas** — add P12 (15+ yrs frontend engineering, enterprise
  UX/UI, interaction architecture, React/TS, design systems,
  frontend performance). P12 owns visual excellence, interaction
  quality, design-system consistency, frontend responsiveness;
  coordinates with P08/V04 on accessibility — WCAG 2.2 AA remains
  the baseline. M02 scope limited to scaffold + design-system
  review; UI tests marked NOT YET TESTABLE until M04; measurable
  UI checks (visual regression, responsive/cross-browser,
  interaction E2E, Core Web Vitals LCP/INP/CLS) defined for
  M04/M07 with thresholds/environments still OPEN.
- **Evidence:** SME_PERSONAS.md §P12; TESTING_ARCHITECTURE.md
  §Frontend experience quality gates; MILESTONES.md M02/M04/M07.

## UIQ-1: UI quality rubric UI-01…17 + 21-persona review canonicalized (DEVIN-012 addendum)

- **Date:** 2026-12-31
- **Status:** Approved by Brian (addendum to DEVIN-012)
- **Decision:** Canonical UI acceptance rubric (17 dimensions,
  milestone gates M02/M03–M05/M04/M06/M07) and per-persona review
  matrix recorded in `docs/testing/UI_QUALITY_CHECKLIST.md`;
  linked from TESTING_ARCHITECTURE, TRACEABILITY, SME_PERSONAS,
  M02 ledger. Verdicts limited to PASS/CONDITIONAL/FAIL/NOT YET
  TESTABLE with evidence required for PASS. Test-cleanup
  privilege bypass reviewed and guarded (R-17 MITIGATED).
- **Evidence:** docs/testing/UI_QUALITY_CHECKLIST.md;
  backend/tests/conftest.py guard; executed denial/remote-refusal
  checks 2026-12-31.

## M02-IMPL-2: Cycle 2 scope + signature-revision DB enforcement (DEVIN-013)

- **Date:** 2026-12-31
- **Status:** Approved by Brian (DEVIN-013 assignment)
- **Decision:** Authorize Cycle 2 bounded scope (authz hardening,
  ownership-transfer foundations, concurrency/API/frontend-token
  work, evidence). Exact-revision signature binding implemented
  as composite FK `(approval_request_id, revision) →
  approval_requests(id, revision)` — resolves the previously
  documented service-only enforcement gap at the DB boundary.
  approval_requests frozen except status transitions (trigger);
  signatures INSERT-only; self-grant prohibited by CHECK.
- **Evidence:** migration 0002; test_ownership_db.py (12 direct-DB
  tests); TEST_EVIDENCE.md DEVIN-013 sections.

## M02-IMPL-3: Cycle-2 corrective verification (DEVIN-013 final corrections)

- **Date:** 2026-12-31
- **Status:** Approved corrective scope by Brian
- **Decision:** (1) Authoritative 21-persona Cycle-2 review matrix
  recorded in UI_QUALITY_CHECKLIST.md — tally PASS 12 / CONDITIONAL 9
  / FAIL 0, reconciling an earlier narrative miscount. (2) Signature
  supersession proven only at DB invariant level; end-to-end
  supersession semantics explicitly deferred to M06 service.
  (3) approval_request_guard column-freeze verified per-field;
  status-transition VALIDITY deferred to M06 state machine.
  (4) KNOWN LIMITATION recorded: routed_by/routed_at are non-status
  columns frozen at INSERT by the guard — M06 workflow must populate
  them at creation or revise the guard under change control.
  (5) Concurrency evidence strengthened: deterministic
  FOR UPDATE NOWAIT lock-contention test + barrier-released 3-round
  race; no sleep-based timing.
- **Evidence:** test_ownership_db.py (16 tests); TEST_EVIDENCE.md
  DEVIN-013-FIX; UI_QUALITY_CHECKLIST.md Cycle-2 matrix.

## M02-IMPL-4: Cycle 3 scope + contract decisions (DEVIN-014)

- **Date:** 2026-12-31
- **Status:** Cycle-3 scope approved by Brian (DEVIN-014);
  `/drafts` recommendation PENDING Brian ratification
- **Decision:** (1) Admin foundations: users/roles + signatory
  grants under scoped-U01 coverage (`app/auth/scope.py` ancestor
  resolution); global resources require global U01; self-grant and
  self-renewal denied; 90-day hard cap; >90-day extensions fail
  CLOSED pending approver roster (OPEN). (2) Migration 0003:
  `uq_signatory_grant` recreated NULLS NOT DISTINCT — closes a
  real duplicate-global-grant hole. (3) `/drafts`: RECOMMEND
  retaining matrix-scoped live draft; defer first-class `/drafts`
  resources to M04 planning — no contract change made.
  (4) OpenAPI snapshot contract test with reviewed-snapshot change
  control. (5) `backend-tests.yml` CI added NON-REQUIRED per G9.
- **Evidence:** routes_admin.py, scope.py, migration 0003,
  test_admin_api.py (16), test_openapi_contract.py,
  openapi.snapshot.json, TEST_EVIDENCE.md DEVIN-014.

## M02-IMPL-5: Cycle 4 scope + governance decisions (DEVIN-015)

- **Date:** 2026-12-31
- **Status:** Cycle-4 scope approved by Brian (DEVIN-015 +
  Project/labels addenda); `/drafts` ratification still PENDING
- **Decision:** (1) `user_roles` multi-scope grants per Brian
  decision A2 — surrogate `id` PK + `UNIQUE NULLS NOT DISTINCT`
  + scope-pair CHECK (migration 0004); PK-column approach
  impossible (NULL scope columns), UNIQUE-constraint approach
  chosen. (2) Admin denial auditing: `<action>.denied` audit
  events committed before error raise; `entity_id` = target
  resource or actor (`entity_type='access'` for endpoint-level);
  `actor_role` records real caller roles (was hardcoded U01).
  (3) U04 draft-edit: own-draft (`created_by`) + scope-covered +
  `status='draft'` required; publish stays U01-only (NA-02).
  (4) `/me` + `/me/preferences`: any authenticated principal,
  own prefs only, partial upsert, audited.
  (5) OpenAPI→TS generation via `scripts/generate_ts_types.py`
  from the enforced snapshot — regenerate with snapshot changes.
  (6) pytest CI: timeout+concurrency hardening; remains
  NON-REQUIRED per G9.
  (7) Governance addenda: canonical labels `Defect`/`enhancement`/
  `MVP`/`document`; milestone tracking issues #30–#33 for
  M03–M06; ISSUE_LOG/RISK_REGISTER maintained per addendum.
- **Evidence:** migration 0004, routes_admin/routes_raci/
  routes_me, test_admin_api/test_integration/test_me (75 total),
  openapi-types.ts, TEST_EVIDENCE.md DEVIN-015, GitHub Project #4.

## M02-IMPL-6: Ratification of pending Cycle-3/4 items (DEVIN-015 final)

- **Date:** 2026-12-31
- **Status:** APPROVED by Brian — "DEVIN-015 Final Approval and
  Governance Instructions" (written, this session)
- **Decision:** (1) `/drafts` recommendation RATIFIED — retain
  matrix-scoped live draft for MVP; defer first-class
  `/drafts/{id}` resources to M04 evaluation (supersedes the
  pending status in M02-IMPL-4). (2) Architecture diagrams,
  persona review register, control log, labels/issue/risk
  governance APPROVED as delivered on PR #34. (3) M02
  closure-readiness audit preparation APPROVED; M02 itself NOT
  closed; M03–M07 not started.
- **Evidence:** CONTROL_LOG CTRL-005; PR #34.

## GOV-BASELINE-1: DEVIN-016 governance baseline + persona expansion (DEVIN-017)

- **Date:** 2026-12-31
- **Status:** APPROVED by Brian — DEVIN-017 post-merge handoff
  instructions (written), following PR #44 merge 0558c9d
- **Decision:** (1) Governance PRD v1.0, DEFINITION_OF_DONE,
  SECURITY.md, CODEOWNERS and PMI/Agile alignment matrix
  APPROVED as initial governance baseline (aligned-and-tailored,
  no formal PMI compliance claimed). (2) **X02 Privacy and Data
  Lifecycle Reviewer activated as the 22nd active persona**;
  verdict begins NOT YET REVIEWED; original 21 personas and all
  historical verdicts preserved. (3) X01 scope merged into P04,
  X04 into P05; X03 deferred to deployment-platform decision
  (provisionally covered by P10/V05). (4) Milestone-gated agile
  delivery approved — no formal Scrum sprints claimed;
  finance/budget N/A absent funded resources. (5) PRODUCT_GOAL
  structure approved; measurable success metrics remain a
  separate OPEN Brian decision. (6) LICENSE (#36), approver
  roster, retention periods (R-07), UI thresholds (R-16),
  platform, retrospective format, threat-model timing remain
  OPEN. (7) Real-world accessibility UAT participant remains a
  future M04/M07 recruitment decision.
- **Evidence:** CONTROL_LOG CTRL-011/CTRL-012; PR #44 merge
  0558c9d; PERSONA_COVERAGE_MATRIX v0.2; SME_PERSONAS.md X02;
  PERSONA_REVIEW_REGISTER v0.4.

## GOV-RESOLUTION-1: DEVIN-018 governance-resolution packets

- **Date:** 2026-12-31
- **Status:** PROPOSED — packets delivered; all underlying
  decisions remain Brian's (see DECISION_LEDGER.md D-01..D-16)
- **Decision:** none taken by Devin — this entry records the
  *delivery* of decision packets, not decisions:
  (1) CI_GATING_PROPOSAL.md — pytest required-check promotion
  proposed, NOT applied; (2) PRIVACY_RETENTION_PACKET.md —
  Option A recommended, durations unset; (3)
  SIGNATORY_GRANT_DECISION_PACKET.md — Option B recommended,
  fail-closed preserved; (4) DECISION_LEDGER.md created;
  RETROSPECTIVE_TEMPLATE.md + PRODUCT_GOAL metric candidates
  drafted PROPOSED; M02 audit updated to v0.2 CONDITIONAL GO.
- **Evidence:** CONTROL_LOG CTRL-016..019; PR #46 merge
  4edd29c baseline; TEST_EVIDENCE DEVIN-018.

## GOV-FINAL-1: DEVIN-018 decision approvals + DEVIN-019 execution

- **Date:** 2026-12-31
- **Status:** APPROVED (WP1 items) per Brian's written
  DEVIN-019 instructions; WP2–WP4 delivered for review
- **Decision:** (1) **D-02 APPROVED DIRECTION** — Option A
  time-based retention with archival controls; durations,
  deletion exceptions, legal constraints and implementation
  remain pending Brian; R-07 stays OPEN; X02 reviews privacy
  design. (2) **D-03 APPROVED DIRECTION** — Option B named
  independent approver roster with separation of duties;
  approver names/delegation/>90d implementation pending;
  fail-closed 90-day cap and tests preserved. (3) **D-04
  APPROVED** — promote `pytest` to required check retaining
  `validate`; application attempted via gh api → 404
  (insufficient token scope); effective state verified
  UNCHANGED (contexts=[validate]); Brian-facing steps +
  rollback supplied in CI_GATING_PROPOSAL.md. (4) **D-15
  APPROVED** — M02 closure DEFERRED until required
  gates/decisions resolved. (5) DEVIN-018 conditional
  acceptance + PR #48 merge c431da6 recorded. LICENSE,
  retention durations, approver names, metric values,
  platform, UI thresholds remain OPEN.
- **Evidence:** CONTROL_LOG CTRL-020/021; PR #48 merge
  c431da6e1af9be81484cb76c9d096f1e43940eb0.

## GOV-CLOSURE-1 — DEVIN-023 M02 formal closure + M03 planning handoff (2026-12-31)
- **Decision:** Brian explicitly approved (written DEVIN-023):
  (1) close 13 completed issues #3,#10–#15,#18,#19,#23,#42,#47,
  #53 — each closed only after a substantive issue-specific
  acceptance comment; (2) formally close M02 after evidence
  reconciliation — milestone #2 set state=closed (18 closed /
  0 open); (3) authorize M03 **planning only** —
  M03_PLANNING_PACKET.md delivered, all items PROPOSED.
  Deferred issues retargeted to true gate milestones. First
  retrospective RETRO-001 recorded from verified history.
  Open decisions preserved: #51 (D-02), #52 (D-03), #36 (D-01),
  #37 (D-09), D-05/D-06/D-07, #5/#6 and milestone trackers.
- **Evidence:** PR #55 merge 9f3e7ba; protection verified
  [validate,pytest]; CONTROL_LOG CTRL-038..041; per-issue
  comment URLs on each closed issue.

## GOV-RATIFICATION-1 — DEVIN-022 M02 ratification implementation (2026-12-31)
- **Decision:** Brian approved all 16 DEVIN-021 ratification
  dispositions and the #47 split via written DEVIN-022
  instructions. Devin applied them: 5 docs APPROVED as written
  (#3 PERMISSIONS, #10 ARCHITECTURE+MODULES, #13/#15 via
  DATA_MODEL_M02, #14 versioning scope), 6 APPROVED with
  specified corrections (#11 supersession, #12 deferred
  details→M04/M06, #18 M06 carry-over, #19 provisional-targets
  clarification, #23 #53 residual, #42 retro v0.2), 5 DEFERRED
  with milestone gates (#20→M05/M07, #4→M03, #16→M03, #17→M05,
  #21→M04). D-10 resolved (retro format ratified). Per-issue
  CLOSE recommendations issued for #3,#10–#15,#18,#19,#23,#42
  and #47 — none closed by Devin. D-04 remains APPROVED-not-
  applied (#53). M02 verdict CONDITIONAL GO; not closed.
- **Evidence:** PR #54 merge c80fe58; CONTROL_LOG
  CTRL-032..035; gh api protection re-check.

## GOV-ACCEPTANCE-1 — DEVIN-020 M02 final acceptance & issue review (2026-12-31)
- **Decision:** Brian's DEVIN-020 instructions authorize a
  review-and-recommendation pass only. Devin evaluated all 30
  open issues against their own authorized scope
  (ISSUE_CLOSURE_RECOMMENDATIONS.md + ALL_ISSUE_ACCEPTANCE_REVIEW.md):
  3 CLOSE candidates (#35/#43/#45), 2 SPLIT (#22/#47),
  13 KEEP OPEN (M02 doc-ratification backlog), 12 DEFER.
  Four issues (#35, #43, #45, #22) met the eligibility gate and
  were moved to Project #4 `Brian Review` with
  "NOT CLOSED; AWAITING BRIAN ACCEPTANCE" comments. D-04
  re-verified: still APPROVED, still NOT APPLIED (404).
  M02 verdict remains CONDITIONAL GO; closure deferred per
  D-15. No closures executed.
- **Evidence:** PR #49 merge b25eae4; Project #4 mutations;
  gh api protection re-check; CONTROL_LOG CTRL-023..025.

## GOV-M03-1 — DEVIN-024 M03 planning & review authorization (2026-12-31)
- **Decision:** Brian's DEVIN-024 instructions authorize M03
  *planning and review only* — requirements specification,
  architecture proposal, requirements-to-tests matrix, 22-persona
  independent review, GitHub issue sync, and acceptance packet.
  Explicit exclusions: no implementation, no migrations, no code,
  no issue/milestone closures, no merges. All deliverables carry
  PROPOSED status; 6 discrete Brian decisions (B-01..B-06) logged
  in M03_REQUIREMENTS.md and DECISION_LEDGER D-17..D-21.
- **Evidence:** PR #56 merge da48b2b; M02 milestone closed;
  docs/requirements/M03_REQUIREMENTS.md, docs/architecture/
  M03_ARCHITECTURE.md, docs/testing/M03_TEST_MATRIX.md,
  docs/personas/DEVIN-024_GOVERNANCE_REVIEW.md; CONTROL_LOG
  CTRL-042..044.

## GOV-M03-2 — Brian's M03 design directions recorded (2026-12-31)
- **Decision:** Brian's "DEVIN-024 Final Corrections and M03
  Decision Recording" authorizes recording six M03 directions:
  B-01/D-17 APPROVED DIRECTION (XLSX+ODS); B-02/D-18 CONDITIONAL
  DIRECTION (prefer odfpy — pending compatibility/security/
  license review, NOT install approval); B-03/D-19 APPROVED
  DIRECTION (controlled temporary staging, min-access+cleanup);
  B-04/D-20 APPROVED DIRECTION (records-only M03; workflow M05;
  never auto-accept); B-05/D-22 OPEN/BLOCKED FOR PRODUCTION
  (retention → #51, fail closed; synthetic tests may proceed);
  B-06/D-21 PROPOSED ONLY (10MB/50k candidates, not approved).
  Also corrects ezodf license record (MIT per ADR-006; rejected
  on maintenance) and odfpy dual-license nuance.
- **Evidence:** Brian's written final-corrections instruction;
  ADR-005/ADR-006; T0ha/ezodf, eea/odfpy, openpyxl upstream
  license sources; PR #57.

## GOV-M03-3 — DEVIN-024 full persona & roadmap review (2026-12-31)
- **Decision:** Brian's addendum authorized a full 22-persona
  review of completed-vs-remaining work across M01–M07 plus
  roadmap rebaseline, within planning scope only. Devin
  delivered: completion matrix, per-persona workstream review,
  15-recommendation disposition register (4 applied, 3 proposed
  for Brian, 5 carried, 2 rejected, 1 blocked), M03–M07
  rebaseline, expanded test matrix + UAT scripts. P02 dissent
  preserved; no verdict retroactively changed.
- **Evidence:** COMPLETED_VS_REMAINING.md,
  DEVIN-024_FULL_PERSONA_REVIEW.md,
  RECOMMENDATION_DISPOSITION_REGISTER.md, M03_M07_REBASELINE.md;
  PR #57.

## GOV-M03-4 — DEVIN-025 M03a implementation authorization (2026-12-31)
- **Decision:** Brian confirmed PR #57 MERGED (99b6d51), accepted
  R-02/R-05/R-07 records, and authorized limited M03a
  implementation: safe spreadsheet parsing, validation,
  standardized templates, controlled ephemeral staging, automated
  tests with synthetic fixtures. M03b export/integration,
  production imports, persistent storage, GUI, reconciliation,
  approvals, M04–M07 remain unauthorized. B-02 stays CONDITIONAL
  (odfpy NOT installed); B-05/#51 fail-closed; B-06 limits are
  provisional test guards only.
- **Evidence:** Brian's written DEVIN-025 instructions;
  backend/app/spreadsheet/*; 21 tests; M03A_SCOPE_MAP.md;
  M03A_THREAT_MODEL.md; PR #57 merge verification.
