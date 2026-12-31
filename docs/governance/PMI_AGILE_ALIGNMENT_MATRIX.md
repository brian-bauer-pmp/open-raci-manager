# PMI / AGILE ALIGNMENT MATRIX — Open RACI Manager
Version: 0.2 | Status: APPROVED (aligned-and-tailored baseline)
— Brian's DEVIN-017 decisions 1+4 (2026-12-31); open
tailoring decisions below remain for Brian |
Owner: Brian Bauer | Maintainer: Devin | Last review: 2026-12-31
Source of truth for framework tailoring decisions.
Linked requirements: GOVERNANCE_PRD FR-06/FR-09, DEVIN-016 addendum.
Change history: v0.1 initial (DEVIN-016).

**Framework basis:** PMI PMBOK Guide 8th ed. (2025) and Agile
Practice Guide 2nd ed. (2026) used as *reference frameworks*, not
templates. This project is **aligned and tailored**, not formally
PMI-certified and not claimed to be PMBOK-compliant. Practices
marked ADOPTED / ADAPTED / N/A below.

| # | PMI principle / performance domain or agile practice | Intended outcome | Existing artifact/path | Gap | Tailored approach & justification | Accountable owner | GitHub issue | Evidence/test | Review cadence | Affected personas | Approval status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Value delivery — vision, MVP outcomes, measurable success criteria | Shared understanding of what MVP delivers and how success is measured | docs/requirements/PRODUCT_GOAL.md (v0.2 — structure APPROVED DEVIN-017; metrics OPEN), ROADMAP.md, MILESTONES.md | Success metrics OPEN; no adoption metrics | ADAPTED: single-product vision doc + milestone gates instead of portfolio benefits realization; metrics pending Brian | Brian | PRODUCT_GOAL issue (DEVIN-016) | PRODUCT_GOAL review; M07 acceptance | Per milestone + M02 closure | U02, P07, V05 | APPROVED (structure) — metrics OPEN |
| 2 | Governance/accountability — decision rights, approvals, change control, escalation | Every change traceable to a Brian decision; no silent changes | project/CONTROL_LOG.md, DECISION_LOG.md, docs/governance/*POLICY*.md, GOVERNANCE_PRD.md | Control-log fields enforced by convention + validators, not automation | ADOPTED: append-only CTRL-IDs + PR-gated merges; lightweight because single owner + Devin executor | Brian | GOV PRD issue | CTRL-* entries; D1/D2/D3 validators; CI `validate` | Every PR | U01, P08, V03 | APPROVED via GOV PRD v1.0 |
| 3 | Scope — ordered backlog, requirements, acceptance criteria, change boundaries, traceability | Requirements→tests→decisions chain intact; scope creep blocked | REQUIREMENTS.md, TRACEABILITY.md, TEST_CASES.md, GitHub issues/labels | Traceability is manual (validator checks IDs exist, not semantic coverage) | ADAPTED: issue-per-milestone tracking + TRACEABILITY matrix; automation deferred until volume justifies | Brian/Devin | #30–#33 milestone issues | validate_docs D3; per-cycle TRACEABILITY updates | Every PR + milestone | P07, V01, V02 | APPROVED (existing practice) |
| 4 | Schedule/flow — roadmap, WIP limits, cadence, dependencies, flow metrics | Predictable milestone progression without sprint overhead | roadmap/ROADMAP.md, MILESTONES.md, STATUS.md, Project #4 statuses | No WIP limits, no flow metrics | ADAPTED: milestone-gated flow APPROVED by Brian (DEVIN-017 decision 4) — no Scrum sprints claimed; WIP limit = one authorized cycle at a time (de facto). No velocity metrics — insufficient history | Brian | ROADMAP sync (DEVIN-016 PR) | STATUS/Project sync evidence | Per cycle | U01, P09, V05 | APPROVED (DEVIN-017) |
| 5 | Finance/resources — budget, time, capacity | Costs/capacity not invented | — | No budget exists; Devin-assisted model has no labor cost basis | N/A: no funding, contracts, or paid resources; record as N/A rather than fabricate. Revisit if sponsorship/cloud costs arise | Brian | — | N/A — documented decision | Annually or on change | U02 | N/A — recorded |
| 6 | Stakeholders — personas, engagement, review, feedback/UAT | All stakeholder types represented and heard | docs/personas/* (incl. PERSONA_COVERAGE_MATRIX xlsx+MD parity-tested), PERSONA_REVIEW_REGISTER.md, UAT_PLAN.md, GitHub issues | Simulated reviews ≠ real UAT; public feedback channel informal | ADAPTED: 22-persona panel (21 historical + X02, Brian-approved DEVIN-017) with simulated review gates; real UAT scheduled M04/M07 | Brian | UAT issues #11/#12/#14/#15/#18/#23; #43 (resolved) | Persona register verdicts; UAT_PLAN; parity checker | Per cycle + M04/M07 | All 22 | APPROVED (DEVIN-017) |
| 7 | Risk & quality — risk register, threat model, testing, DoD, CI, defects, a11y, privacy | Risks visible; quality gated by tests + DoD | RISK_REGISTER.md, TEST_*.md, DEFINITION_OF_DONE.md, CI workflows, SECURITY.md | Threat model missing; a11y thresholds pending; pytest CI non-required | ADOPTED: risk register + DoD + CI evidence; threat model deferred to M06 (issue filed); pytest required-promotion decision pending (R-18) | Brian | Threat-model issue; R-16/R-18 in RISK_REGISTER | pytest+validate CI runs; D1–D3 | Every PR | P02, P05, P11, V02, V04 | PARTIAL — open items tracked |
| 8 | Adaptability & learning — retrospectives, improvement backlog, change decisions, lessons learned | Improvements captured systematically | DECISION_LOG.md, STATUS.md cycle reports, open issues | No consolidated retro/lessons-learned record | ADAPTED: cycle reports + DECISION_LOG capture lessons ad hoc; dedicated RETROSPECTIVES.md deferred — Brian decision (issue #42) | Brian | #42 | Post-execution reports | Per cycle (implicit) | P09, U01, X02 | OPEN — format decision pending |
| 9 | Sustainability/operability — maintainability, security, deps/licenses, support, lifecycle | Repo stays maintainable; deps governed; support path exists | SECURITY.md, requirements*.txt, package-lock.json, CONTRIBUTOR_POLICY.md | LICENSE absent (Brian legal decision); ops runbook absent pre-platform; public CONTRIBUTING absent | ADOPTED: dep pinning + security policy + policies; license/runbook/CONTRIBUTING deferred with issues — not invented | Brian | LICENSE, runbook, CONTRIBUTING issues | CI builds; SECURITY.md review | Per release | P02, P06, V04 | PARTIAL — open items tracked |
| 10 | Agile practices — Product Goal, backlog refinement, increments, acceptance/release readiness, feedback, flow metrics | Agile outcomes without Scrum ceremony | PRODUCT_GOAL.md, GitHub Project #4, DoD §4, UAT_PLAN | Product Goal metrics OPEN; no formal increments (cycles serve as increments) | ADAPTED: "cycle" = increment equivalent; Brian-authorized scope per cycle; Product Goal created this PR pending metric ratification | Brian | PRODUCT_GOAL issue | DoD §4 release checklist; cycle reports | Per cycle/milestone | U02, P07, P12, V05 | APPROVED (structure) — metrics OPEN |

## Tailoring decisions — status after DEVIN-017 (2026-12-31)

1. PRODUCT_GOAL success metrics — **OPEN** (structure approved;
   metrics need separate Brian decision).
2. Milestone-gated flow — **APPROVED** (DEVIN-017 decision 4).
3. DEFINITION_OF_DONE.md + SECURITY.md — **APPROVED**
   (DEVIN-017 decision 1).
4. Retrospective format — **OPEN** (issue #42).
5. Finance/resources N/A — **APPROVED** (DEVIN-017 decision 4).
6. Threat-model timing — **OPEN** (issue #37; M06 default).
