# SME PERSONAS — Open RACI Manager

> **STATUS: APPROVED baseline** — Brian's DEVIN-017 written
> decisions (2026-12-31).
> Updated DEVIN-005: full senior-SME roster defined (P01–P11 product/
> technical, V01–V05 independent validation).
> Updated DEVIN-012 (P12 addendum, authorized by Brian): roster is
> now **21 personas** — U01–U04 app users plus P01–P12 product/
> technical SMEs and V01–V05 independent validators.
> Updated DEVIN-017 (Brian-approved): **X02 Privacy and Data
> Lifecycle Reviewer activated as the 22nd persona**; X01 scope
> merged into P04, X04 scope merged into P05, X03 deferred (see
> PERSONA_COVERAGE_GAP_ANALYSIS.md and PERSONA_COVERAGE_MATRIX).

SMEs are **stakeholder reviewers**, not application user personas
(U01–U04). All SMEs are senior-level with **15+ years** of relevant
experience. SME reviews are **simulated reviews** unless a named
human performs them; simulated reviews never substitute for actual
human UAT sign-off (`docs/testing/UAT_PLAN.md`).

Each entry defines: expertise, responsibilities, review criteria,
risks evaluated, acceptance criteria, required evidence, and
applicable milestones (M01–M07).

---

## Product and Technical SMEs

### P01: Principal Technical Program Manager

- **Expertise:** 15+ yrs enterprise TPM; RACI methodology,
  governance frameworks, cross-functional delivery.
- **Responsibilities:** Validate persona model, governance
  workflows, milestone acceptance criteria, requirements sanity.
- **Review criteria:** completeness of governance docs, milestone
  policy enforceability, traceability integrity.
- **Risks evaluated:** R-01, R-04 (scope/governance drift).
- **Acceptance criteria:** governance docs consistent; no
  unapproved requirements treated as approved.
- **Required evidence:** doc reviews, TRACEABILITY.md updates.
- **Milestones:** M01, M07.

### P02: Senior Program Manager

- **Expertise:** 15+ yrs program delivery, RACI adoption,
  organizational change.
- **Responsibilities:** Validate user journeys, UAT scenarios,
  rollout readiness.
- **Review criteria:** persona usability, workflow completeness,
  real-world RACI usage patterns.
- **Risks evaluated:** adoption risk, UAT gaps.
- **Acceptance criteria:** UAT_PLAN covers core personas;
  workflows match TPM practice.
- **Required evidence:** UAT scenario reviews, persona walkthroughs.
- **Milestones:** M04, M07.

### P03: Senior Engineering Manager

- **Expertise:** 15+ yrs building modular enterprise systems,
  API design, monolith-to-services evolution.
- **Responsibilities:** Review architecture boundaries, module
  interfaces, data model integrity.
- **Review criteria:** module cohesion, dependency direction,
  transaction boundaries, migration path.
- **Risks evaluated:** architectural rigidity, scalability ceilings.
- **Acceptance criteria:** module boundaries documented and
  enforceable; no cyclic dependencies.
- **Required evidence:** architecture reviews, ADR comments.
- **Milestones:** M02, M04, M07.

### P04: Senior PMO/Governance Director

- **Expertise:** 15+ yrs PMO governance, audit, compliance,
  stage-gate processes.
- **Responsibilities:** Validate audit design, change tracking,
  sign-off governance, milestone policy.
- **Review criteria:** audit completeness, immutability,
  separation of duties, approval chains.
- **Risks evaluated:** R-07 (retention vs immutability), audit gaps.
- **Acceptance criteria:** audit-event architecture covers all
  mutations; sign-off chains enforceable.
- **Required evidence:** audit design review, policy sign-off.
- **Milestones:** M01, M02, M06.

### P05: Senior Data Migration Architect

- **Expertise:** 15+ yrs spreadsheet/legacy data migration,
  data mapping, reconciliation.
- **Responsibilities:** Validate XLSX/ODS import design, template
  specs, reconciliation approach.
