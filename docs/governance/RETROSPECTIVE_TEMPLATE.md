# RETROSPECTIVE TEMPLATE — Open RACI Manager
Version: 0.1 | Status: PROPOSED — pending Brian approval (D-10,
issue #42) | Owner: Brian Bauer | Maintainer: Devin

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

## Cadence proposal

- **Per milestone closure** (mandatory) + **ad hoc after any
  significant defect or governance surprise**.
- First retrospective: M02 closure (if Brian closes M02) or
  quarterly whichever first.

## Storage

Append completed records to `project/RETROSPECTIVES.md` (to be
created on first use) or as sections here — Brian decides at
D-10 ratification.
