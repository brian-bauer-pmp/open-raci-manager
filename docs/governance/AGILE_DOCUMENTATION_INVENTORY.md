# AGILE DOCUMENTATION INVENTORY — Open RACI Manager
Version: 0.2 | Status: BASELINE — accepted via PR #44 merge
(0558c9d); maintained per cycle |
Owner: Brian Bauer | Maintainer: Devin | Last review: 2026-12-31
Source of truth for "what documentation exists": this file.
Linked requirements: GOVERNANCE_PRD FR-06/FR-09, DEVIN-016.
Change history: v0.1 initial (DEVIN-016).

Method: every classification below is based on files inspected in
this repository at commit `1b4447f` (main) plus this branch. No
artifact is marked MISSING without a repo search; "partial" items
note exactly what exists.

Classification: EXISTS = adequate now · NEEDS UPDATE = exists but
stale/incomplete · MISSING = verified absent · NOT APPLICABLE =
deliberately excluded with reason.

## Category audit

### 1. Product vision & goals
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| docs/requirements/PRODUCT_GOAL.md | EXISTS (v0.1, PROPOSED) | Brian | Success metrics OPEN — need Brian ratification; adoption metrics undefined | High | M02/M07 | Brian approves metrics or defers to M07 |
| docs/requirements/GOVERNANCE_PRD.md + .docx | EXISTS (v1.0, this PR) | Brian | None for governance scope | — | — | Ratify via this PR |
| docs/requirements/REQUIREMENTS.md | EXISTS | Brian | Product FRs only; does not duplicate governance PRD authority | Low | — | Cross-link added in index |

### 2. Backlog & work-item standards
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| GitHub issues + labels (MVP/enhancement/Defect/document) | EXISTS | Brian/Devin | Consistent since DEVIN-015 | — | — | Maintain |
| GitHub Project #4 | EXISTS | Brian | Status sync is manual; no automation | Low | — | Accept manual sync; revisit if volume grows |
| docs/governance/DEFINITION_OF_DONE.md | EXISTS (v0.1, PROPOSED) | Brian | Needs Brian approval | High | M02 | Ratify via this PR |
| Roadmap-ordered backlog (ROADMAP.md) | NEEDS UPDATE | Brian | Statuses stale: M01 "In Progress", M02 "Not Started" — actual: M01 delivered, M02 in progress with 4 cycles merged | High | M02 | Sync statuses in this PR; Brian confirms M01 status |
| Backlog refinement cadence | MISSING | Brian | No documented refinement/WIP-limit practice | Low | — | Record tailoring decision in alignment matrix (recommend: event-driven, no fixed sprint) |

### 3. Sprint / iteration conventions
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| Sprint cadence, WIP limits, velocity | NOT APPLICABLE | Brian | Single-owner, Devin-assisted, milestone-gated flow — no Scrum sprints adopted; recorded in alignment matrix | — | — | Document tailoring decision |
| Milestone gates | EXISTS | Brian | MILESTONE_COMPLETION_POLICY.md + MILESTONES.md | — | — | Maintain |

### 4. Definition of Done & PR readiness
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| DEFINITION_OF_DONE.md (issue/PR/milestone/release) | EXISTS (v0.1, PROPOSED) | Brian | Ratification pending | High | M02 | This PR |
| .github/PULL_REQUEST_TEMPLATE | EXISTS | Brian | Aligned with DoD | — | — | Maintain |
| MILESTONE_COMPLETION_POLICY.md | EXISTS | Brian | — | — | — | Maintain |

### 5. PRD / requirements baseline
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| Governance PRD (FR-01..09, NFR-01..04, AC-01..06) | EXISTS (v1.0) | Brian | Published this PR | — | — | Ratify |
| Product requirements (REQUIREMENTS.md + TRACEABILITY.md) | EXISTS | Brian | Traceability matrix maintained per cycle | — | — | Maintain |
| CHANGELOG | MISSING | Brian | No release-notes artifact yet; acceptable pre-release but needed by M07 | Medium | M07 | Create stub at first tagged release or M07 |

