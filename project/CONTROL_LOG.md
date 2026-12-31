# Project control and approval log
Version: 1.2 | Owner: Brian Bauer | Maintainer: Devin | Status: proposed

## Authority and change control
- Brian alone approves scope changes, milestone closure, and merges. Devin may propose and implement approved changes on branches and PRs, never merge.
- `PROPOSED` is not approval. Record `APPROVED` only with a direct Brian decision reference. Keep historical rows append-only; supersede rather than erase.
- Each cycle: update diagrams, persona register, issue log, risk register, traceability, test evidence, and this log in the same PR where impacted.
- Each decision must include requirement, risk, affected artifact versions, PR/commit, validation and approval evidence.

| Control ID | Change / decision | Status | Requested by | Approved by / evidence | Affected artifacts | PR / commit | Date UTC | Verification / notes |
|---|---|---|---|---|---|---|---|---|
| CTRL-001 | `/drafts` contract: retain matrix-scoped live draft; defer first-class `/drafts/{did}` resources to M04 evaluation | PENDING BRIAN RATIFICATION — recommendation recorded in DECISION_LOG M02-IMPL-4 and API_CONTRACTS; no written Brian approval found in repo record | Devin (recommendation) | None on record — earlier draft claimed conversational approval; corrected to pending per "never fabricate approval" rule | API_CONTRACTS, DECISION_LOG | PR #29 (merged 98866b4) | 2026-12-31 | No contract change made; safe either way |
| CTRL-002 | Add versioned architecture diagrams, persona review register, and control log | IMPLEMENTED — awaiting Brian review via PR | Brian (DEVIN-015 addendum) | Brian's written addendum request (DEVIN-015 Architecture/Personas/Control addendum, 2026-12-31) | docs/architecture/diagrams/*, docs/personas/PERSONA_REVIEW_REGISTER.md, project/CONTROL_LOG.md | PR #34 | 2026-12-31 | Docs marked proposed/pending; no approval claimed |
| CTRL-003 | Labels `Defect`, `enhancement`, `MVP`, `document`; maintain issue/risk registers and Project #4 | IMPLEMENTED — awaiting Brian review | Brian (DEVIN-015 addendum) | Brian's written addendum request; verified via `gh label list` + `gh issue list` + `gh project item-list` | Project #4, ISSUE_LOG, RISK_REGISTER, GitHub labels | PR #34 (repo state, no code) | 2026-12-31 | See TEST_EVIDENCE DEVIN-015 governance section |
| CTRL-004 | Cycle-4 implementation scope: multi-scope grants (A2), denial auditing, U04 draft-edit, /me + prefs, TS types, CI reliability, closure-readiness | IMPLEMENTED — awaiting Brian review/merge | Brian (DEVIN-015) | Brian's written DEVIN-015 authorization + addenda | backend/*, frontend/src/api/openapi-types.ts, scripts/, docs/, project/ | PR #34, commit 54049a0+ | 2026-12-31 | 75/75 tests; D1/D2/D3 + negatives PASS |