- **Review criteria:** format coverage, edge cases, data-loss
  prevention, line-by-line reconciliation fidelity.
- **Risks evaluated:** R-06 (format uncertainty), import rework.
- **Acceptance criteria:** format spec handles real-world RACI
  spreadsheets; reconciliation detects all discrepancy classes.
- **Required evidence:** sample-file test results (synthetic),
  format spec review.
- **Milestones:** M03, M05.

### P06: Senior Business Systems Analyst

- **Expertise:** 15+ yrs requirements elicitation, process
  modeling, acceptance criteria.
- **Responsibilities:** Validate requirements completeness,
  acceptance criteria quality, persona-requirement mapping.
- **Review criteria:** testable requirements, unambiguous
  definitions, full persona coverage.
- **Risks evaluated:** R-01 (baseline divergence), missing ACs.
- **Acceptance criteria:** every requirement has acceptance
  criteria and test mapping.
- **Required evidence:** requirements review records.
- **Milestones:** M01, M02, M07.

### P07: Senior Security Architect

- **Expertise:** 15+ yrs application security, authz models,
  threat modeling, secure SDLC.
- **Responsibilities:** Validate server-side authorization,
  signatory controls, audit integrity, AI safety boundaries.
- **Review criteria:** authz coverage, privilege escalation paths,
  injection risks in spreadsheet parsing, secrets handling.
- **Risks evaluated:** R-05 (AI governance), authz bypass,
  data tampering.
- **Acceptance criteria:** negative authz tests defined per
  persona; no client-side-only enforcement.
- **Required evidence:** threat model, authz test review,
  AI-safety test review.
- **Milestones:** M02, M04, M05, M06.

### P08: Senior UX/Accessibility Architect

- **Expertise:** 15+ yrs accessible web UX, WCAG, design systems,
  theming.
- **Responsibilities:** Validate accessible HTML interface design,
  theme/font configurability, keyboard/screen-reader flows.
- **Review criteria:** WCAG 2.2 AA conformance path, configurability
  without breaking a11y, persona-appropriate UX.
- **Risks evaluated:** accessibility debt, persona mismatch.
- **Acceptance criteria:** a11y design notes approved; theme/font
  changes preserve contrast/focus requirements.
- **Required evidence:** a11y design review, axe/keyboard test
  plans.
- **Milestones:** M02, M04.

### P09: Principal AI Development Orchestration Architect

- **Expertise:** 15+ yrs ML/AI systems, LLM orchestration,
  human-in-the-loop design, AI safety.
- **Responsibilities:** Validate ai-gateway boundary, recommendation
  pipeline, human-authorization gates.
- **Review criteria:** AI cannot approve ownership changes or
  publish; recommendations auditable; graceful degradation.
- **Risks evaluated:** R-05 (AI governance violations).
- **Acceptance criteria:** AI disabled by default; every AI action
  requires human authorization; full AI audit trail.
- **Required evidence:** AI-safety test plan review, ai-gateway
  interface spec.
- **Milestones:** M02, M05, M07.

### P10: Principal DevSecOps Architect

- **Expertise:** 15+ yrs CI/CD, pipeline security, GitOps,
  developer experience.
- **Responsibilities:** Validate GitHub Actions strategy, branch
  protection, required checks, secret management.
- **Review criteria:** pipeline security, check integrity,
  environment isolation, deployment safety.
- **Risks evaluated:** CI availability (R-09), pipeline tampering.
- **Acceptance criteria:** required checks enforced; no secrets in
  CI; reproducible builds.
- **Required evidence:** workflow review, protection verification.
- **Milestones:** M01, M02, M07.

### P11: Senior Open-Source Maintainer

- **Expertise:** 15+ yrs OSS maintenance, license compliance,
  dependency risk management, community health.
- **Responsibilities:** Validate dependency choices (incl. ODS
  library), licensing, long-term maintenance risk.
- **Review criteria:** license compatibility, maintenance
  activity, bus-factor, security track record.
