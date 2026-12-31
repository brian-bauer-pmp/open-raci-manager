# PERSONA COVERAGE MATRIX — Open RACI Manager

Version: 0.2 | Status: APPROVED baseline — Brian's DEVIN-017
written decisions (2026-12-31), recorded via PR #44 merge
(0558c9d) and DEVIN-017 handoff instructions | Owner: Brian
Bauer | Maintainer: Devin | Audience: Brian, Devin, reviewers
Last review: 2026-12-31 | Source of truth: this file is the
canonical readable companion; `PERSONA_COVERAGE_MATRIX.xlsx`
is the workbook form — the two are parity-tested by
`scripts/check_persona_matrix_parity.py` and must be updated
together. Linked requirements: GOVERNANCE_PRD FR-07;
DEVIN-016/017 instructions. Change history: v0.1 bundle
baseline (working titles); v0.2 reconciled to authoritative
titles, X02 activated as 22nd persona, X01/X04 merged, X03
deferred (DEVIN-017).

**Panel status:** 22 active personas — U01–U04,
P01–P12, V01–V05 (historical, verdicts preserved) + **X02
Privacy and Data Lifecycle Reviewer** (activated
DEVIN-017, verdict NOT YET REVIEWED). X01/X03/X04 are
candidate/archive records, NOT active personas.


## Sheet: Coverage Matrix

