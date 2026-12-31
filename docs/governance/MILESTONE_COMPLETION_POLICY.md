# MILESTONE COMPLETION POLICY — Open RACI Manager

> **STATUS: DRAFT** — pending Brian Bauer's approval.
> Applies to every milestone M01–M07. A milestone is not complete
> until every checklist item below is satisfied with recorded
> evidence and Brian's approval is on file.

## Mandatory checklist

For each item: acceptance criterion, required evidence, responsible
party, current status, and GitHub reference.

### 1. All milestone deliverables completed

- **Acceptance criterion:** every deliverable listed in
  `roadmap/MILESTONES.md` for the milestone exists and is merged
  to `main` via approved PR(s).
- **Evidence required:** merged PR links; deliverable checklist
  marked complete in `project/STATUS.md`.
- **Responsible party:** Devin (execution), Brian (verification).
- **Status:** NOT STARTED (template).
- **GitHub reference:** milestone number; linked PRs.

### 2. Requirements linked to implementation

- **Acceptance criterion:** every implemented feature traces to a
  requirement ID in `docs/requirements/REQUIREMENTS.md` and a row
  in `docs/requirements/TRACEABILITY.md`.
- **Evidence required:** updated TRACEABILITY.md; PR descriptions
  citing requirement IDs.
- **Responsible party:** Devin.
- **Status:** NOT STARTED (template).
- **GitHub reference:** PR(s) implementing the milestone.

### 3. Three applicable test categories passed

- **Acceptance criterion:** T1/T2/T3 for application changes, or
  D1/D2/D3 for documentation-only changes, executed with recorded
  evidence per `docs/testing/TEST_PLAN.md`.
- **Evidence required:** entries in `docs/testing/TEST_EVIDENCE.md`
  and/or `docs/testing/MILESTONE_ACCEPTANCE_LEDGER.md`; CI check
  results.
- **Responsible party:** Devin.
- **Status:** NOT STARTED (template).
- **GitHub reference:** CI run links; PR checks.

### 4. Required security and accessibility tests passed

- **Acceptance criterion:** negative authorization tests for all
  personas (`docs/testing/TEST_CASES.md` AUTH-*), WCAG 2.2 AA checks
  for UI changes, and data-integrity tests where applicable.
- **Evidence required:** test results in TEST_EVIDENCE.md.
- **Responsible party:** Devin.
- **Status:** NOT STARTED (template); for M01 the applicable subset
  is governance/security documentation review.
- **GitHub reference:** test case IDs.

### 5. Persona-linked testing completed

- **Acceptance criterion:** each persona U01–U04 has positive and
  negative tests executed where the milestone touches persona
  functionality; results mapped in TRACEABILITY.md.
- **Evidence required:** executed test cases per persona.
- **Responsible party:** Devin.
- **Status:** NOT STARTED (template).
- **GitHub reference:** TEST_CASES.md IDs.

### 6. Required manual UAT completed

- **Acceptance criterion:** applicable scenarios in
  `docs/testing/UAT_PLAN.md` executed with Brian/SME sign-off.
- **Evidence required:** completed UAT record with participant
  names, dates, and outcomes.
- **Responsible party:** Brian + assigned SMEs; Devin facilitates.
- **Status:** NOT STARTED (template).
- **GitHub reference:** UAT_PLAN.md scenario IDs.

### 7. Critical defects resolved

- **Acceptance criterion:** no open critical-severity defects
  attributable to the milestone.
- **Evidence required:** defect list with dispositions in
  `project/ISSUE_LOG.md` or GitHub Issues.
- **Responsible party:** Devin (fix), Brian (accept/wontfix).
- **Status:** NOT STARTED (template).
- **GitHub reference:** issue numbers.

### 8. Risk and decision logs updated

- **Acceptance criterion:** `project/RISK_REGISTER.md` and
  `project/DECISION_LOG.md` reflect the milestone's final state;
  closed items marked with evidence.
- **Evidence required:** updated log files in the milestone's PRs.
- **Responsible party:** Devin.
- **Status:** IN PROGRESS for M01 (this file and ledger are part
  of the update).
- **GitHub reference:** PR #8.

### 9. Roadmap and GitHub Project updated

- **Acceptance criterion:** `roadmap/ROADMAP.md`,
  `roadmap/MILESTONES.md`, and GitHub milestones/issues reflect
  actual status.
- **Evidence required:** synchronized docs + GitHub objects.
- **Responsible party:** Devin.
- **Status:** IN PROGRESS for M01.
- **GitHub reference:** milestones M01–M07; issues #1–#7.

### 10. Devin post-execution report completed

- **Acceptance criterion:** the mandatory post-execution report is
  produced for the milestone's final assignment and delivered to
  Brian.
- **Evidence required:** report text in the PR description or a
  linked document.
- **Responsible party:** Devin.
- **Status:** NOT STARTED.
- **GitHub reference:** final milestone PR.

### 11. Brian's approval recorded

- **Acceptance criterion:** Brian explicitly approves milestone
  completion in writing (PR review comment, issue comment, or
  documented sign-off).
- **Evidence required:** link to the approval.
- **Responsible party:** Brian.
- **Status:** PENDING — required for every milestone including M01.
- **GitHub reference:** PR #8 review / issue comment.

## NOT APPLICABLE rule

An item may be marked NOT APPLICABLE only with a documented
justification in this file or the milestone ledger **and** Brian's
explicit acceptance of that justification. Devin may not mark
items N/A unilaterally.

## "Ready for next milestone" checklist (added DEVIN-024, R-01)

Before requesting authorization for milestone N+1, the packet for
milestone N should evidence: (a) all exit criteria met or
explicitly deferred with Brian approval; (b) open issues retargeted
to correct future milestones; (c) decision ledger entries for the
next milestone enumerated with owners; (d) carryforward register
updated; (e) no PROPOSED artifact silently treated as approved.
This checklist is a readiness aid, not a new approval gate.

## Social preview stage-change gate (DEVIN-025 standing addendum)

At each approved milestone/stage transition (and whenever a
published preview is inaccurate), the milestone checklist must
include: confirmed stage vs GitHub/control log; new stage image
generated + dimension/size checked; versioned asset + retained
history + CURRENT_SOCIAL_PREVIEW.md pointer; persona
accessibility/branding/truthfulness review; Brian approval +
Settings upload (or explicit PREPARED NOT PUBLISHED); README/
roadmap/Project #4 consistency; CONTROL_LOG entry. Cosmetic
updates never block security fixes or routine PRs.
