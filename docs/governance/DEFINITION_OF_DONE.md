# DEFINITION OF DONE — Open RACI Manager
Version: 0.2 | Status: APPROVED — Brian's DEVIN-017 decision 1
(2026-12-31), baseline effective PR #44 merge 0558c9d |
Owner: Brian Bauer | Maintainer: Devin | Audience: Brian, Devin,
contributors, reviewers | Last review: 2026-12-31 (creation)
Source of truth: this file | Linked requirements: GOVERNANCE_PRD
FR-01..FR-09, MILESTONE_COMPLETION_POLICY.md | Change history:
v0.1 initial (DEVIN-016) | Applies to: every PR and milestone
acceptance

This consolidates existing gates; it does not replace
MILESTONE_COMPLETION_POLICY.md, BRANCH_POLICY.md, or the PR
template — it indexes them as the single DoD reference.

## 1. Issue/backlog acceptance standard

A GitHub issue is READY when it has: milestone assigned, labels
(`MVP`/`enhancement`/`Defect`/`document` as applicable), acceptance
criteria or linked requirement IDs, dependencies noted, and
Project #4 status reflecting reality. Issues enter In Progress
only when work actually starts; Done only when verified complete
and Brian accepts. Devin never closes issues or milestones.

## 2. Pull-request Definition of Done

Per GOVERNANCE_PRD FR-01–FR-09 and the PR template, a PR is
review-ready only when ALL hold:

- [ ] Scope matches the authorized assignment; no unauthorized
      milestone work.
- [ ] CONTROL_LOG entries (CTRL-*) with full required fields.
- [ ] Test plan updated for every code/schema/API/security/
      functional change (TEST_PLAN.md execution record +
      TEST_CASES.md IDs where applicable); N/A categories
      justified.
- [ ] Applicable tests executed: unit + integration/DB +
      negative/regression where applicable; full suite green.
- [ ] D1/D2/D3 validators PASS; negative fixtures demonstrate
      detection; gaps in automation disclosed with manual steps.
- [ ] Docs synchronized: TEST_EVIDENCE, TRACEABILITY, ISSUE_LOG,
      RISK_REGISTER, STATUS, DECISION_LOG,
      PERSONA_REVIEW_REGISTER, CONTROL_LOG, affected diagrams —
      same PR as the change.
- [ ] GitHub labels/issues/Project #4 reconciled.
- [ ] CI checks green (`validate` required; `pytest` reported).
- [ ] No merge performed; PR awaits Brian.

## 3. Milestone Definition of Done

Per MILESTONE_COMPLETION_POLICY.md: acceptance criteria met with
recorded evidence, Brian's explicit written approval, all issues
in the milestone resolved or formally deferred with Brian's
acceptance, risk register reviewed, persona/UAT obligations
satisfied or honestly marked NOT YET TESTABLE with trigger.

## 4. Release readiness (M07)

Integrated build + full T1–T3 + UAT evidence + release notes +
Brian sign-off + measured Core Web Vitals vs approved thresholds
+ P12 task-based usability evidence (MILESTONES.md M07).
Thresholds are OPEN — Brian decision pending (R-16).