### 6. Architecture & technical design
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| ARCHITECTURE, MODULES, API_CONTRACTS, API_STANDARDS, DATA_MODEL(+_M02), AUTHZ_MODEL, OWNERSHIP_STATE_MACHINE, SPREADSHEET_SPEC, SCALABILITY, SECURITY_SCALABILITY, AI_READINESS, TESTING_ARCHITECTURE | EXISTS | Brian/Devin | As-built docs current through M02 Cycle 4; future milestones marked deferred | — | — | Maintain per cycle |
| docs/architecture/diagrams/ ×4 Mermaid | EXISTS | Devin | Verified vs code Cycle 4 | — | — | Maintain |
| ADRs (ADR-005, ADR-006 in docs/decisions/) | NEEDS UPDATE | Brian | Early decisions may live only in DECISION_LOG; no ADR index/template | Low | — | Adopt lightweight ADR convention going forward (record in alignment matrix) |
| Threat model | MISSING | Brian | Security doc defers it; needed before M06 audit workflow exposure widens | High | M06 (or earlier if Brian prioritizes) | New issue + backlog stub |
| Data dictionary | PARTIAL (DATA_MODEL*.md) | Brian | Entity docs exist; field-level dictionary for UI/API consumers deferred to M04 | Low | M04 | Revisit at M04 |

### 7. Test strategy & evidence
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| TEST_PLAN, TEST_CASES, TEST_EVIDENCE, M02_PLANNING_LEDGER, MILESTONE_ACCEPTANCE_LEDGER | EXISTS | Devin | Authoritative; execution records per cycle | — | — | Maintain |
| UAT_PLAN, UI_QUALITY_CHECKLIST, PERFORMANCE_TEST_PLAN, AI_SAFETY_TEST_PLAN | EXISTS | Brian/Devin | UAT not yet executable (pre-M04 UI) | — | M04/M07 | Maintain honest NOT-YET-TESTABLE marks |
| Persona review history | EXISTS | Devin | PERSONA_REVIEW_REGISTER.md v0.3, 4 cycle columns | — | — | Append this review as Cycle-Documentation column |

### 8. Risk, security & compliance
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| project/RISK_REGISTER.md | EXISTS | Brian | R-01..R-19 maintained | — | — | Add doc-drift risk if warranted |
| SECURITY.md (root) | EXISTS (v0.1, PROPOSED) | Brian | Vuln reporting, secrets, least-privilege; threat model deferred | High | M06 | Ratify; schedule threat model |
| AUDIT_RETENTION.md | EXISTS | Brian | Retention durations OPEN (R-07) | Medium | M06/M07 | Brian decision pending |
| LICENSE | MISSING | Brian | **Legal decision — Devin must not choose.** Public repo currently has no license file | High | Immediate (pre-release) | GitHub issue for Brian decision; do NOT add license unilaterally |
| CODE_OF_CONDUCT | MISSING | Brian | Optional for early-stage public repo; community decision | Low | Post-MVP | Issue for Brian decision |
| CODEOWNERS | EXISTS (this PR) | Brian | `*` → @brian-bauer-pmp | — | — | Maintain |

### 9. Governance & project controls
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| CONTROL_LOG.md (append-only, CTRL-IDs) | EXISTS | Devin/Brian | v0.3, mandatory per GOV PRD | — | — | Continue |
| DECISION_LOG.md + ADRs | EXISTS | Brian | M02-IMPL-* entries; approval provenance tracked | — | — | Maintain |
| ISSUE_LOG, STATUS, TRACEABILITY | EXISTS | Devin | Synced per cycle | — | — | Maintain |
| BRANCH_POLICY, CONTRIBUTOR_POLICY, MILESTONE_COMPLETION_POLICY, DEVIN_INSTRUCTIONS, GLOSSARY | EXISTS | Brian | docs/governance/ | — | — | Maintain |
| CONTRIBUTING.md (root, public-facing) | NEEDS UPDATE | Brian | CONTRIBUTOR_POLICY exists internally; no public quickstart CONTRIBUTING | Low | M01 retro / M07 | Decide: rename/link policy or add short CONTRIBUTING.md |
| Backup/recovery & operations runbook | MISSING | Brian | No deployment target chosen yet; premature to document ops | Medium | M07 (or deployment decision) | Issue stub; revisit when platform decided |

