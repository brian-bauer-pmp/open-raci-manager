# Project control and approval log
Version: 0.3 | Owner: Brian Bauer | Maintainer: Devin | Status: proposed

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
