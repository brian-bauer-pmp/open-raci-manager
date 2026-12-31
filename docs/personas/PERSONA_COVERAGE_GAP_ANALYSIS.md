# PERSONA COVERAGE GAP ANALYSIS — Open RACI Manager
Version: 0.2 | Status: APPROVED — Brian's DEVIN-017 written decisions (2026-12-31): X02 activated (22nd persona), X01/X04 merged, X03 deferred |
Owner: Brian Bauer | Maintainer: Devin | Audience: Brian, Devin,
reviewers | Last review: 2026-12-31 (creation)
Source of truth for persona-panel coverage decisions (this file);
persona definitions remain in USER_PERSONAS.md / SME_PERSONAS.md.
Linked requirements: GOVERNANCE_PRD FR-07; DEVIN-016 persona
expansion addendum. Change history: v0.1 initial (DEVIN-016).

## Authoritative baseline (unchanged)

The active panel remains the original **21 personas**:
U01–U04 (USER_PERSONAS.md), P01–P12 + V01–V05 (SME_PERSONAS.md).
Historical verdicts in PERSONA_REVIEW_REGISTER.md and
UI_QUALITY_CHECKLIST.md are preserved; this analysis proposes
additions only — nothing is activated without Brian's approval.

## Candidate evaluation

| Proposed ID | Candidate | Overlap with existing panel | Unique decision rights / risk coverage | Verdict |
|---|---|---|---|---|
| X01 | Agile Product / Delivery Coach | **High** — P01 (TPM governance, milestone criteria), P02 (delivery/UAT), P04 (PMO governance), V05 (release gates) already cover value delivery, backlog ordering, DoD, and milestone gates | Coaching/ceremony-reduction is a facilitation stance, not an independent review gate; PMBOK tailoring decisions are explicitly reserved to Brian (PMI_AGILE_ALIGNMENT_MATRIX §tailoring decisions) | **MERGE** — absorb "backlog ordering, DoD coherence, flow/iteration feedback" into P04 review criteria at next persona-doc revision; no new ID |
| X02 | Privacy and Data Lifecycle Reviewer | **Partial** — P07 (security/threat modeling) and V03 (appsec audit) cover security; V02 covers data integrity; R-07 (retention vs immutability/GDPR) is OPEN with no dedicated owner | Data minimization, retention/deletion policy, personal-data inventory, export handling, privacy-specific acceptance tests — no existing persona owns privacy lifecycle as a distinct discipline | **ADD (provisional)** — genuinely missing perspective; see full definition below |
| X03 | Release / Site Reliability Reviewer | **High** — P10 (DevSecOps: CI/CD, deployment safety) + V05 (release assurance/UAT gates) cover pipeline and release gates | Backup/restore drills, observability, incident recovery — real SRE scope, but premature: no deployment platform chosen, no ops runbook (issue filed), no production environment | **DEFER** — revisit when deployment platform is decided (M07 or earlier); absorb backup/restore/observability criteria into P10 scope at that time rather than adding an ID |
| X04 | Spreadsheet Migration and Data Quality Practitioner | **High** — P05 (Data Migration Architect) already owns import design, format specs, reconciliation fidelity and requires "sample-file test results" as evidence; V02 owns integrity | "Practitioner doing real-file QA" is an evidence requirement, not a separate expertise — P05's acceptance criteria already demand real-world file testing and negative import cases | **MERGE** — strengthen P05 evidence requirement at M03 to include real legacy XLSX/ODS fixtures (already implied); no new ID |

## Proposed activation (superseded — Brian approved; see RESOLVED)

- **Recommended: ADD X02 only → proposed active panel = 22**
  (21 historical + X02 Privacy and Data Lifecycle Reviewer).
- X01/X04 merge into existing personas' criteria (doc edits only
  if Brian approves); X03 deferred pending platform decision.
- If Brian approves X02 activation: adopt stable ID `X02`,
  add definition to SME_PERSONAS.md (or a new section), update
  PERSONA_REVIEW_REGISTER (new panel column, preserving all
  historical 21-persona rows), PERMISSIONS.md if the persona
  gains app permissions (expected: none — reviewer-only),
  TRACEABILITY.md, TEST_CASES/TEST_PLAN mappings, validators if
  ID patterns require, CONTROL_LOG, and Project #4.
- Until Brian approves, X02 remains **PROVISIONAL / NOT
  ACTIVATED** — reviews below are simulated analyses, not panel
  verdicts.