### 10. Stakeholder engagement & feedback
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| 21-persona set (USER_PERSONAS, SME_PERSONAS) + PERMISSIONS | EXISTS | Brian | Authoritative | — | — | Maintain |
| UAT_PLAN.md | EXISTS | Brian | Execution awaits UI (M04+) | — | M04/M07 | Maintain |
| Feedback mechanism for public repo | MISSING | Brian | Issues serve as feedback channel; no documented intake triage | Low | Post-MVP | Document in CONTRIBUTING when created |

### 11. Adaptability, learning & lifecycle
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| Retrospective / lessons-learned record | MISSING | Brian | Cycle reports serve ad hoc; no consolidated retro log | Low | M02 closure or quarterly | Lightweight: append "Lessons" section to STATUS.md or dedicated RETROSPECTIVES.md — Brian decision |
| Improvement backlog | EXISTS (implicit) | Brian | Open issues + RISK_REGISTER carry improvements | Low | — | Make explicit in alignment matrix |
| Release/versioning & deprecation policy | MISSING | Brian | No tags/releases yet; API versioning rule exists (/api/v2 on break) | Medium | M07 | Define at first release |

### 12. Documentation control & index
| Artifact | Classification | Owner | Gap | Priority | Milestone | Proposed action |
|---|---|---|---|---|---|---|
| README.md docs index | NEEDS UPDATE | Devin | New docs (PRD, PRODUCT_GOAL, DoD, SECURITY, inventory, matrix) need index entries | High | This PR | Update in this PR |
| Document headers (version/status/owner/history) | PARTIAL | Devin | Older docs vary; new artifacts carry full headers | Medium | Ongoing | Adopt header standard for new/changed docs only (no mass retrofit) |
| Single-source-of-truth declarations | PARTIAL | Brian | Each new doc declares its domain; cross-authority risks managed via REQUIREMENTS vs GOVERNANCE_PRD split | Medium | Ongoing | Alignment matrix records boundaries |

## Deferred deliverables → GitHub issues (created this cycle)

| Gap | Issue | Target |
|---|---|---|
| Threat model | (see ISSUE_LOG) | M06 or earlier |
| LICENSE selection | (see ISSUE_LOG) | Immediate — Brian legal decision |
| CHANGELOG / release notes | (see ISSUE_LOG) | M07 |
| Backup/recovery runbook | (see ISSUE_LOG) | Deployment decision / M07 |
| CODE_OF_CONDUCT | (see ISSUE_LOG) | Post-MVP, Brian decision |
| Public CONTRIBUTING.md | (see ISSUE_LOG) | M01 retro or M07 |
| Retrospectives record | (see ISSUE_LOG) | M02 closure or quarterly |
| Success-metric ratification | covered by PRODUCT_GOAL.md | Brian decision |

## 21-persona simulated documentation review

SIMULATED — not UAT. Each persona assessed the DEVIN-016
documentation set (GOVERNANCE_PRD.md/.docx, PRODUCT_GOAL.md,
DEFINITION_OF_DONE.md, SECURITY.md, CODEOWNERS,
PMI_AGILE_ALIGNMENT_MATRIX.md, this inventory). Verdicts are
per-persona, one row each. PASS = documentation satisfies that
persona's documented information need at the current stage;
CONDITIONAL = satisfied with an explicit Brian-decision or
future-milestone dependency; NOT YET TESTABLE reserved for items
requiring working UI/UAT.

Persona titles are the authoritative ones from
`docs/personas/USER_PERSONAS.md` / `SME_PERSONAS.md`.

