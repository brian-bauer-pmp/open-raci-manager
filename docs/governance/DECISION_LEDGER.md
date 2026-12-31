# OPEN DECISION LEDGER — Open RACI Manager
Version: 0.1 | Status: LIVING — updated each cycle |
Owner: Brian Bauer | Maintainer: Devin | Date: 2026-12-31
Purpose: single owner/date/status view of every decision
reserved to Brian. Devin never decides these; this ledger only
tracks them. Supersedes scattered "OPEN" notes — those remain
in place; this is the index.

| ID | Decision | Owner | Needed by | Status | Evidence / artifact | Blocks |
|---|---|---|---|---|---|---|
| D-01 | LICENSE selection (legal) | Brian | Before public launch / M07 | OPEN — issue #36, R-20 | AGILE_DOCUMENTATION_INVENTORY §8 | Public reuse clarity; P11 CONDITIONAL |
| D-02 | Retention durations + erasure mechanism per data class | Brian (+legal review) | M06 audit build; R-07 | **APPROVED DIRECTION — Option A** (time-based + archival); durations/exceptions/legal specifics OPEN | R-07, AUDIT_RETENTION.md, PRIV-01..04, PRIVACY_RETENTION_PACKET.md | X02 PRIV tests; M06 |
| D-03 | >90-day signatory-grant approver roster + model | Brian | Before any >90d renewal needed | **APPROVED DIRECTION — Option B** (named roster + SoD); approver names/delegation/>90d impl OPEN | G8 residual, R-15, SIGNATORY_GRANT_DECISION_PACKET.md | Long-duration grants (fail-closed today) |
| D-04 | pytest CI required-check promotion + reliability threshold | Brian | NOW — approved DEVIN-019 | **APPLIED — VERIFIED 2026-12-31:** `required_status_checks.contexts` = ["validate","pytest"] on main (Brian applied; Devin token had 404'd 4×). Rollback path remains documented in CI_GATING_PROPOSAL.md | R-18, CI_GATING_PROPOSAL.md | Merge-gate strength |
| D-05 | PRODUCT_GOAL measurable success metrics | Brian | M02 closure or M07 | OPEN — structure approved; candidates listed in PRODUCT_GOAL.md §metrics | DEVIN-017 decision 5 | Goal measurability |
| D-06 | UI quality/performance thresholds (WCAG measures, Core Web Vitals) | Brian | M04 build / M07 release | OPEN — R-16 | UI_QUALITY_CHECKLIST, MILESTONES M07 | UI acceptance, release readiness |
| D-07 | Deployment platform | Brian | M07 (or earlier if M06 ops needs) | OPEN | MILESTONES, inventory §9 | Ops runbook (#39), X03 reassessment |
| D-08 | IdP / KMS vendors | Brian | M06+ (affects crypto-erase Option B) | OPEN | M02_DECISION_PACKAGE §12 | Key management, SSO |
| D-09 | Threat-model timing | Brian | M06 default; may pull earlier | OPEN — issue #37 | SECURITY.md, inventory §6 | Security sign-off depth |
| D-10 | Retrospective format | Brian | M02 closure or quarterly | OPEN — RETROSPECTIVE_TEMPLATE.md drafted PROPOSED | issue #42, PMI matrix row 8 | Lessons-learned capture |
| D-11 | CODE_OF_CONDUCT | Brian | Post-MVP | OPEN — issue #40 | inventory §8 | Community health |
| D-12 | Public CONTRIBUTING.md | Brian | M07 | OPEN — issue #41 | inventory §9 | External contribution |
| D-13 | Backup/recovery runbook | Brian | After D-07 platform | OPEN — issue #39 | inventory §9 | Ops readiness |
| D-14 | CHANGELOG/release-notes process | Brian | First release / M07 | OPEN — issue #38 | inventory §5 | Release traceability |
| D-15 | M02 milestone closure | Brian | After gates/decisions resolve | **DEFERRED (APPROVED)** — M02 stays open until required gates/decisions resolved; audit v0.3 CONDITIONAL GO stands as readiness evidence | DEVIN-017/018/019 audits | Milestone progression |
| D-16 | Real-world accessibility UAT participant recruitment | Brian | M04/M07 | OPEN — noted DEVIN-017 | UAT_PLAN, a11y addendum | UAT evidence authenticity |

| D-17 | M03 format scope (XLSX+ODS vs +CSV vs XLSX-only) | Brian | Before M03 implementation | **APPROVED DIRECTION — XLSX+ODS** (2026-12-31, Brian's DEVIN-024 final corrections); versions + fidelity limits still need acceptance evidence | issue #4, M03_REQUIREMENTS B-01 | REQ-01..04 |
| D-18 | ODS parser library (ezodf vs odfpy vs pandas+odf) | Brian | Before M03 implementation | **CONDITIONAL DIRECTION — prefer odfpy** (2026-12-31); final selection awaits compatibility/security/license review + round-trip tests; NOT a dependency-install approval. Correction: ezodf is MIT (ADR-006), rejected on maintenance; odfpy dual GPL-2.0+/Apache-2.0, Apache-2.0 elected | M03_ARCHITECTURE §6, ADR-006 | REQ-02/17 |
| D-19 | Import file storage location/interface | Brian | M03 implementation | **APPROVED DIRECTION — controlled temporary staging** w/ minimum-necessary access + cleanup (2026-12-31); mechanism/policy details remain design/test decisions; object-storage option still tied to D-07 | M03_REQUIREMENTS B-03 | REQ-23 |
| D-20 | Match-suggestion depth in M03 (records-only vs auto-suggest) | Brian | M03 implementation | **APPROVED DIRECTION — records-only** ingestion/mapping interfaces; interactive reconciliation + user-confirmed match workflow remain M05; never auto-accept ambiguous matches (2026-12-31) | #17 (M05), M03_REQUIREMENTS B-04 | REQ-11/12 |
| D-21 | Upload resource-limit defaults (size/rows/cols/timeout) | Brian | M03 implementation | **PROPOSED ONLY — 10MB/50k rows are candidate defaults, NOT approved** (2026-12-31); feasibility + threat/resource testing required; Brian final approval before implementation | SECURITY_SCALABILITY P-targets; D-06 adjacent | REQ-21/28 |
| D-22 | Retention of uploaded source import files | Brian (+legal) | Before production imports | **OPEN / BLOCKED FOR PRODUCTION** — fail closed for production imports pending #51 + legal/privacy review (2026-12-31); synthetic fixture-based design/tests may proceed | #51, PRIVACY_RETENTION_PACKET | REQ-22, PRIV-01..04 |

**Rule:** status changes require Brian's written decision +
CONTROL_LOG entry. Devin updates Status/Evidence columns only.