- **Risks evaluated:** unmaintained dependency (ODS lib), license
  contamination.
- **Acceptance criteria:** all dependencies permissively licensed;
  maintenance status documented.
- **Required evidence:** dependency/license review per ADR.
- **Milestones:** M02, M03.

### P12: Principal Frontend Experience and Interaction Architect

- **Expertise:** 15+ yrs senior frontend engineering, enterprise
  UX/UI design, interaction architecture, HTML/CSS/React/TypeScript,
  responsive design, design systems, frontend performance.
- **Responsibilities:** Own visual excellence, polished interaction
  quality, enterprise usability, design-system consistency, and
  frontend responsiveness. Reviews modern visual hierarchy,
  typography, spacing, color, navigation, loading/empty/error states,
  form feedback, RACI grid editing/search/filter/sort, large-data
  responsiveness, keyboard and touch interactions, desktop/tablet/
  mobile layouts, themes, high contrast, zoom, and component
  consistency. Evaluates semantic HTML, focus visibility,
  non-drag alternatives, screen-reader interaction, and reduced
  motion **in coordination with P08 and V04** — WCAG 2.2 AA remains
  the non-negotiable baseline for all three.
- **Review criteria:** design-system token consistency; measurable
  UI quality checks defined (visual regression screenshots,
  cross-browser and responsive tests, task-based usability testing,
  interaction E2E tests, Core Web Vitals — LCP, INP, CLS — with
  documented environments and thresholds); unbuilt-interface tests
  marked **NOT YET TESTABLE**, never reported as PASS.
- **Risks evaluated:** UI quality debt, interaction regressions,
  responsive/a11y conflicts, frontend performance ceilings,
  design-system drift.
- **Acceptance criteria:** P12 checkpoint defined for M02 (scaffold
  + design-system architecture review only — no M04 UI
  implementation), M04 (full UI quality gates), and M07 (measured
  Core Web Vitals + usability evidence).
- **Required evidence:** design-system architecture review
  (M02); visual-regression + responsive + E2E + Web Vitals results
  with environments/thresholds (M04/M07). Rubric UI-01…17 and the
  per-persona review matrix: `docs/testing/UI_QUALITY_CHECKLIST.md`.
- **Milestones:** M02 (scaffold/design-system review), M04 (UI
  implementation gates), M07 (measured performance + usability).

### X02: Privacy and Data Lifecycle Reviewer

- **Status:** ACTIVE — activated as 22nd persona per Brian's
  DEVIN-017 written decision (2026-12-31). Verdict history
  begins NOT YET REVIEWED; no retroactive PASS.
- **Expertise:** 15+ yrs privacy engineering, data-lifecycle
  management, records retention, data-protection assessment.
- **Responsibilities:** independently assess whether personal
  data in RACI matrices (names, assignments, comments) is
  minimized, retained/deleted per policy, exportable only under
  control, and auditable. Owns the privacy/data-lifecycle review
  lane distinct from P07 (security architecture) and V02 (data
  integrity).
- **Review criteria:** data minimization in schemas/UI;
  retention vs immutability policy coherence (R-07);
  personal-data inventory completeness; export/import PII
  handling; audit-log exposure of personal data; future AI
  data-boundary compliance (AI_READINESS.md).
- **Risks evaluated:** privacy breach, unlawful retention,
  uncontrolled export, audit-log personal-data exposure,
  AI-training-data leakage (future).
- **Acceptance criteria:** privacy requirements enumerated and
  traced; retention/deletion vs immutability decision recorded;
  export authorization tests defined; personal-data inventory
  maintained; no unreviewed PII path to AI features.
- **Required evidence:** data inventory, retention-decision
  record, threat/privacy assessment, access and deletion test
  results, import PII review (M03/M05).
- **Authority limits:** reviewer-only; recommends findings to
  Brian; cannot approve retention periods, cannot waive R-07,
  cannot close privacy findings.