| ID | Persona (authoritative title) | Verdict | Basis / condition |
|---|---|---|---|
| U01 | Administrator / TPM | PASS | CONTROL_LOG/DoD/Project conventions give her the audit trail she administers; GOV PRD codifies approval rights. |
| U02 | Executive | PASS | PRODUCT_GOAL + ROADMAP give outcome visibility; metrics honestly OPEN rather than invented. |
| U03 | Reader | PASS | README index + GLOSSARY + requirements docs suffice for read-only use. |
| U04 | Contributor | CONDITIONAL | Public CONTRIBUTING quickstart absent (CONTRIBUTOR_POLICY covers rules); dependency: Brian decision on public contributing doc. |
| P01 | Principal Technical Program Manager | PASS | Architecture set + diagrams + ADR trail current through Cycle 4; ROADMAP statuses synced this PR. |
| P02 | Senior Program Manager | PASS | ROADMAP/MILESTONES/STATUS/Project #4 now consistent; milestone gates documented. |
| P03 | Senior Engineering Manager | PASS | API_CONTRACTS/DATA_MODEL/AUTHZ_MODEL current; OpenAPI snapshot enforced in CI. |
| P04 | Senior PMO/Governance Director | PASS | CONTROL_LOG append-only + CTRL-IDs + GOV PRD + DoD are exactly her governance surface. |
| P05 | Senior Data Migration Architect | CONDITIONAL | DATA_MODEL docs exist; field-level data dictionary deferred to M04 — recorded in inventory §6. |
| P06 | Senior Business Systems Analyst | CONDITIONAL | Error-handling/UI-form documentation awaits M04 build; current API error contract documented. |
| P07 | Senior Security Architect | CONDITIONAL | SECURITY.md + least-privilege evidence good; threat model explicitly deferred (issue filed) — not hidden. |
| P08 | Senior UX/Accessibility Architect | CONDITIONAL | UI_QUALITY_CHECKLIST honest; WCAG thresholds pending Brian decision (R-16). |
| P09 | Principal AI Development Orchestration Architect | PASS | AI_READINESS.md + AI_SAFETY_TEST_PLAN.md define boundaries; no AI surface shipped. |
| P10 | Principal DevSecOps Architect | PASS | CI workflows, dep pinning, SECURITY.md, disposable-DB guard all documented and enforced. |
| P11 | Senior Open-Source Maintainer | CONDITIONAL | **LICENSE absent** — legal decision reserved to Brian (issue filed); CONTRIBUTING/CoC deferred; cannot recommend reuse until license exists. |
| P12 | Principal Frontend Experience and Interaction Architect | CONDITIONAL | UI-01–17 checklist exists; measurable thresholds pending; UI docs await M04. |
| V01 | Senior TPM Governance Auditor | PASS | GOV PRD AC-01..06 + CONTROL_LOG + TRACEABILITY give verifiable audit criteria. |
| V02 | Senior Data Integrity Architect | CONDITIONAL | DATA_MODEL(+_M02) + integrity tests strong; field-level dictionary deferred to M04. |
| V03 | Senior Application Security Auditor | CONDITIONAL | SECURITY.md covers policy; threat model gap explicitly deferred with issue; negative tests pass. |
| V04 | Senior Accessibility/UX Auditor | CONDITIONAL | A11y checklist defined; no measurable thresholds until Brian approves (R-16); UI not built. |
| V05 | Senior Release Assurance Director | CONDITIONAL | DoD §4 defines release readiness; success metrics/thresholds await Brian decisions; no release exists yet. |

**Tally: PASS 10 · CONDITIONAL 11 · FAIL 0 · NOT YET TESTABLE 0**
(10+11=21, one verdict per persona, authoritative titles.)
Conditions map 1:1 to recorded Brian decisions or deferred
issues (LICENSE, threat model, data dictionary, CONTRIBUTING,
CoC, runbook, retro format, metric/threshold ratification) — no
documentation gap lacks a tracking artifact, and no persona was
failed for absent UI-era artifacts. Review complete for the
current (pre-UI, pre-release) stage; re-review required at M02
closure audit, M04 UI delivery, and M07 release readiness.
