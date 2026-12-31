# Project control and approval log
Version: 0.2 | Owner: Brian Bauer | Maintainer: Devin | Status: proposed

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

## Required new entry fields
Control ID; change rationale; old/new version; impacted requirements; affected personas and verdicts; issue and risk IDs; security/privacy/accessibility effect; test evidence; proposed by; Brian decision with date and link; PR; merge SHA; effective status.

## Versioning convention
Use Git history as authoritative version control. Increment document version in heading on substantive change; add a dated change row and link to PR. Never alter a recorded Brian approval without a superseding entry.