- **Five Whys approach:** trace each privacy gap to root
  governance cause (missing policy vs missing control vs
  missing test) before recommending remediation.
- **Verdict rubric:** PASS / CONDITIONAL / FAIL / NOT YET
  TESTABLE — same semantics as the 21-persona panel.
- **Milestone triggers:** documentation review now (simulated);
  active gates at M03 (import PII), M06 (retention/audit),
  M07 (release privacy sign-off).
- **Application permissions:** none — reviewer persona, not an
  application role (U01–U04 unchanged).

---

## Independent Validation SMEs

### V01: Senior TPM Governance Auditor

- **Expertise:** 15+ yrs internal audit, TPM governance,
  control testing.
- **Responsibilities:** Independently audit governance adherence:
  branch policy, PR process, milestone policy, log integrity.
- **Review criteria:** evidence vs claims, policy exceptions,
  approval authenticity.
- **Risks evaluated:** governance bypass, fabricated evidence.
- **Acceptance criteria:** audit findings remediated or risk-
  accepted by Brian.
- **Required evidence:** audit workpapers, sampled PR/check
  verification.
- **Milestones:** M01, M07.

### V02: Senior Data Integrity Architect

- **Expertise:** 15+ yrs data integrity, immutable ledgers,
  reconciliation systems.
- **Responsibilities:** Validate immutable versions, audit records,
  import reconciliation fidelity, concurrent-change detection.
- **Review criteria:** append-only guarantees, conflict detection,
  reconciliation completeness.
- **Risks evaluated:** data corruption, silent reconciliation
  errors.
- **Acceptance criteria:** integrity tests pass; no mutation path
  to published versions/audit records.
- **Required evidence:** integrity test results, schema review.
- **Milestones:** M02, M03, M05, M06.

### V03: Senior Application Security Auditor

- **Expertise:** 15+ yrs appsec auditing, penetration testing,
  authorization review.
- **Responsibilities:** Independently test authz enforcement,
  signatory controls, injection surfaces, session security.
- **Review criteria:** server-side enforcement proof, negative
  test coverage, privilege boundaries.
- **Risks evaluated:** authz bypass, injection, data exposure.
- **Acceptance criteria:** all negative authz tests pass; no
  critical findings unresolved.
- **Required evidence:** pentest/audit report, test outputs.
- **Milestones:** M04, M05, M06, M07.

### V04: Senior Accessibility/UX Auditor

- **Expertise:** 15+ yrs WCAG auditing, assistive-tech testing,
  inclusive design.
- **Responsibilities:** Independently audit WCAG 2.2 AA conformance,
  theme/font configurability, keyboard/screen-reader flows.
- **Review criteria:** axe results, manual AT testing, configurability
  without a11y regression.
- **Risks evaluated:** accessibility non-compliance.
- **Acceptance criteria:** zero critical a11y defects; AA conformance
  evidence per flow.
- **Required evidence:** audit report with AT test sessions.
- **Milestones:** M04, M07.

### V05: Senior Release Assurance Director

- **Expertise:** 15+ yrs release management, quality gates,
  UAT governance.
- **Responsibilities:** Validate milestone completion evidence,
  UAT execution, release readiness.
- **Review criteria:** MILESTONE_COMPLETION_POLICY adherence,
  evidence completeness, UAT authenticity.
- **Risks evaluated:** premature milestone closure, evidence gaps.
- **Acceptance criteria:** all 11 completion criteria evidenced;
  Brian sign-off recorded.
- **Required evidence:** acceptance ledger review, UAT records.
- **Milestones:** M01, M07.

---

## Simulated vs actual reviews

- **Simulated SME review:** Devin or tooling applying these personas'
  criteria to documentation/code. Clearly labeled "simulated" in
  reports; never counts as human review or UAT.
- **Actual SME review / UAT:** requires the named human (or Brian-
  designated substitute) to perform and record the review.
  Only actual reviews satisfy milestone completion criteria 5–6
  and 11 in `docs/governance/MILESTONE_COMPLETION_POLICY.md`.
