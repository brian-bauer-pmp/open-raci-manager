# RISK REGISTER — Open RACI Manager

Reviewed DEVIN-004 Task 5 (2026-12-30). For each risk: mitigation
verified? tested? residual risk, evidence, recommendation.
Design documents alone do not close risks; several mitigations are
policy-level and remain open until exercised in application code.

## Summary table

| ID | Risk | Likelihood | Impact | Status | Owner |
|----|------|-----------|--------|--------|-------|
| R-01 | Requirements baseline unapproved; drafts may diverge | Low | High | MITIGATED 2026-12-30 (DEVIN-007): Brian approved PR-01…PR-25 baseline, effective on PR #8 merge. Residual: FR/NFR elaborations remain draft for M02 | Brian |
| R-02 | Technology stack undecided delays M02+ | Low | High | MITIGATED 2026-12-30 (DEVIN-007): ADR-005 approved direction recorded; issues #2/#9 closed; M02 planning unblocked pending authorization | Devin |
| R-03 | Branch protection unavailable | Low | Medium | CLOSED — verified via API 2026-12-30 (ADR-001); residual: CI queue delay tracked under R-09 | Devin → Brian |
| R-04 | Scope creep from unapproved requirements | Medium | High | OPEN — policy mitigation only; enforce via PR review | Devin |
| R-05 | AI features violate governance when enabled | Low | High | OPEN — design mitigation (flags, server-side denial, AI-safety tests); untested until M05+ | Devin |
| R-06 | Spreadsheet formats unknown → import rework | Medium | Medium | PARTIAL — XLSX/ODS now mandated (PR-04/PR-17); column/template specs still needed (issue #4) | Brian |
| R-07 | Immutable history vs deletion/GDPR conflict | Low | Medium | OPEN — needs Brian ruling; X02 Privacy/Data-Lifecycle Reviewer activated (DEVIN-017) to own privacy review; retention durations still OPEN | Brian + X02 |
| R-08 | GitHub Project board unavailable | Low | Low | CLOSED — Project #4 created, populated, statuses verified 2026-12-30 | Devin |
| R-09 | GitHub Actions degraded_performance blocks required `validate` check | Medium | Medium | OPEN — external dependency; incident reference: githubstatus.com Actions degraded_performance (2026-12-30T20:05Z); runs 52837863305/52839267675/52840182868/52842629950 queued | Devin → GitHub |
| R-10 | Incorrect signatory permission (Contributor barred from signing) | Medium | High | CLOSED 2026-12-30 (DEVIN-005): corrected — designated signatories from any role may sign; self-approval prohibited; SIGN-01…08 tests added | Devin |
| R-11 | Missing/incomplete SME definitions | Medium | Medium | CLOSED 2026-12-30 (DEVIN-005): 16 senior SMEs (P01–P11, V01–V05) documented in SME_PERSONAS.md | Devin |
| R-12 | Requirements traceability inconsistencies | Medium | Medium | OPEN — DEVIN-005 review found no duplicate IDs; PR-22 documented as refinement of PR-10; ACC mapping clarified; ongoing D3 enforcement | Devin |
| R-13 | ODS library compatibility/licensing | Low | Medium | MITIGATED 2026-12-30 (DEVIN-006): ADR-006 corrected — odfpy dual-licensed GPL-2.0+/Apache-2.0, Apache-2.0 elected; ezodf MIT but unmaintained (rejected). Residual: round-trip testing in M03; odfpy low maintenance | Devin |
| R-14 | PR #8 unmerged — governance + M02 planning baseline not on `main` | High | High | RESOLVED 2026-12-31: PR #8 merged by Brian (merge 9c355b5, validate PASS); baseline verified on `main`; M01 milestone closed | — |
| R-15 | M02 planning docs are PROPOSED; ~10 open decisions (Q1–Q10) could stall implementation | Medium | Medium | MITIGATED 2026-12-30 (DEVIN-009): Brian approved all ten directional choices (crosswalk doc). Residual OPEN sub-decisions: retention durations, perf numbers, quorum default, production platform, IdP/KMS products — tracked in M02_DECISION_PACKAGE §12 | Brian |
| R-16 | Frontend UI quality/performance unmeasured; scaffold-only in Cycle 1 | Medium | Medium | OPEN — P12 addendum (DEVIN-012): UI tests honestly marked NOT YET TESTABLE until M04; Core Web Vitals thresholds/environments still OPEN for M07 | Devin → Brian (thresholds) |
| R-17 | Test-teardown disables immutability triggers via owner role | Low | Medium | MITIGATED 2026-12-31 (DEVIN-012 addendum + corrections): `raci_app` proven denied (test-enforced); cleanup requires `RACI_DISPOSABLE_TEST_DB=1` marker + local host + dev/test name (5 negative tests); triggers unweakened | Devin |
| R-18 | Non-required pytest CI may mask regressions until promotion | Medium | Medium | MONITORING — **12/12 green** (full history); promotion proposal ready (CI_GATING_PROPOSAL.md, D-04); still non-required | Devin → Brian |
| R-19 | Migration 0004 downgrade fails loudly if multi-scope grants exist | Low | Low | MITIGATED — by design (loud failure, not silent privilege change); documented in migration + DATA_MODEL_M02 | Devin |
| R-20 | Public repo has no LICENSE — default copyright = all rights reserved; unclear reuse/contribution terms | Medium | Medium | OPEN — legal decision reserved to Brian; issue filed (DEVIN-016); Devin must not choose a license | Brian |
| R-21 | Documentation drift (stale statuses, missing index entries, unrecorded approvals) | Medium | Medium | MONITORING — first instance found+fixed in DEVIN-016 (ROADMAP M01/M02 statuses, ADR-005 open-input); mitigated by AGILE_DOCUMENTATION_INVENTORY + per-cycle sync rule | Devin → Brian |
| R-22 | M03 spreadsheet import risks (hostile files, data loss, retention) | Medium | High | PLANNING — DEVIN-024 produced M03_REQUIREMENTS (29 REQs, risk-mapped) + M03_ARCHITECTURE + M03_TEST_MATRIX; all mitigations PROPOSED pending Brian authorization; sub-risks tracked per requirement (R-M03-01..18) | Brian → Devin |

## Detailed review

### R-01 — Requirements baseline unapproved

- **Mitigation exists:** yes — all draft docs carry STATUS labels;
  D3 validator enforces traceability; issue #1 in Brian Review.
- **Mitigation tested:** partially — D3 PASS + negative test prove
  labeling/traceability mechanics work; actual approval pending.
- **Residual risk:** High until Brian approves baseline.
- **Evidence:** REQUIREMENTS.md header, issue #1, TEST_EVIDENCE.md.
- **Recommendation:** keep open; close only on Brian's approval.

### R-02 — Technology stack undecided

- **Mitigation exists:** yes — ADR-005 evaluation drafted
  (React+TS / FastAPI / PostgreSQL / Docker / pytest+Playwright).
- **Mitigation tested:** n/a — decision document, not code.
- **Residual risk:** High until decided; blocks M02 exit and all
  implementation milestones.
- **Evidence:** docs/decisions/ADR-005, issue #2.
- **Recommendation:** keep open; escalate to Brian as first M02
  decision.

### R-03 — Branch protection unavailable — CLOSED

- **Mitigation verified:** yes — API-verified 2026-12-30: PR
  required, 1 approval, `validate` check required, enforce_admins,
  no force pushes/deletions, conversation resolution.
- **Tested:** enforcement is live on `main`; first real test is
  any direct push attempt (not attempted — would violate policy).
- **Residual risk:** Low. GitHub cannot distinguish Devin's token
  from Brian's (documented limitation, ADR-001).
- **Evidence:** `gh api .../branches/main/protection` output;
  issue #7 closed.
- **Recommendation:** closed; monitor via R-09 for check pipeline.

### R-04 — Scope creep

- **Mitigation exists:** yes — branch policy, PR template scope
  section, stop-and-ask rule.
- **Mitigation tested:** no — only exercised under real PR review.
- **Residual risk:** Medium.
- **Recommendation:** keep open; enforced at each PR review.

### R-05 — AI governance violations

- **Mitigation exists:** yes — AI_READINESS.md, AI_SAFETY_TEST_PLAN
  (AI-01…07), FR-07, feature-flag design.
- **Mitigation tested:** no — no AI code exists yet; tests are
  planned, not executed.
- **Residual risk:** Medium until M05+ implementation and AI-safety
  test execution.
- **Recommendation:** keep open; mandatory AI-safety tests gate any
  enablement PR.

### R-06 — Spreadsheet format uncertainty — PARTIAL

- **Mitigation exists:** partially — formats now mandated
  (XLSX+ODS, PR-04/PR-17); templates required (PR-18).
- **Mitigation tested:** no — no importer exists.
- **Residual risk:** Medium — column layouts and template specs
  still undefined (issue #4).
- **Recommendation:** keep open until format spec approved.

### R-07 — Immutability vs data-retention conflict

- **Mitigation exists:** partially — ADR-003 documents immutability;
  no retention policy yet.
- **Mitigation tested:** n/a.
- **Residual risk:** Medium — legal/privacy conflict unresolved.
- **Recommendation:** keep open; requires Brian ruling before M06.

### R-08 — Project board unavailable — CLOSED

- **Mitigation verified:** yes — Project #4 created via API,
  7 issues added, Status options set to required workflow statuses,
  item statuses verified.
- **Evidence:** `gh project item-list` output 2026-12-30.
- **Recommendation:** closed.

### R-09 — GitHub Actions incident (external dependency)

- **Status:** OPEN — classified as **external dependency**, not a
  project defect. GitHub status page reports Actions
  `degraded_performance` since ~2026-12-30T20:05Z.
- **Impact:** required `validate` check cannot report; PR #8 merge
  blocked by protection (correctly — checks must not be bypassed).
- **Evidence:** three queued runs; githubstatus.com.
- **Recommendation:** keep open; re-check incident status before
  each PR; do NOT rerun queued jobs without cause; do NOT weaken
  required checks. Local D1/D2/D3 evidence stands but does not
  substitute for CI.

### R-10 — Incorrect signatory permission — CLOSED (DEVIN-005)

- **Defect:** PERMISSIONS.md previously allowed only U01 to sign
  ownership transfers, contradicting role-independent signatory
  authority (PR-24).
- **Correction:** U04 Contributor (and any persona) may sign when
  explicitly designated; undesignated signing and self-approval
  prohibited; timestamped, attributed sign-offs.
- **Evidence:** updated REQUIREMENTS.md FR-04.6–04.9,
  PERMISSIONS.md signatory model, GLOSSARY.md terms,
  USER_PERSONAS.md U04, TEST_CASES.md SIGN-01…08,
  TRACEABILITY.md mappings.
- **Residual risk:** Low — rules are documented; enforcement is
  app-level (M06) and untested until then.

### R-11 — Missing SME definitions — CLOSED (DEVIN-005)

- **Correction:** SME_PERSONAS.md now defines 16 senior SMEs
  (15+ yrs each): P01–P11 product/technical, V01–V05 independent
  validation, each with expertise, responsibilities, review
  criteria, risks, acceptance criteria, evidence, milestones.
- **Evidence:** docs/personas/SME_PERSONAS.md.
- **Residual risk:** Low — personas are documented; actual SME
  participation still requires Brian designation.

### R-12 — Traceability inconsistencies — OPEN (monitoring)

- **Review result (DEVIN-005 Task 3):** PR-01…PR-25 all traced;
  no duplicate identifiers found; PR-22 confirmed as refinement
  of PR-10 (documented); no ACC-* standalone IDs exist — ACCs
  attach via test cases/UAT/SME personas (documented in
  TRACEABILITY.md); all docs carry correct DRAFT/PROPOSED status.
- **Residual risk:** Low-Medium — new requirements must keep
  traceability updated; D3 validator enforces mechanically.
- **Recommendation:** keep open as standing monitoring item;
  close at M07 if no inconsistencies found in final review.

### R-13 — ODS library compatibility/licensing — MITIGATED (DEVIN-006)

- **Finding (corrected):** odfpy is dual-licensed GPL-2.0+ OR
  Apache-2.0 (verified upstream README); **Apache-2.0 elected** —
  no GPL exposure. ezodf is MIT per LICENSE.txt but unmaintained
  since 2015 — rejected on maintenance grounds, not license.
- **Evidence:** docs/decisions/ADR-006-ods-library.md;
  github.com/eea/odfpy README "REDISTRIBUTION LICENSE";
  github.com/T0ha/ezodf LICENSE.txt.
- **Residual risk:** Low-Medium — odfpy low maintenance activity;
  ODF 1.3 unsupported; round-trip tests mandatory in M03; odfdo
  remains documented fallback.
- **Recommendation:** monitor through M03; dependency acceptance
  final only after round-trip evidence.

### R-16 — Frontend UI quality/performance unmeasured — OPEN (DEVIN-012)

- **Finding:** DEVIN-012 Cycle 1 delivers a scaffold-only frontend
  (React+TS+Vite, design tokens, API client, matrix list shell).
  No RACI grid UI exists; UI-only tests are NOT YET TESTABLE.
- **P12 addendum:** measurable UI quality checks defined (visual
  regression, cross-browser/responsive, interaction E2E, Core Web
  Vitals LCP/INP/CLS) but thresholds/environments remain OPEN.
- **Mitigation:** honest NOT-YET-TESTABLE marking; gates scheduled
  M04 (implementation) and M07 (measured performance + usability);
  scaffold build verified via containerized Node toolchain.
- **Residual risk:** Medium — deferred measurement could surface
  late; thresholds need Brian approval before M07.
- **Recommendation:** define UI thresholds at M04 planning; keep
  R-16 open until M07 evidence exists.

### R-17 — Test-teardown trigger bypass via owner role — MITIGATED (DEVIN-012 addendum + final corrections)

- **Finding:** `tests/conftest.py` cleanup disables immutability
  triggers via `session_replication_role='replica'` as
  `raci_owner` (docker dev superuser) to delete fixture rows.
- **Evidence:** `raci_app` SET replica → DENIED (verified +
  automated test `test_app_role_cannot_bypass_immutability`);
  `_assert_disposable_owner_db` now requires explicit marker
  `RACI_DISPOSABLE_TEST_DB=1` AND local host AND dev/test DB name
  (5 negative tests in `test_cleanup_guard.py` all pass);
  triggers not weakened; cleanup gated behind `RUN_DB_TESTS=1`.
- **Residual risk:** Low — bypass is test-harness-only and
  double-guarded; revisit with per-test schema provisioning at M06+.
- **Recommendation:** keep guard; never reuse owner credentials
  outside disposable local dev/test databases.

### R-18 — Non-required pytest CI

- **Mitigation exists:** yes — workflow runs on every PR/push to
  main (non-blocking); validate remains required; G9 gates
  promotion to ≥M03 with Brian approval.
- **Mitigation tested:** 4/4 green executions (runs 52901308319,
  52901324636, 52901433385, 52906386847); timeout-minutes +
  concurrency added C4.
- **Residual risk:** Medium — a red pytest run does not block
  merge while non-required; regressions could land if reviewers
  ignore the check.
- **Evidence:** .github/workflows/backend-tests.yml,
  TEST_EVIDENCE.md DEVIN-015.
- **Recommendation:** keep MONITORING; revisit at M03 planning.

### R-19 — Migration 0004 downgrade limitation

- **Mitigation exists:** yes — documented loud-failure semantics;
  downgrade only intended for pre-Cycle-4 data.
- **Tested:** downgrade -1 + upgrade head verified on disposable
  dev DB (no multi-scope rows present).
- **Residual risk:** Low — operational surprise only if rollback
  attempted after multi-scope grants exist; correct behavior is
  refusal, not data loss.
- **Evidence:** alembic/versions/0004_multi_scope_roles.py,
  DATA_MODEL_M02.md implementation note.
- **Recommendation:** keep MITIGATED; no action.

### R-20 — Public repository has no LICENSE

- **Mitigation exists:** partial — issue filed for Brian's legal
  decision; repository is public so default copyright applies
  (all rights reserved) until a license is chosen.
- **Mitigation tested:** n/a — policy/legal decision, not code.
- **Residual risk:** Medium — contributors/reusers lack clear
  terms; may deter adoption or create license ambiguity. Devin
  must not select a license unilaterally.
- **Evidence:** repo root listing (no LICENSE file), DEVIN-016
  inventory §8, GitHub issue (see ISSUE_LOG).
- **Recommendation:** Brian selects license (e.g., MIT/Apache-2.0
  common for open source) before public launch/M07.

### R-21 — Documentation drift

- **Mitigation exists:** yes — AGILE_DOCUMENTATION_INVENTORY.md
  (DEVIN-016) is the authoritative existence/classification
  record; GOVERNANCE_PRD FR-06 mandates same-PR doc sync;
  CONTROL_LOG tracks every change.
- **Mitigation tested:** partially — drift detected in this very
  audit (ROADMAP showed M01 "In Progress"/M02 "Not Started"
  while MILESTONES.md recorded M01 CLOSED and M02 cycles merged;
  ADR-005 listed as awaiting approval though approved).
  Corrected in DEVIN-016.
- **Residual risk:** Medium — drift recurs without enforcement;
  validators check structure/links, not semantic freshness.
- **Evidence:** ROADMAP.md diff in DEVIN-016 PR; inventory §12.
- **Recommendation:** MONITORING — review inventory at each
  milestone gate; consider automating status sync later.

### R-18 update note (DEVIN-019)

D-04 promotion APPROVED by Brian but effective state unchanged
(gh token 404 on protection API). Residual risk persists until
Brian applies the supplied UI/CLI steps — now a concrete
manual action, not an open decision. Verify via
`gh api .../protection --jq '.required_status_checks.contexts'`
expecting `["validate","pytest"]`.

### Note (DEVIN-020 corrections)

No new risks. Inventory-count error (30 vs actual 33) corrected;
it was a documentation tally defect, not a coverage gap — all
33 issues were individually evaluated. Considered-and-rejected
as a `Defect` label: no product defect; tracked via CTRL-026.

### Note (DEVIN-021)

R-18 unchanged: pytest promotion approved but not applied —
now tracked as dedicated issue #53 (Brian admin action). No
new risks; ratification packets reduce the doc-approval
backlog risk by making every remaining M02 doc decision
explicit and evidence-linked.

### Note (DEVIN-022)

Doc-ratification backlog risk substantially reduced — all 16
dispositions applied with evidence links. **R-18 UPDATE:**
pytest promotion VERIFIED APPLIED 2026-12-31 —
contexts=[validate,pytest] on main; merge-gate risk resolved
(promotion was the mitigation; #53 tracks closure). No new risks.

### Note (DEVIN-023)

**R-18 CLOSED** — pytest promotion verified required on main
(["validate","pytest"]); #53 closed with evidence. M02 closure
reduces documentation-drift risk; remaining risks are the
standing open decisions (#51/#52/#36/#37, D-05/06/07) — all
tracked, none hidden.

### Note (DEVIN-024)

R-22 added: M03 planning risks now explicitly registered.
Requirement-level risk IDs R-M03-01..18 live in
M03_REQUIREMENTS.md and map to test IDs in M03_TEST_MATRIX.md.
No new OPEN product risks; all M03 risks are PROPOSED pending
Brian authorization (B-01..B-06 decisions).

### Note (DEVIN-024 WP0)

M02 post-closure reconciliation found no orphaned requirements,
no unsupported closures, no deferred-as-complete claims. Residual
risk unchanged: open decisions (#51/#52/#36/#37, D-05/06/07,
B-01..B-06) remain the only M03 gates. Cosmetic Project #4 status
staleness on closed items flagged (BI-1) — no risk impact.

### Note (DEVIN-024 final corrections)

R-13 context reaffirmed: ezodf is MIT (not GPL) — rejected on
maintenance; odfpy dual-licensed, Apache-2.0 elected. B-02
remains CONDITIONAL pending compatibility/security/license
review + round-trip tests; no dependency installed. B-05 keeps
REQ-22 production imports fail-closed on #51. No new risks;
all M03 risks remain PROPOSED/CONDITIONAL pending evidence.

### Note (DEVIN-024 persona/roadmap addendum)

No new risks. Review confirmed critical path = decisions, not
code: B-02 dep, B-05/#51, B-06, D-05/06/07, #36, P02 split. Person/
role resolution semantics (P05) and loss-manifest rubric (V02)
were real planning gaps — now drafted, pending ratification.

### Note (DEVIN-025)

M03a introduces first application code for spreadsheet parsing.
New risks mitigated in-code: decompression/entity/macro/path/
resource guards + ephemeral staging; documented in
M03A_THREAT_MODEL.md. Residual: stdlib ODS parser limitations
(nested tables) — production parser decision remains B-02;
provisional limits await B-06. No new OPEN risks beyond tracked
items.
