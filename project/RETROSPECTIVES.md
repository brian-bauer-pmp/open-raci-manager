# RETROSPECTIVES — Open RACI Manager
First entry per ratified format (RETROSPECTIVE_TEMPLATE.md v0.2,
issue #42 / D-10). Records reconstruct verified history only —
no invented content.

## RETRO-001 — M02: Architecture and Data Model

- **Scope:** milestone closure
- **Period:** 2026-12-30 → 2026-12-31 UTC (M02 planning +
  implementation cycles 1–4 + governance cycles DEVIN-016–023)
- **Participants:** Brian Bauer (approver); Devin (executor,
  simulated persona input labeled); 22-persona simulated panel
- **Baseline:** main @ 9f3e7ba (PR #55 merged); milestone #2
  closed with 18 issues closed / 0 open

### What went well
- Full M02 scope delivered and verified: schema migrations
  0001–0004, authz + denial auditing, immutable versioning,
  audit foundation, API contracts, 75-test suite, OpenAPI
  snapshot gate, D1/D2/D3 validators, persona parity checker.
- Governance trail complete: every approval has written Brian
  evidence in CONTROL_LOG/DECISION_LOG; no fabricated approvals
  detected across 20+ control entries.
- Devin-assisted documentation baseline (PRD, DoD, SECURITY,
  personas, decision ledger) reached ratified state within the
  milestone.

### What didn't / friction
- Issue-count tally errors (30 vs actual 33) in DEVIN-019/020 —
  caught by Brian's corrections instruction.
- Disposition-group wording inconsistencies in DEVIN-022
  report/PR body — doc tables were correct; report text fixed.
- D-04 pytest promotion blocked 4× by token scope (404) until
  Brian applied manually — took 3 cycles to operationalize as
  issue #53.
- Many design docs sat DRAFT/PROPOSED while implementation
  proceeded on directional approvals — created a ratification
  backlog that became the dominant M02 gate.

### Root causes (Five Whys — top items)
- **Tally errors:** Why? → summaries written from memory/ranges
  rather than enumerated lists → no programmatic count check →
  fix: 1:1 reconciliation tables + D1 count checks (applied).
- **Report/doc divergence:** Why? → report text composed
  separately from authoritative tables → fix: report claims now
  generated from enumerated artifact rows.
- **Ratification backlog:** Why? → directional approvals used
  for implementation velocity → docs never formally ratified →
  fix: per-issue ratification packets (DEVIN-021) + bulk
  disposition approval (DEVIN-022).

### Decisions made / changed
- GOV-BASELINE-1 (DEVIN-017): governance baseline approved.
- GOV-RESOLUTION-1/2 (DEVIN-018/019): D-02 Option A, D-03
  Option B directions; D-04 approved; D-15 closure deferred.
- GOV-ACCEPTANCE-1 (DEVIN-020): issue review process.
- GOV-RATIFICATION-1 (DEVIN-022): all 16 doc dispositions.
- CTRL-036/037: D-04 verified applied; corrections reconciled.
- M02 closure authorization: DEVIN-023 (this cycle).

### Action items → backlog
| Action | Owner | Target | Ref |
|---|---|---|---|
| Retention durations + legal review | Brian (+legal) | before M06 | #51, D-02 |
| Approver roster names/delegation | Brian | before >90d renewal | #52, D-03 |
| LICENSE selection | Brian (legal) | before public launch | #36, D-01, R-20 |
| Product Goal metric values | Brian | M07 | D-05 |
| UI/performance thresholds | Brian | M04/M07 | D-06, #5 |
| Platform decision | Brian | before #39 | D-07 |
| Threat model | Devin+Brian | M06 (or earlier) | #37, D-09 |
| Real-UAT participant recruitment | Brian | M04/M07 | #6, D-16 |

### Metrics (verified numbers only)
- Issues closed this milestone: 18 (incl. all M02 task issues).
- Test suite: 75 backend tests, all passing; CI requires
  validate + pytest (verified `["validate","pytest"]`).
- Persona panel: 22 active; simulated reviews across 6
  governance cycles; latest 10 PASS / 12 CONDITIONAL / 0 FAIL.
- Migrations: 0001–0004 verified up/down/up.
- Defects found by process (not code): 2 tally errors, 1
  report/doc divergence — all corrected with evidence.