## X02 definition (activated DEVIN-017 — authoritative text in SME_PERSONAS.md)

- **ID:** X02 (active)
- **Title:** Privacy and Data Lifecycle Reviewer
- **Purpose:** independently assess whether personal data in RACI
  matrices (names, assignments, comments) is minimized,
  retained/deleted per policy, exportable only under control,
  and auditable — closing the gap between security (P07/V03)
  and integrity (V02).
- **Expertise:** 15+ yrs privacy engineering/GDPR-style data
  lifecycle, records management, data-protection impact
  assessment.
- **Independence:** reviewer-only; no implementation authority;
  findings go to Brian for risk acceptance.
- **User scenarios:** data-subject access/export requests;
  retention expiry vs immutable-history conflict (R-07);
  offboarding/removal of a person's data across versions and
  audit logs; spreadsheet import containing personal data.
- **Requirements reviewed:** NFR privacy/data-protection
  requirements (to be enumerated at activation), AUDIT_RETENTION
  decisions, export/import surfaces (M03/M05), /me preferences.
- **Acceptance tests (future):** retention-deletion vs
  immutability evidence; export authorization tests; personal-
  data inventory completeness; import PII handling review.
- **Risk categories:** privacy breach, unlawful retention,
  uncontrolled export, audit-log exposure of personal data.
- **Authority limits:** recommends; cannot approve retention
  periods, cannot waive R-07, cannot close privacy findings.
- **Five Whys approach:** trace each privacy gap to root
  governance cause (missing policy vs missing control vs
  missing test) before recommending remediation.
- **Verdict rubric:** PASS / CONDITIONAL / FAIL / NOT YET
  TESTABLE, same semantics as the 21-persona panel.
- **Milestone triggers:** doc review now (simulated); active
  gates at M03 (import PII), M06 (retention/audit), M07 (release
  privacy sign-off).

## Simulated reviews of DEVIN-016 documentation set

SIMULATED — not UAT, not panel verdicts (X-panel not activated).

| Candidate | Scope reviewed | Verdict | Findings / evidence |
|---|---|---|---|
| X01 | PRODUCT_GOAL.md, DEFINITION_OF_DONE.md, PMI_AGILE_ALIGNMENT_MATRIX.md, ROADMAP/MILESTONES | PASS (simulated) | Value/DoD/flow concerns are coherent; tailoring decisions correctly escalated to Brian rather than assumed. No unnecessary ceremony added. |
| X02 | SECURITY.md, AUDIT_RETENTION.md, RISK_REGISTER (R-07), inventory §8/§9 | CONDITIONAL (simulated) | Retention durations still OPEN (R-07); no personal-data inventory exists; export/deletion paths undefined pre-M03/M05. Confirms the gap is real — supports ADD recommendation. |
| X03 | CI workflows, DoD §4, inventory §9 (runbook gap) | NOT YET TESTABLE (simulated) | No deployment platform, no runbook, no production env — SRE review impossible; DEFER verdict consistent. |
| X04 | SPREADSHEET_SPEC.md, TEST_PLAN, P05 criteria | NOT YET TESTABLE (simulated) | M03 import not built; cannot validate real-file round-trip. Confirms MERGE (coverage exists via P05) rather than ADD. |

## Optional real-world accessibility participant

Recorded per addendum: a **real accessibility participant** is a
future UAT recruit for M04/M07 — evidence gate, not a simulated
persona. P08/V04 already own accessibility review; WCAG 2.2 AA
remains the standard. No action now; revisit at M04 UAT planning.
Decision required: Brian confirms whether to budget/recruit for
this at M04.

## Brian decisions — RESOLVED (DEVIN-017, 2026-12-31)

1. **X02 activation: APPROVED** — Privacy and Data Lifecycle
   Reviewer is the active 22nd persona (stable ID X02; definition
   in SME_PERSONAS.md; verdict begins NOT YET REVIEWED).
2. **X01/X04 MERGE: APPROVED** — scopes absorbed into P04/P05
   (recorded in PERSONA_COVERAGE_MATRIX v0.2).
3. **X03 DEFER: APPROVED** — reassess at deployment-platform
   decision; provisionally covered by P10/V05.
4. **Real-world a11y participant: noted** — remains a future
   M04/M07 UAT recruitment decision, not a simulated persona.

Outcome recorded in PERSONA_COVERAGE_MATRIX.xlsx/.md (v0.2,
parity-tested) and PERSONA_REVIEW_REGISTER.md v0.4.
