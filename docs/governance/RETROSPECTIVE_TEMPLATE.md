# RETROSPECTIVE TEMPLATE — Open RACI Manager
Version: 0.2 | Status: APPROVED — Brian's DEVIN-022 ratification
(2026-12-31, issue #42 / D-10 resolved) | Owner: Brian Bauer
| Maintainer: Devin

Lightweight format for cycle/milestone retrospectives.
Rationale: single-owner, Devin-assisted project — full Scrum
ceremony is disproportionate (PMI_AGILE_ALIGNMENT_MATRIX row 8,
ADAPTED). This template captures lessons without quota.

## Retrospective record

- **ID:** RETRO-NNN
- **Scope:** cycle / milestone / release
- **Period:** dates UTC
- **Participants:** Brian (+ Devin simulated input, labeled)
- **Baseline:** main SHA, PRs merged in period

### What went well
- (bullet, evidence-linked)

### What didn't / friction
- (bullet, evidence-linked)

### Root causes (Five Whys where significant)
- (apply to top 1–3 friction items)

### Decisions made / changed
- (link DECISION_LOG / CONTROL_LOG IDs)

### Action items → backlog
| Action | Owner | Target | Issue/CTRL ref |
|---|---|---|---|

### Metrics (when available)
- Tests added/passing, cycle lead time, defect counts, doc drift
  instances found — only real numbers, no invented baselines.

## Cadence (ratified v0.2)

- **Per milestone closure** (mandatory) + **ad hoc after any
  significant defect or governance surprise** — milestone-gated,
  matching actual delivery cadence (no sprints).
- First retrospective: M02 closure audit — drafted from
  CONTROL_LOG + TEST_EVIDENCE records only; **no invented
  history**.

## Storage (ratified v0.2)

Completed records append to `project/RETROSPECTIVES.md`
(created on first use). Entries are records, not approvals;
Brian may amend. Devin's simulated persona findings must cite
their source review docs.