| ID | Persona / perspective | Panel | Status | Product & Agile | RACI Workflow | Data & Migration | Architecture & API | Security & Privacy | UI & Accessibility | Testing & Evidence | Release & Operations | Governance & Risk | Unique contribution / open question | Evidence source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U01 | Administrator / TPM | User | Active | S | P |  |  |  | S |  |  | Admin flows, scoped-U01 coverage, denial auditing, full audit visibility | Admin flows and full audit visibility | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| U02 | Executive | User | Active | P | S |  |  |  | S |  |  | Executive summary/decision view; preferences via /me | Executive summary and decisions | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| U03 | Reader | User | Active |  | P |  |  | S | S |  |  | Read-only tenant isolation; no-leak 404s | Read-only and tenant isolation | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| U04 | Contributor | User | Active |  | P |  |  | S | S |  |  | Own-draft scoped editing; designated-signatory independence | Draft edits and designated sign-off | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P01 | Principal Technical Program Manager | SME | Active |  |  |  |  |  |  |  |  | Governance/milestone acceptance criteria; traceability integrity | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P02 | Senior Program Manager | SME | Active |  |  |  | P |  |  |  |  | User journeys, UAT scenarios, rollout readiness | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P03 | Senior Engineering Manager | SME | Active |  |  |  | P |  |  |  |  | Architecture boundaries, module cohesion, data-model integrity | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P04 | Senior PMO/Governance Director | SME | Active |  | P |  |  |  |  | S |  | PMO/governance: approval chains, audit completeness, X01 agile-coaching scope merged here | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P05 | Senior Data Migration Architect | SME | Active |  |  | P |  |  |  |  |  | Spreadsheet import/reconciliation fidelity; X04 practitioner evidence scope merged here | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P06 | Senior Business Systems Analyst | SME | Active |  |  |  | P |  |  |  |  | Requirements completeness, acceptance-criteria quality, error contracts | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P07 | Senior Security Architect | SME | Active |  |  |  |  | P |  | S |  | Security boundaries, authz coverage, threat-model ownership (threat model deferred, issue #37) | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P08 | Senior UX/Accessibility Architect | SME | Active |  |  |  |  |  | P | S |  | WCAG 2.2 AA design path, themes/fonts, keyboard/SR flows | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P09 | Principal AI Development Orchestration Architect | SME | Active |  |  |  |  | P |  |  |  | AI boundaries: disabled-by-default, human authorization, AI audit trail | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P10 | Principal DevSecOps Architect | SME | Active |  |  |  |  |  |  | P |  | CI/CD integrity, branch protection, deployment safety; provisional SRE coverage pending X03 reassessment | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P11 | Senior Open-Source Maintainer | SME | Active |  |  |  |  |  |  |  | P | Dependency/license hygiene, maintenance risk (R-20 LICENSE tracked separately) | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| P12 | Principal Frontend Experience and Interaction Architect | SME | Active |  |  |  |  |  | P | S |  | Frontend quality gates UI-01..17, design-system consistency, Web Vitals | Confirm official scope and distinct accountability | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| V01 | Senior TPM Governance Auditor | Validator | Active |  |  |  |  |  |  |  |  | Independent governance/evidence audit | Independent evidence and acceptance | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| V02 | Senior Data Integrity Architect | Validator | Active |  |  |  | P |  |  |  |  | Data integrity: immutability, reconciliation, concurrent-change detection | Independent evidence and acceptance | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| V03 | Senior Application Security Auditor | Validator | Active |  |  |  |  |  |  | P |  | Independent appsec: authz enforcement, negative tests, injection surfaces | Independent evidence and acceptance | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| V04 | Senior Accessibility/UX Auditor | Validator | Active |  |  |  |  |  | P |  |  | Independent WCAG 2.2 AA audit, AT testing | Independent evidence and acceptance | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| V05 | Senior Release Assurance Director | Validator | Active |  |  |  |  |  |  | P |  | Release assurance: milestone evidence completeness, UAT authenticity, thresholds | Independent evidence and acceptance | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| X01 | Agile Product & Delivery Coach | Candidate (merged) | Merged into P04 | P |  |  |  |  |  |  |  | ARCHIVED — merged into P04 (agile product value, DoD, flow coaching) | Is PMBOK tailoring, Product Goal and DoD adequate? | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| X02 | Privacy and Data Lifecycle Reviewer | SME | Active — approved DEVIN-017 |  |  | S |  | P |  |  |  | Privacy/data lifecycle: minimization, retention/deletion (R-07), audit access, exports, data inventory, AI-data boundaries — ACTIVE 22nd persona | Are retention, deletion and personal-data controls explicit? | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| X03 | Release & Site Reliability Reviewer | Candidate (deferred) | Deferred — platform decision |  |  |  |  | S |  | S | P | DEFERRED — operational reliability/recovery; provisionally covered by P10/V05 until platform decision | Are backup, restore, rollback and incident readiness covered? | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |
| X04 | Spreadsheet Migration & Data Quality Practitioner | Candidate (merged) | Merged into P05 |  | S | P |  |  |  | S |  | ARCHIVED — merged into P05 (real-file migration/data-quality evidence) | Can real XLSX/ODS records migrate without corrupting history? | Reconciled vs USER_PERSONAS.md/SME_PERSONAS.md; Brian decisions DEVIN-017 (2026-12-31); PR #44 merge 0558c9d |

## Sheet: Gap Decisions

| Candidate | Potential overlap | Distinct gap | Devin disposition | Evidence / source | Brian approval | Linked issue / control ID |
|---|---|---|---|---|---|---|
| X01 | P04 (PMO/Governance) + P01/P02/V05 already cover agile product value, DoD, milestone gates | Agile product value and delivery coaching | MERGE into P04 review criteria | APPROVED — Brian DEVIN-017 decision 3 | DEVIN-017 handoff instructions; PERSONA_COVERAGE_GAP_ANALYSIS.md | CTRL-012 / issue #43 |
| X02 | P07 security + V03 appsec cover security; V02 integrity; no privacy-lifecycle owner | Privacy retention and data lifecycle | ADD as active 22nd persona X02 | APPROVED — Brian DEVIN-017 decision 2 | DEVIN-017 handoff; SME_PERSONAS.md X02 definition | CTRL-012 / issue #43 |
| X03 | P10 DevSecOps + V05 release assurance cover CI/release; SRE scope premature (no platform/runbook) | Operational reliability and recovery | DEFER — reassess at deployment-platform decision; provisionally covered by P10/V05 | APPROVED — Brian DEVIN-017 decision 3 | DEVIN-017 handoff; issue backlog | CTRL-012 / issue #43 |
| X04 | P05 Data Migration Architect already owns import/reconciliation + real-file evidence | Real-world migration and data quality practitioner | MERGE into P05 evidence requirements | APPROVED — Brian DEVIN-017 decision 3 | DEVIN-017 handoff; PERSONA_COVERAGE_GAP_ANALYSIS.md | CTRL-012 / issue #43 |

## Sheet: Read Me

| Persona Coverage Matrix \| Open RACI Manager \| v0.1 |
|---|
| Existing panel: 22 active (U01-U04, P01-P12, V01-V05, X02). Archived candidates: X01 (merged->P04), X03 (deferred), X04 (merged->P05). |
| P = primary coverage; S = supporting coverage; blank = not assigned. Reconciled to authoritative titles in USER_PERSONAS.md / SME_PERSONAS.md. |
| X02 activated per Brian's DEVIN-017 written decisions (2026-12-31). X01/X03/X04 remain candidate/archive records, not active personas. |
| Update this matrix each Devin cycle with evidence, decisions, tests, risk IDs and Brian approval references. |
| This workbook is a planning/tracking artifact, not evidence of completed user acceptance testing. Simulated reviews are not UAT. |
| Version 0.2 — reconciled + X02 activated, DEVIN-017, 2026-12-31. Canonical companion: PERSONA_COVERAGE_MATRIX.md (parity-tested). |