| CTRL-005 | Brian final approval of DEVIN-015 Cycle 4 decisions (implementation, diagrams, persona register, control log, labels/governance, matrix-scoped live drafts for MVP, /drafts/{id} deferral to M04, closure-readiness audit prep) | APPROVED | Brian | Brian's written "DEVIN-015 Final Approval and Governance Instructions" (2026-12-31) — supersedes CTRL-001 pending status | DECISION_LOG, API_CONTRACTS, TRACEABILITY, PERSONA_REVIEW_REGISTER | PR #34 | 2026-12-31 | M02 NOT closed; M03–M07 not started |
| CTRL-006 | Mandatory change-logging + test-plan governance sync (this update) | IMPLEMENTED — awaiting Brian review | Brian (final-approval instructions §2–§5) | Brian's written instructions | CONTROL_LOG, TEST_PLAN, TEST_CASES, TEST_EVIDENCE | PR #34 | 2026-12-31 | Superseding entries used; history preserved |
| CTRL-007 | Publish Governance PRD v1.0 (docx + Markdown companion) per DEVIN-016 | APPROVED — published under Brian's written DEVIN-016 instructions | Brian (DEVIN-016) | Brian's written DEVIN-016 tasking + PMBOK/Agile addendum (2026-12-31) | docs/requirements/Open_RACI_Manager_Governance_PRD.docx, GOVERNANCE_PRD.md | DEVIN-016 PR | 2026-12-31 | FR-01..09/NFR-01..04/AC-01..06 parity with source docx |
| CTRL-008 | Create missing governance artifacts: PRODUCT_GOAL, DEFINITION_OF_DONE, SECURITY.md, CODEOWNERS | PROPOSED — awaiting Brian review via PR | Devin (DEVIN-016 inventory gap-fill) | Pending — artifacts marked PROPOSED | docs/requirements/PRODUCT_GOAL.md, docs/governance/DEFINITION_OF_DONE.md, SECURITY.md, CODEOWNERS | DEVIN-016 PR | 2026-12-31 | All carry version/status/owner headers; metrics marked OPEN |
| CTRL-009 | Agile documentation inventory + PMI/Agile alignment matrix + ROADMAP status sync + 21-persona doc review | PROPOSED — awaiting Brian review via PR | Devin (DEVIN-016 + PMBOK addendum) | Pending | docs/governance/AGILE_DOCUMENTATION_INVENTORY.md, PMI_AGILE_ALIGNMENT_MATRIX.md, roadmap/ROADMAP.md, README.md, project/RISK_REGISTER.md | DEVIN-016 PR | 2026-12-31 | Doc review: 10 PASS / 11 CONDITIONAL / 0 FAIL — conditions map to tracked issues/decisions |
| CTRL-010 | Persona coverage gap analysis: X01–X04 evaluated; recommend ADD X02 (privacy/data lifecycle) only → proposed panel 22; X01/X04 MERGE, X03 DEFER | APPROVED — Brian's DEVIN-017 written decisions (2026-12-31): X02 activated as 22nd persona; X01→P04, X04→P05 merges; X03 deferred | Brian (DEVIN-016 persona expansion addendum → DEVIN-017 approval) | Brian's written DEVIN-017 post-merge handoff instructions, decisions 2–3 | docs/personas/PERSONA_COVERAGE_GAP_ANALYSIS.md, SME_PERSONAS.md, PERSONA_REVIEW_REGISTER.md, PERSONA_COVERAGE_MATRIX.* | PR #44 (merged 0558c9d) + DEVIN-017 PR | 2026-12-31 | Panel now 22 active; historical 21 verdicts preserved; X02 starts NOT YET REVIEWED |
| CTRL-011 | Brian approval of DEVIN-016 governance baseline: Governance PRD v1.0, DEFINITION_OF_DONE, SECURITY.md, CODEOWNERS, PMI/Agile alignment matrix | APPROVED — as initial governance baseline | Brian (DEVIN-017 decision 1) | Brian's written DEVIN-017 instructions decision 1; PR #44 merged 0558c9d | PRODUCT_GOAL.md (structure only — metrics remain OPEN), DEFINITION_OF_DONE.md, SECURITY.md, CODEOWNERS, PMI_AGILE_ALIGNMENT_MATRIX.md | PR #44 merge 0558c9d + DEVIN-017 PR | 2026-12-31 | No false compliance claims; open decisions preserved |
| CTRL-012 | Milestone-gated agile delivery approved (no formal Scrum sprints); finance/budget N/A absent funded resources | APPROVED | Brian (DEVIN-017 decision 4) | Brian's written DEVIN-017 instructions decision 4 | PMI_AGILE_ALIGNMENT_MATRIX.md, ROADMAP.md | DEVIN-017 PR | 2026-12-31 | No invented cost estimates |
| CTRL-013 | PERSONA_COVERAGE_MATRIX.xlsx + Markdown companion + parity test (`scripts/check_persona_matrix_parity.py`) | IMPLEMENTED — awaiting Brian review | Devin (DEVIN-017 task B + preamble addendum) | n/a (execution of approved task) | docs/personas/PERSONA_COVERAGE_MATRIX.xlsx, .md, scripts/check_persona_matrix_parity.py | DEVIN-017 PR | 2026-12-31 | Parity PASS; panel rules enforced (22 active, X02 active, X01/X03/X04 not active) |
| CTRL-014 | Permanent preamble + post-execution template update in DEVIN_INSTRUCTIONS.md | IMPLEMENTED — awaiting Brian review | Devin (DEVIN-017 task C + preamble addendum) | Template change flagged for Brian review per addendum | docs/governance/DEVIN_INSTRUCTIONS.md | DEVIN-017 PR | 2026-12-31 | Six-point preamble + 10-point post-report added; persona count updated to 22 |
| CTRL-015 | M02 closure-readiness audit (read-only) | IMPLEMENTED — awaiting Brian review | Devin (DEVIN-017 task E) | n/a | docs/testing/M02_CLOSURE_READINESS_AUDIT.md | DEVIN-017 PR | 2026-12-31 | Verdict CONDITIONAL GO — blockers are Brian decisions, not code |
| CTRL-016 | DEVIN-018 WP-A: pytest CI promotion readiness audit + proposal (12/12 green evidence) | PROPOSED — Brian decision D-04; protection NOT changed | Devin (DEVIN-018 WP-A) | Pending — proposal only, no branch-protection edit | docs/governance/CI_GATING_PROPOSAL.md | DEVIN-018 PR | 2026-12-31 | validate stays required; rollback documented |
| CTRL-017 | DEVIN-018 WP-B: privacy/retention decision packet (10 data classes, Option A recommended) | PROPOSED — Brian decision D-02; no durations set | Devin+X02 (DEVIN-018 WP-B) | Pending — packet only | docs/governance/PRIVACY_RETENTION_PACKET.md | DEVIN-018 PR | 2026-12-31 | R-07 stays OPEN; PRIV-01..04 NOT YET TESTABLE |
| CTRL-018 | DEVIN-018 WP-C: >90d signatory-grant approver-roster decision packet | PROPOSED — Brian decision D-03; fail-closed preserved | Devin (DEVIN-018 WP-C) | Pending — packet only; no approver created | docs/governance/SIGNATORY_GRANT_DECISION_PACKET.md | DEVIN-018 PR | 2026-12-31 | GRANT-01..03 fail-closed tests still green |
| CTRL-019 | DEVIN-018 WP-D: decision ledger, retro template, metric candidates, M02 audit v0.2, 22-persona governance review | IMPLEMENTED — awaiting Brian review | Devin (DEVIN-018 WP-D) | Pending — templates PROPOSED | docs/governance/{DECISION_LEDGER,RETROSPECTIVE_TEMPLATE}.md, PRODUCT_GOAL.md, M02_CLOSURE_READINESS_AUDIT.md v0.2, DEVIN-018_GOVERNANCE_REVIEW.md | DEVIN-018 PR | 2026-12-31 | 22-persona tally 9 PASS/13 CONDITIONAL/0 FAIL; M02 verdict CONDITIONAL GO |
| CTRL-020 | Brian approvals: D-02 retention Option A direction; D-03 approver-roster Option B direction; D-15 M02 closure DEFERRED; DEVIN-018 conditional acceptance + PR #48 merge | APPROVED (directions) — specifics remain OPEN | Brian (DEVIN-019 instructions) | Brian's written DEVIN-019 instructions WP1 | DECISION_LEDGER D-02/D-03/D-15, PRIVACY_RETENTION_PACKET, SIGNATORY_GRANT_DECISION_PACKET, M02_CLOSURE_READINESS_AUDIT | PR #48 merge c431da6 + DEVIN-019 PR | 2026-12-31 | Durations/names/legal specifics still pending; fail-closed preserved |
| CTRL-021 | D-04 APPROVED: promote `pytest` to required check retaining `validate` — application BLOCKED by token permissions (404); Brian-facing steps supplied | APPROVED — effective state UNCHANGED pending Brian application | Brian (DEVIN-019 WP1) | Brian's written approval; gh api PUT returned 404 (insufficient scope) | CI_GATING_PROPOSAL.md (steps+rollback), branch protection verified validate-only | n/a (no repo change) | 2026-12-31 | Effective state recorded: contexts=[validate], strict=false, enforce_admins=true |
| CTRL-022 | DEVIN-019 issue-by-issue documentation coverage (30 open issues) + audit v0.3 + 22-persona review | IMPLEMENTED — awaiting Brian review | Devin (DEVIN-019 WP2–WP4) | n/a | docs/governance/ISSUE_DOCUMENTATION_COVERAGE.md, M02_CLOSURE_READINESS_AUDIT v0.3, DEVIN-019 persona review | DEVIN-019 PR | 2026-12-31 | No issue closed; overlaps reconciled (#43/#45, #19/#5, #22/#37, #4/#16) |
| CTRL-023 | DEVIN-020 WP1: issue closure recommendations (30 issues) + all-issue acceptance review addendum | IMPLEMENTED — awaiting Brian review; 4 issues moved to Brian Review status, none closed | Devin (DEVIN-020 WP1 + addendum) | Brian's written DEVIN-020 instructions (review/recommend only — no closure authority) | docs/governance/ISSUE_CLOSURE_RECOMMENDATIONS.md, ALL_ISSUE_ACCEPTANCE_REVIEW.md, Project #4 statuses | DEVIN-020 PR | 2026-12-31 | #35/#43/#45/#22 → Brian Review w/ comments; all others verified unchanged |
| CTRL-024 | DEVIN-020 WP2: D-04 re-verified — pytest promotion still NOT APPLIED (gh api PUT → 404 again); effective state unchanged | APPROVED — effective state UNCHANGED; Brian-facing steps reconfirmed | Brian (D-04 standing approval) | Brian's DEVIN-019 approval; gh api re-attempt 2026-12-31 → 404 | CI_GATING_PROPOSAL.md, branch protection state | n/a | 2026-12-31 | contexts=["validate"] only; CI run contexts on b25eae4: validate+pytest both success |
| CTRL-025 | DEVIN-020 WP3/WP4: M02 final acceptance packet + 22-persona review | IMPLEMENTED — awaiting Brian review | Devin (DEVIN-020 WP3/WP4) | n/a | docs/governance/M02_ACCEPTANCE_PACKET.md, docs/personas/DEVIN-020_GOVERNANCE_REVIEW.md | DEVIN-020 PR | 2026-12-31 | Verdict CONDITIONAL GO; M02 NOT closed; retention values + roster names remain unapproved |
| CTRL-026 | DEVIN-020 final corrections (Brian-approved): authoritative 33-issue inventory, disposition recount, #42 classification, #22 scope-limited CLOSE, #47 SPLIT rationale | IMPLEMENTED — corrections applied to PR #50 | Brian (final-corrections instruction) | Brian's written DEVIN-020 Final Corrections doc (2026-12-31) | ISSUE_CLOSURE_RECOMMENDATIONS.md, ALL_ISSUE_ACCEPTANCE_REVIEW.md, ISSUE_DOCUMENTATION_COVERAGE.md v0.2, M02_ACCEPTANCE_PACKET.md v0.2, audit v0.3 G13 | PR #50 | 2026-12-31 | Corrected tally: CLOSE 4 / SPLIT 1 / KEEP OPEN 12 / DEFER 16 = 33; no status changes; #35/#43/#45/#22 remain Brian Review |
| CTRL-027 | Brian closed #22/#35/#43/#45 after PR #50 merge (verified CLOSED 17:28–17:29Z) | APPROVED — closures executed by Brian | Brian | gh issue view verification 2026-12-31 | GitHub issue states, Project #4 | PR #50 merge e7266a9 | 2026-12-31 | Baseline for DEVIN-021 verified independently |
| CTRL-028 | DEVIN-021 WP1: M02 document ratification packets (16 issues) + #42 retro v0.2 proposal | IMPLEMENTED — awaiting Brian rulings | Devin (DEVIN-021 WP1) | n/a — recommendations only; headers unchanged | docs/governance/M02_DOCUMENT_RATIFICATION_PACKETS.md | DEVIN-021 PR | 2026-12-31 | 5 ACCEPT-AS-WRITTEN / 6 ACCEPT-WITH-CORRECTION / 5 DEFER; no self-approval |
| CTRL-029 | DEVIN-021 WP2: #47 split — residuals → issues #51 (D-02), #52 (D-03), #53 (D-04); #47 stays OPEN | IMPLEMENTED — awaiting Brian | Devin (DEVIN-021 WP2) | n/a — proposal + tracking issues; no closure | issues #51/#52/#53, #47 comment, DECISION_LEDGER refs | DEVIN-021 PR | 2026-12-31 | #47 not closed; policy work not falsely closed |
| CTRL-030 | DEVIN-021 WP3: required-CI verification — pytest STILL not required (contexts=[validate]); BLOCKED gate documented | VERIFIED — BLOCKED pending Brian | Devin (DEVIN-021 WP3) | n/a | CI_GATING_PROPOSAL.md, branch protection state | n/a | 2026-12-31 | Third verification; #53 tracks Brian action |
| CTRL-031 | DEVIN-021 WP4/WP5: final M02 acceptance packet v0.3 + 22-persona review | IMPLEMENTED — awaiting Brian | Devin (DEVIN-021 WP4/WP5) | n/a | M02_ACCEPTANCE_PACKET.md v0.3, DEVIN-021_GOVERNANCE_REVIEW.md | DEVIN-021 PR | 2026-12-31 | CONDITIONAL GO; M02 NOT closed |
| CTRL-032 | PR #54 merged c80fe58; Brian approved all 16 ratification dispositions + #47 split (DEVIN-022) | APPROVED | Brian (DEVIN-022 instructions) | Brian's written DEVIN-022 approval + PR merge verification | baseline for DEVIN-022 | PR #54 merge c80fe58 | 2026-12-31 | Baseline verified independently |
| CTRL-033 | DEVIN-022 WP1: applied 16 ratification dispositions to document headers — 5 APPROVED as written, 6 APPROVED w/ corrections, 5 DEFERRED; retro template v0.2 | IMPLEMENTED — awaiting Brian | Devin (DEVIN-022 WP1) | Brian's DEVIN-022 disposition approvals | PERMISSIONS, ARCHITECTURE, MODULES, DATA_MODEL(+M02), AUTHZ_MODEL, OWNERSHIP_STATE_MACHINE, SCALABILITY, SECURITY_SCALABILITY, TESTING_ARCHITECTURE, AI_READINESS, SPREADSHEET_SPEC, API_CONTRACTS, UI_QUALITY_CHECKLIST, RETROSPECTIVE_TEMPLATE, ratification packets doc | DEVIN-022 PR | 2026-12-31 | Per-issue CLOSE recommendations issued; no issue closed |
| CTRL-034 | DEVIN-022 WP2: D-04 re-verified — pytest STILL not required (contexts=[validate], 4th check; PUT 404) | APPROVED — NOT APPLIED; BLOCKED gate | Devin (DEVIN-022 WP2) | n/a — permission blocker persists | CI_GATING_PROPOSAL.md, issue #53 | n/a | 2026-12-31 | Brian admin steps unchanged |
| CTRL-035 | DEVIN-022 WP3/WP4/WP5: #47 CLOSE recommendation, acceptance packet v0.4, 22-persona review | IMPLEMENTED — awaiting Brian | Devin | n/a | issue #47 comment, M02_ACCEPTANCE_PACKET v0.4, DEVIN-022_GOVERNANCE_REVIEW.md | DEVIN-022 PR | 2026-12-31 | CONDITIONAL GO; M02 NOT closed |
| CTRL-036 | D-04 VERIFIED APPLIED: main branch protection now requires validate + pytest | VERIFIED — gate satisfied | Brian (applied) / Devin (verified) | `gh api .../protection --jq '.required_status_checks.contexts'` → ["validate","pytest"] | DECISION_LEDGER D-04, M02_ACCEPTANCE_PACKET v0.4, issue #53 comment | PR #55 | 2026-12-31 | R-18 merge-gate risk substantially reduced; #53 closure recommended |
| CTRL-037 | DEVIN-022 final corrections: reconcile disposition groups + closure-candidate count in report-facing docs | IMPLEMENTED — awaiting Brian | Brian (final-verification instruction) | Brian's written corrections doc | STATUS, PERSONA_REVIEW_REGISTER, TEST_EVIDENCE, PR #55 body | PR #55 | 2026-12-31 | Groups confirmed 5/6/5=16 unique; closure candidates = 11 doc issues + #47 = 12 total; no decision changed |
| CTRL-038 | PR #55 merged 9f3e7ba; Brian approved closing 13 issues + formal M02 closure + M03 planning only (DEVIN-023) | APPROVED | Brian (DEVIN-023 instructions) | Brian's written DEVIN-023 authorization; merge verified | baseline for DEVIN-023 | PR #55 merge 9f3e7ba | 2026-12-31 | Prerequisites independently verified |
| CTRL-039 | DEVIN-023 WP1: 13 issues closed with per-issue acceptance comments (#3,10,11,12,13,14,15,18,19,23,42,47,53); deferred issues retargeted (#4/#16→M03, #17/#20→M05, #21→M04); Project #4 → Done | EXECUTED — Brian-authorized closures | Brian (DEVIN-023 WP1) | Per-issue evidence comments posted before each close | GitHub issue states, Project #4, milestone #2 | DEVIN-023 PR (docs) + GitHub mutations | 2026-12-31 | 13/13 closed, 0 exceptions; milestone #2 open_issues=0 |
| CTRL-040 | DEVIN-023 WP2: M02 formally CLOSED — milestone #2 state=closed (18 closed/0 open); RETRO-001 first retrospective; acceptance packet v0.5 | EXECUTED — Brian-authorized | Brian (DEVIN-023 WP2) | Written DEVIN-023 M02 closure authorization | milestone #2, project/RETROSPECTIVES.md, M02_ACCEPTANCE_PACKET v0.5 | DEVIN-023 PR | 2026-12-31 | Carry-forwards preserved: #51/#52/#36/#37 etc. |
| CTRL-041 | DEVIN-023 WP3/WP4/WP5: M03 planning packet (planning only) + 22-persona review + governance sync | IMPLEMENTED — awaiting Brian | Devin | n/a | docs/governance/M03_PLANNING_PACKET.md, DEVIN-023_GOVERNANCE_REVIEW.md, tracking docs | DEVIN-023 PR | 2026-12-31 | M03 NOT authorized for implementation; packet all-PROPOSED |
| CTRL-042 | DEVIN-024 WP1: M03 requirements spec — 29 unique IDs (M03-REQ-01..29), ACs, negatives, deps, risks, test map, persona owners, PROPOSED status | IMPLEMENTED — awaiting Brian | Devin (DEVIN-024 WP1) | Brian's written DEVIN-024 instructions (planning/review only) | docs/requirements/M03_REQUIREMENTS.md | DEVIN-024 PR | 2026-12-31 | 0 approved / 29 proposed; no implementation authorized |
| CTRL-043 | DEVIN-024 WP2/WP3: M03 architecture proposal (parser/serializer boundaries, canonical row model, staging, error taxonomy, audit contract, Mermaid diagrams) + test matrix (~120 PLANNED cases, D1/D2/D3) | IMPLEMENTED — awaiting Brian | Devin (DEVIN-024 WP2/WP3) | n/a | docs/architecture/M03_ARCHITECTURE.md, docs/testing/M03_TEST_MATRIX.md | DEVIN-024 PR | 2026-12-31 | ezodf license/maintenance risk flagged → B-02 recommends odfpy (Apache-2.0); 0 M03 tests executed |
| CTRL-044 | DEVIN-024 WP4/WP5: 22-persona M03-planning review (8P/14C/0F) + issue/Project #4 sync comments (#4/#16/#17) + governance doc sync | IMPLEMENTED — awaiting Brian | Devin (DEVIN-024 WP4/WP5) | n/a | DEVIN-024_GOVERNANCE_REVIEW.md, issue comments, tracking docs | DEVIN-024 PR | 2026-12-31 | No issue closed; no implementation; CONDITIONALs map to B-01..B-06 + #51/#36/#37 |
| CTRL-045 | DEVIN-024 WP0 addendum: M02 post-closure reconciliation — full inventory (40 issues), per-item dispositions (VC19/CF14/DP5 open=19), carryforward register, Project #4 hygiene flags, issue-level persona consensus | IMPLEMENTED — awaiting Brian | Devin (Brian-approved addendum) | Brian's written addendum (mandatory WP0) | docs/governance/M02_POST_CLOSURE_RECONCILIATION.md, tracking docs | DEVIN-024 PR #57 | 2026-12-31 | 0 closures; 0 milestone mutations; 3 cosmetic BI flags for Brian; M02 stays CLOSED |

## Required new entry fields
Control ID; change rationale; old/new version; impacted requirements; affected personas and verdicts; issue and risk IDs; security/privacy/accessibility effect; test evidence; proposed by; Brian decision with date and link; PR; merge SHA; effective status.

## Versioning convention
Use Git history as authoritative version control. Increment document version in heading on substantive change; add a dated change row and link to PR. Never alter a recorded Brian approval without a superseding entry.

## Detailed entries (full field set — CTRL-005 onward)

### CTRL-005 — Brian final approval of DEVIN-015 decisions

- **Date/time UTC:** 2026-12-31
- **Description/reason:** Brian approved DEVIN-015 Cycle 4
  implementation and all governance addenda, including
  matrix-scoped live drafts for MVP and deferral of dedicated
  `/drafts/{id}` resources to M04 evaluation; approved preparing
  the M02 closure-readiness audit.
- **Requirement IDs:** PR-24 (drafts/permissions), FR-06
  (authorization), NFR-03 (contracts) — per TRACEABILITY.
- **GitHub issue/PR:** issues #11/#12/#14/#15/#18/#23 (M02, In
  Progress); PR #34.
- **Files/components:** DECISION_LOG.md (M02-IMPL-4 ratified via
  M02-IMPL-6), API_CONTRACTS.md, TRACEABILITY.md,
  PERSONA_REVIEW_REGISTER.md, STATUS.md, ISSUE_LOG.md,
  CONTROL_LOG.md (this entry).
- **Previous/new behavior:** `/drafts` recommendation was
  PENDING → now APPROVED (retain live draft; defer first-class
  drafts to M04). Governance docs were proposed/pending →
  approved as baseline pending PR merge.
- **Risk/security impact:** none negative; approval reduces
  decision-latency risk; no invariant changed.
- **Affected personas:** all 21 — verdicts unchanged (register
  records approval reference, not re-review).
- **Tests added/modified:** none this entry (approvals are
  governance); Cycle-4 tests recorded under CTRL-004/TEST_PLAN.
- **Test results:** 75/75 PASS; D1/D2/D3 + negatives PASS;
  CI validate+pytest PASS on PR #34.
- **Devin recommendation:** proceed to Brian's manual merge
  review of PR #34; keep M02 open pending closure audit.
- **Brian approval status/evidence:** APPROVED — written
  instruction "DEVIN-015 Final Approval and Governance
  Instructions" received 2026-12-31 in Devin session.
- **Commit SHA:** this commit (PR #34 head).
- **Final disposition:** APPROVED — effective on merge of PR #34.

### CTRL-006 — Mandatory logging/test-plan sync

- **Date/time UTC:** 2026-12-31
- **Description/reason:** implement Brian's mandatory change-
  logging (§2), test-plan update (§3), minimum testing (§4),
  document synchronization (§5), approval control (§6) rules.
- **Requirement IDs:** governance (PR-14 traceability,
  MILESTONE_COMPLETION_POLICY).
- **GitHub issue/PR:** PR #34.
- **Files/components:** project/CONTROL_LOG.md (this file),
  docs/testing/TEST_PLAN.md (Cycle-4 execution record),
  docs/testing/TEST_CASES.md (GRANT/DENY/DRAFT/ME IDs),
  docs/testing/TEST_EVIDENCE.md.
- **Previous/new behavior:** control log had summary rows only
  → now carries full-field detailed entries; test plan gains an
  execution record linking Cycle-4 tests to requirements and
  control IDs.
- **Risk/security impact:** improves auditability; none negative.
- **Affected personas:** V01/V05 (evidence/acceptance) primarily.
- **Tests added/modified:** TEST_CASES.md +9 IDs (GRANT-01..03,
  DENY-01, DRAFT-01..03, ME-01..02); TEST_PLAN execution record.
- **Test results:** validators PASS post-change (see TEST_EVIDENCE).
- **Devin recommendation:** adopt this entry format for all
  future cycles.
- **Brian approval status/evidence:** rules authorized by Brian's
  written final-approval instructions §2–§6.
- **Commit SHA:** this commit (PR #34 head).
- **Final disposition:** IMPLEMENTED — effective immediately as
  working procedure; formal approval on PR #34 merge.

### CTRL-007 — Governance PRD v1.0 publication

- **Date/time UTC:** 2026-12-31
- **Description/reason:** publish Brian's Governance PRD
  (change control / test traceability) as repo artifacts per
  DEVIN-016; Markdown companion preserves FR-01..09,
  NFR-01..04, AC-01..06 IDs verbatim alongside authoritative
  .docx.
- **Requirement IDs:** governance (PR-14 traceability); PRD
  governs process, not product FRs — cross-referenced, not
  duplicated, vs REQUIREMENTS.md.
- **GitHub issue/PR:** DEVIN-016 tracking issue; DEVIN-016 PR.
- **Files/components:** docs/requirements/Open_RACI_Manager_
  Governance_PRD.docx, GOVERNANCE_PRD.md, README.md index.
- **Previous/new behavior:** PRD existed only as external docx →
  versioned repo artifacts with doc-control headers.
- **Risk/security impact:** positive — codifies approval-evidence
  and append-only control requirements; no invariant changed.
- **Affected personas:** all 21 (doc review in inventory §persona
  table); V01/V05 primary.
- **Tests added/modified:** none (documentation); D2/D3 link and
  ID validation apply.
- **Test results:** validators run post-change (TEST_EVIDENCE).
- **Devin recommendation:** ratify PRD v1.0 via PR merge.
- **Brian approval status/evidence:** APPROVED — Brian authored
  the PRD and issued DEVIN-016 instructions directing
  publication (2026-12-31).
- **Commit SHA:** this commit (DEVIN-016 PR head).
- **Final disposition:** PUBLISHED — effective on PR merge.

### CTRL-008 — Missing governance artifacts created

- **Date/time UTC:** 2026-12-31
- **Description/reason:** DEVIN-016 inventory found verified gaps;
  create PRODUCT_GOAL.md, DEFINITION_OF_DONE.md, SECURITY.md,
  CODEOWNERS — each PROPOSED pending Brian approval, with honest
  OPEN markers (metrics, license-adjacent decisions untouched).
- **Requirement IDs:** governance; supports GOV PRD FR-06/FR-09.
- **GitHub issue/PR:** DEVIN-016 PR; related deferred-decision
  issues filed for LICENSE/CoC/runbook.
- **Files/components:** docs/requirements/PRODUCT_GOAL.md,
  docs/governance/DEFINITION_OF_DONE.md, SECURITY.md, CODEOWNERS.
- **Previous/new behavior:** artifacts absent → present as v0.1
  PROPOSED with full document-control headers.
- **Risk/security impact:** SECURITY.md improves vuln-reporting
  posture; CODEOWNERS routes all review to Brian; no code change.
- **Affected personas:** all 21 (doc review); P11 CONDITIONAL on
  LICENSE absence (R-20).
- **Tests added/modified:** none; D1/D2 structural checks apply.
- **Test results:** validators PASS post-change.
- **Devin recommendation:** Brian ratify or amend v0.1 texts.
- **Brian approval status/evidence:** PENDING — no approval on
  record; marked PROPOSED, not APPROVED.
- **Commit SHA:** this commit (DEVIN-016 PR head).
- **Final disposition:** PROPOSED — awaiting Brian review.

### CTRL-009 — Documentation inventory, alignment matrix, drift fixes

- **Date/time UTC:** 2026-12-31
- **Description/reason:** DEVIN-016 + PMBOK/Agile addendum require
  evidence-based inventory (12 categories), PMI_AGILE_ALIGNMENT_
  MATRIX (10 domains), 21-persona doc review, and drift correction.
- **Requirement IDs:** GOV PRD FR-06/FR-09; NFR-03.
- **GitHub issue/PR:** DEVIN-016 PR; deferred-gap issues filed.
- **Files/components:** docs/governance/AGILE_DOCUMENTATION_
  INVENTORY.md, PMI_AGILE_ALIGNMENT_MATRIX.md, roadmap/ROADMAP.md
  (M01→Closed, M02→In Progress, ADR-005 resolved), README.md,
  project/RISK_REGISTER.md (R-20, R-21), PERSONA_REVIEW_REGISTER
  (doc-review change record), project/STATUS.md, ISSUE_LOG.md,
  docs/testing/TEST_EVIDENCE.md.
- **Previous/new behavior:** no authoritative inventory/matrix →
  created; ROADMAP stale statuses → synced to MILESTONES.md;
  risks R-20/R-21 registered.
- **Risk/security impact:** positive — drift risk R-21 now
  monitored; no invariant changed.
- **Affected personas:** all 21 — doc review 10 PASS / 11
  CONDITIONAL / 0 FAIL (see inventory §persona table).
- **Tests added/modified:** none (documentation); D1/D2/D3 +
  negative fixtures re-run.
- **Test results:** validators PASS; see TEST_EVIDENCE.
- **Devin recommendation:** approve matrix tailoring decisions
  (6 open items listed in matrix §tailoring decisions).
- **Brian approval status/evidence:** PENDING — artifacts marked
  PROPOSED; Brian ratification via PR review.
- **Commit SHA:** this commit (DEVIN-016 PR head).
- **Final disposition:** PROPOSED — awaiting Brian review.

### CTRL-010 — Persona coverage gap analysis (X01–X04)

- **Date/time UTC:** 2026-12-31
- **Description/reason:** DEVIN-016 persona-expansion addendum
  requires dedupe of four candidate perspectives against the
  authoritative 21-persona panel before any activation.
- **Requirement IDs:** GOV PRD FR-07 (21-persona maintenance —
  extended to "panel integrity" under this analysis).
- **GitHub issue/PR:** persona-expansion issue (filed this
  cycle); DEVIN-016 PR.
- **Files/components:** docs/personas/PERSONA_COVERAGE_GAP_
  ANALYSIS.md; PERSONA_REVIEW_REGISTER.md (change record only —
  no new column; panel not activated); README.md index.
- **Previous/new behavior:** no coverage analysis existed →
  evidence-based ADD/MERGE/DEFER record created; active panel
  unchanged at 21 pending Brian.
- **Risk/security impact:** identifies privacy/data-lifecycle
  coverage gap (X02) linked to open R-07; no invariant changed.
- **Affected personas:** panel-level — all 21 preserved; X02
  provisional definition drafted.
- **Tests added/modified:** none; D1/D2/D3 re-run; X-panel
  simulated reviews recorded (not UAT).
- **Test results:** validators PASS post-change.
- **Devin recommendation:** approve X02 activation (panel→22);
  confirm X01/X04 merges into P04/P05 criteria; confirm X03
  deferral to platform decision.
- **Brian approval status/evidence:** PENDING — Brian alone
  approves panel expansion and merges.
- **Commit SHA:** this commit (DEVIN-016 PR head).
- **Final disposition:** PROPOSED — awaiting Brian review.

### CTRL-011 — Brian approval of DEVIN-016 governance baseline

- **Date/time UTC:** 2026-12-31
- **Description/reason:** record Brian's written approval of the
  Governance PRD v1.0, DEFINITION_OF_DONE, SECURITY.md,
  CODEOWNERS and PMI/Agile alignment as the initial governance
  baseline, following PR #44 merge (0558c9d, 2026-12-31T05:47:22Z).
- **Requirement IDs:** GOV PRD FR-01..09; NFR-03.
- **GitHub issue/PR:** issue #35; PR #44 (merged) + DEVIN-017 PR.
- **Files/components:** docs/requirements/{GOVERNANCE_PRD.md,
  PRODUCT_GOAL.md}, docs/governance/{DEFINITION_OF_DONE.md,
  PMI_AGILE_ALIGNMENT_MATRIX.md}, SECURITY.md, CODEOWNERS —
  status headers updated PROPOSED→APPROVED where approved.
- **Previous/new behavior:** artifacts PROPOSED → APPROVED
  baseline. PRODUCT_GOAL structure approved; measurable success
  metrics remain OPEN (Brian decision 5). LICENSE (#36),
  approver roster, retention periods, UI thresholds, platform,
  retrospective format, threat-model timing remain OPEN.
- **Risk/security impact:** positive — governance baseline
  ratified; no invariant changed.
- **Affected personas:** all 22 — doc-level approval only.
- **Tests added/modified:** none.
- **Test results:** validators PASS (see TEST_EVIDENCE).
- **Devin recommendation:** treat listed artifacts as approved
  baseline; keep open decisions visible.
- **Brian approval status/evidence:** APPROVED — Brian's written
  DEVIN-017 post-merge handoff instructions, decision 1
  (2026-12-31).
- **Commit SHA:** DEVIN-017 PR head.
- **Final disposition:** APPROVED — effective on DEVIN-017 PR
  merge; PR #44 merge 0558c9d already on main.

### CTRL-012 — Persona panel expansion: X02 activated

- **Date/time UTC:** 2026-12-31
- **Description/reason:** record Brian's approval of X02 Privacy
  and Data Lifecycle Reviewer as the active 22nd persona, X01
  scope merged into P04, X04 into P05, X03 deferred pending
  platform decision; milestone-gated agile flow approved;
  finance/budget N/A.
- **Requirement IDs:** GOV PRD FR-07 (persona maintenance).
- **GitHub issue/PR:** issue #43 (resolved by this decision);
  DEVIN-017 PR.
- **Files/components:** docs/personas/SME_PERSONAS.md (X02
  definition), PERSONA_REVIEW_REGISTER.md v0.4,
  PERSONA_COVERAGE_MATRIX.xlsx/.md v0.2,
  PERSONA_COVERAGE_GAP_ANALYSIS.md v0.2, PERMISSIONS.md note,
  TRACEABILITY.md.
- **Previous/new behavior:** 21 active personas → 22 active
  (X02, verdict NOT YET REVIEWED); X01/X03/X04 candidate/archive.
- **Risk/security impact:** closes privacy/data-lifecycle
  review-lane gap; R-07 remains OPEN (retention durations).
- **Affected personas:** panel-level; X02 first gate M03.
- **Tests added/modified:** scripts/check_persona_matrix_parity.py
  (new); panel-rule checks inside it.
- **Test results:** PARITY PASS; D1/D2/D3 PASS; negatives DETECTED.
- **Devin recommendation:** none — decision recorded as given.
- **Brian approval status/evidence:** APPROVED — Brian's written
  DEVIN-017 instructions decisions 2–4 (2026-12-31).
- **Commit SHA:** DEVIN-017 PR head.
- **Final disposition:** APPROVED — effective on DEVIN-017 PR
  merge.

### CTRL-013/014/015 — Matrix, instructions template, M02 audit

- **Date/time UTC:** 2026-12-31
- **Description/reason:** DEVIN-017 tasks B/C/E executed:
  persona coverage matrix workbook+companion+parity test;
  permanent preamble/post-report template in
  DEVIN_INSTRUCTIONS.md; read-only M02 closure-readiness audit.
- **Requirement IDs:** GOV PRD FR-06/FR-07/FR-09.
- **GitHub issue/PR:** DEVIN-017 tracking issue; DEVIN-017 PR.
- **Files/components:** docs/personas/PERSONA_COVERAGE_MATRIX.*,
  scripts/check_persona_matrix_parity.py,
  docs/governance/DEVIN_INSTRUCTIONS.md,
  docs/testing/M02_CLOSURE_READINESS_AUDIT.md.
- **Previous/new behavior:** no matrix/parity test → created;
  instructions lacked bundled preamble → added (flagged for
  Brian review as template change); readiness matrix existed in
  M02_PLANNING_LEDGER → fresh audit doc produced.
- **Risk/security impact:** none negative; audit is read-only.
- **Affected personas:** all 22 (matrix/audit coverage).
- **Tests added/modified:** parity checker; D-category re-run.
- **Test results:** PARITY PASS; D1/D2/D3 PASS; negatives DETECTED.
- **Devin recommendation:** Brian review template change and
  audit verdict (CONDITIONAL GO).
- **Brian approval status/evidence:** PENDING — implementation
  of approved tasks; artifacts await PR review.
- **Commit SHA:** DEVIN-017 PR head.
- **Final disposition:** IMPLEMENTED — awaiting Brian review.

### CTRL-016..019 — DEVIN-018 work packages (summary detail)

- **Date/time UTC:** 2026-12-31
- **Description/reason:** Brian's DEVIN-018 authorization
  (after PR #46 merge 4edd29c verified) directed four targeted
  governance-resolution work packages plus 22-persona review.
- **Requirement IDs:** GOV PRD FR-06/FR-09; R-07, R-16, R-18,
  G8/G9 residuals; PRIV-01..04.
- **GitHub issue/PR:** DEVIN-018 tracking issue; DEVIN-018 PR.
- **Files/components:** docs/governance/CI_GATING_PROPOSAL.md,
  PRIVACY_RETENTION_PACKET.md, SIGNATORY_GRANT_DECISION_PACKET.md,
  DECISION_LEDGER.md, RETROSPECTIVE_TEMPLATE.md;
  docs/requirements/PRODUCT_GOAL.md (metric candidates);
  docs/testing/M02_CLOSURE_READINESS_AUDIT.md v0.2;
  docs/personas/DEVIN-018_GOVERNANCE_REVIEW.md;
  tracking docs (this file, DECISION_LOG, ISSUE_LOG,
  RISK_REGISTER, TRACEABILITY, STATUS, TEST_PLAN/CASES/EVIDENCE,
  PERSONA_REVIEW_REGISTER).
- **Previous/new behavior:** amorphous open blockers → concrete
  decision packets with options, evidence, recommendations;
  audit v0.1 → v0.2; decision ledger created; retro template +
  metric candidates drafted PROPOSED.
- **Risk/security impact:** none negative — proposals only;
  fail-closed behaviors preserved and re-verified.
- **Affected personas:** all 22 — simulated review recorded
  (9 PASS / 13 CONDITIONAL / 0 FAIL).
- **Tests added/modified:** none new automated (docs-only);
  parity/D-validators re-run; pytest 75/75 re-verified locally.
- **Test results:** validators + parity PASS; negatives DETECTED
  (see TEST_EVIDENCE DEVIN-018).
- **Devin recommendation:** Brian decide D-01..D-16 via ledger;
  review packets; rule on M02 closure.
- **Brian approval status/evidence:** PENDING — all packets
  PROPOSED; only execution of authorized DEVIN-018.
- **Commit SHA:** DEVIN-018 PR head.
- **Final disposition:** IMPLEMENTED — awaiting Brian review.

### CTRL-020..022 — DEVIN-019 governance finalization (detail)

- **Date/time UTC:** 2026-12-31
- **Description/reason:** Brian's DEVIN-019 authorization
  (PR #48 verified merged c431da6) directed recording of
  DEVIN-018 decision approvals, issue-by-issue documentation
  coverage, audit v0.3, and 22-persona review.
- **Requirement IDs:** GOV PRD FR-06/FR-07/FR-09; D-02/D-03/
  D-04/D-15; R-07, R-16, R-18, G8/G9.
- **GitHub issue/PR:** DEVIN-019 tracking issue; DEVIN-019 PR.
- **Files/components:** DECISION_LEDGER.md (status updates),
  CI_GATING_PROPOSAL.md (Brian-facing steps), packet status
  headers, ISSUE_DOCUMENTATION_COVERAGE.md,
  M02_CLOSURE_READINESS_AUDIT.md v0.3, DEVIN-019 review doc,
  this file + tracking docs.
- **Previous/new behavior:** D-02/D-03 were OPEN proposals →
  APPROVED DIRECTION (specifics pending); D-04 APPROVED but
  effective state unchanged (token 404 — Brian must apply);
  D-15 M02 closure formally DEFERRED; issue docs ad hoc →
  systematic 30-issue coverage matrix.
- **Risk/security impact:** positive — decisions now have
  provenance; pytest promotion pending could leave merge-gate
  weaker longer (R-18 stays MONITORING until applied).
- **Affected personas:** all 22 — review recorded.
- **Tests added/modified:** none new automated; validators +
  parity re-run; negatives re-executed.
- **Test results:** see TEST_EVIDENCE DEVIN-019.
- **Devin recommendation:** Brian apply pytest promotion via
  supplied steps; decide remaining OPEN ledger items.
- **Brian approval status/evidence:** APPROVED for WP1 items
  (written DEVIN-019); WP2–WP4 IMPLEMENTED awaiting review.
- **Commit SHA:** DEVIN-019 PR head.
- **Final disposition:** APPROVED (WP1) / IMPLEMENTED (WP2–4).
| CTRL-046 | DEVIN-024 final corrections: ezodf/odfpy license evidence corrected per ADR-006 + Brian sources; B-01..B-06 directions recorded (APPROVED×3, CONDITIONAL×1, OPEN/BLOCKED×1, PROPOSED×1); persona decision-review + P02 dissent preservation | IMPLEMENTED — awaiting Brian | Brian (final-corrections instruction) | Brian's written DEVIN-024 Final Corrections doc (2026-12-31) | M03_REQUIREMENTS, M03_ARCHITECTURE §6, DECISION_LEDGER D-17..D-22, M03_ACCEPTANCE_PACKET, TRACEABILITY, ROADMAP, DEVIN-024 review errata, DECISION_LOG GOV-M03-2 | DEVIN-024 PR #57 | 2026-12-31 | No dependency installed; no limits approved; M03 impl still unauthorized |
| CTRL-047 | DEVIN-024 persona/roadmap addendum: completed-vs-remaining matrix, full 22-persona M01–M07 review, recommendation disposition register (15 recs), M03–M07 rebaseline, UAT scripts, PERF expansion | IMPLEMENTED — awaiting Brian | Devin (Brian-approved addendum) | Brian's written addendum | COMPLETED_VS_REMAINING.md, DEVIN-024_FULL_PERSONA_REVIEW.md, RECOMMENDATION_DISPOSITION_REGISTER.md, M03_M07_REBASELINE.md, M03_ARCHITECTURE §2a/§7.2, M03_TEST_MATRIX, ROADMAP, MILESTONE_COMPLETION_POLICY | DEVIN-024 PR #57 | 2026-12-31 | 4 APPLY NOW applied; 3 PROPOSE FOR BRIAN; 5 CARRY; 2 REJECT; 1 BLOCKED; no closures/merges |
| CTRL-048 | DEVIN-025 M03a implementation: spreadsheet package (canonical model, XLSX/ODS adapters, validation, ephemeral staging, templates), openpyxl dep added, 21 tests, threat-model update, 22-persona review | IMPLEMENTED — awaiting Brian | Devin (DEVIN-025 authorization) | Brian's written DEVIN-025 instructions; PR #57 merge 99b6d51 verified | backend/app/spreadsheet/*, backend/tests/test_spreadsheet_m03a.py, requirements.txt, M03A_SCOPE_MAP, M03A_THREAT_MODEL, DEVIN-025_PERSONA_REVIEW | DEVIN-025 PR | 2026-12-31 | No schema/API/persistence; odfpy deferred (B-02); B-05 fail-closed preserved |
| CTRL-049 | DEVIN-025 addendum: social preview asset M03a-in-progress.png (1280x640, ~49KB) + README + CURRENT pointer + milestone checklist gate | PREPARED, NOT PUBLISHED — awaiting Brian upload | Devin (standing addendum) | Brian's written addendum | docs/branding/social-preview/*, MILESTONE_COMPLETION_POLICY | DEVIN-025 PR #58 | 2026-12-31 | No GitHub Settings change by Devin; upload = Brian admin action |
