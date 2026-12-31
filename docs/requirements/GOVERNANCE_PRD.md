# GOVERNANCE PRD — Markdown companion

> **Source artifact:** `docs/requirements/Open_RACI_Manager_Governance_PRD.docx`
> **Version:** 1.0 | **Status:** Approved requirements,
> implementation pending verification | **Owner:** Brian Bauer
> **Publication:** DEVIN-016, 2026-12-31 — Brian's written
> approval via DEVIN-016 instructions (CONTROL_LOG CTRL-007).
> This Markdown is the readable companion; the .docx is the
> authoritative binary. Both must be updated together with a
> version increment and control-log entry on any change.
>
> **Document control:** Audience: Brian, Devin, reviewers.
> Owner: Brian Bauer. Last review: 2026-12-31. Source of truth:
> the .docx (this file mirrors it). Linked requirements: none —
> this PRD governs process, not product features. Change history:
> v1.0 published (DEVIN-016); future changes via superseding
> version + CTRL entry.

## 1. Purpose and problem

Prevent unrecorded development changes, untracked tests, missing
approval evidence, and drift between GitHub and project documents.

Establish an auditable chain from requirements to Brian-approved
merges, while preserving historical decisions and persona
assessments.

## 2. Scope

Applies to DEVIN-015 final corrections and all subsequent Devin
assignments for open-raci-manager.

Includes code, schemas, APIs, security, documentation,
architecture diagrams, GitHub issues, risks, persona reviews, and
tests.

Excludes authorization to merge PR #34 (since merged by Brian),
close M02, or start M03–M07.

## 3. Roles and decision rights

| Role | Authority |
|------|-----------|
| Brian Bauer | Approve scope, decisions, milestone closure, and PR merges. |
| Devin | Implement authorized changes, maintain evidence and documentation, open PRs; never merge. |
| Review personas | Provide simulated assessments, concerns, recommendations, and acceptance evidence; not a substitute for real UAT. |

## 4. Functional requirements

| ID | Requirement |
|----|-------------|
| FR-01 | Every change receives a unique control ID in `project/CONTROL_LOG.md` with timestamp UTC, rationale, before/after behavior, requirement, issue, PR, files, risks, personas, tests, evidence, approval status, commit, and disposition. |
| FR-02 | Historical control entries are append-only; corrections use superseding entries. Proposed decisions must not be presented as approved. |
| FR-03 | Every applicable test is entered in the authoritative test plan with ID, requirement/control linkage, objective, prerequisites, data, steps, expected/actual results, status, automation type, execution environment/date, and evidence. |
| FR-04 | Each PR records applicable unit, integration/database, negative/regression, boundary, security and concurrency coverage, or a reason for N/A. |
| FR-05 | Run D1/D2/D3, applicable full suite and CI; provide exact manual commands and expected results for tests that cannot be automated. |
| FR-06 | Synchronize TEST_EVIDENCE, TRACEABILITY, ISSUE_LOG, RISK_REGISTER, STATUS, DECISION_LOG, PERSONA_REVIEW_REGISTER and impacted architecture diagrams, with version history. |
| FR-07 | Maintain 21 persona IDs U01–U04, P01–P12, V01–V05 and preserve cycle-by-cycle verdicts, concerns, recommendations and Brian decisions. |
| FR-08 | Maintain GitHub Project #4 and canonical labels `Defect`, `enhancement`, `MVP`, `document`. Link issues, PRs, requirements, tests, risks, and decisions. |
| FR-09 | Report open failures, blockers, deferred requirements and unapproved decisions explicitly; no automatic merge or milestone closure. |

## 5. Approved architecture decision

**CTRL-001 (PRD text):** Retain matrix-scoped live drafts for MVP;
defer separate `/drafts/{id}` resources until M04 evaluation
demonstrates need. Record Brian approval and provenance in the
control log. This does not authorize M04 development.

> Note: the PRD's internal "CTRL-001" label refers to the drafts
> decision; in `project/CONTROL_LOG.md` that decision is recorded
> as CTRL-005/DECISION_LOG M02-IMPL-6 (ratified 2026-12-31).
> Control-log IDs are authoritative; PRD section numbering is
> preserved verbatim for parity.

## 6. Nonfunctional requirements

| ID | Requirement |
|----|-------------|
| NFR-01 | Change history must be traceable through Git commits and PRs; no silent deletion of approvals or persona decisions. |
| NFR-02 | Preserve authorization, immutable historical revisions, least-privilege DB access, and disposable-test guard protections. |
| NFR-03 | Documentation must be readable, versioned, linked, and updated in the same PR as the related change. |
| NFR-04 | Tests must be reproducible, with deterministic expected outcomes where feasible. |

## 7. Acceptance criteria

| ID | Criterion |
|----|-----------|
| AC-01 | Every changed artifact in a sampled PR has a corresponding control-log entry and applicable test-plan mapping. |
| AC-02 | All applicable tests show PASS/FAIL/BLOCKED/NOT RUN with evidence; missing results block readiness. |
| AC-03 | D1/D2/D3 and required CI checks pass, with negative fixtures demonstrating validation failures are detected. |
| AC-04 | Persona register contains 21 unique IDs and chronological verdicts without invented UAT claims. |
| AC-05 | GitHub issues, labels, risk register, traceability and documentation are reconciled; approval references distinguish Brian decisions from Devin proposals. |
| AC-06 | PR remains unmerged until Brian approves and merges; M02 remains open pending a separate closure audit. |

## 8. Dependencies and open decisions

- Confirm PR #34 checks and merge status before subsequent work.
  *(Resolved: PR #34 merged by Brian, merge `1b4447f`,
  2026-12-31.)*
- M02 closure requires a separate DEVIN-016 readiness audit and
  Brian decision.
- Approver roster for >90-day grants, UI thresholds, and required
  pytest CI promotion remain open; preserve fail-closed behavior.

## 9. Release and reporting

Devin must produce a post-execution report listing change IDs,
test-plan IDs, test evidence, persona verdict deltas, risks,
GitHub/CI status, approval provenance, and manual verification
commands.

Gate: Requirement → Change → Issue → Test Plan → Evidence →
Persona Review → Risk Review → Brian Approval → Merge.

## 10. Revision history

| Version | Date | Change | Control |
|---------|------|--------|---------|
| 1.0 | 2026-12-31 | Initial PRD derived from Brian's approval and mandatory governance instructions | CTRL-007 |
