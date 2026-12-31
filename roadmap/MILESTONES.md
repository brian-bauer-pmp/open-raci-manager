# MILESTONES — Open RACI Manager

Milestone definitions. No dates assigned; dates require Brian's
prioritization. Status mirrors GitHub Milestones where created.

## M01: Repository Governance

**Status:** CLOSED 2026-12-31 — PR #8 merged (9c355b5), validate PASS, baseline on `main`.

**Goal:** Establish governance, documentation, tracking, and CI.

**Deliverables:**
- Governance docs (`docs/governance/`).
- Requirements/architecture/persona/testing docs (drafts).
- Roadmap and project logs.
- GitHub Issues, Milestones, Project board.
- Branch protection recommendations/enforcement.
- Automated repo validation checks.

**Exit criteria:** PR merged by Brian; checks green; tracking live.
Acceptance evidence tracked in
`docs/testing/MILESTONE_ACCEPTANCE_LEDGER.md`; completion policy in
`docs/governance/MILESTONE_COMPLETION_POLICY.md`. M01 closed by
Brian 2026-12-30; verified merged 2026-12-31.

## M02: Architecture and Data Model

**Goal:** Finalize approved architecture and data model; deliver
foundation implementation Cycle 1.

**Status:** **CLOSED 2026-12-31** — Brian-authorized via
DEVIN-023 after evidence reconciliation (PR #55 merged
9f3e7ba; protection verified [validate,pytest]; 13 issues
closed with acceptance comments; milestone #2 state=closed,
18 closed / 0 open; RETRO-001 recorded). Historical status:
PLANNING COMPLETE + IMPLEMENTATION CYCLES 1–4 merged
(PRs #24–#34); Q1–Q10 + D1–D5 + P1–P7/RPO/RTO + G1–G9 approved
(DEVIN-009/010/011); all 16 doc dispositions ratified
(DEVIN-022). Carry-forward (not M02 scope): retention
durations #51, approver roster #52, LICENSE #36, threat model
#37, platform D-07, metrics D-05, UI thresholds D-06 — all
tracked to future milestones.

**Deliverables:** approved ARCHITECTURE.md, DATA_MODEL.md,
API_STANDARDS.md; ADRs; stack decision (ADR-005 proposed).
Tracked as issues #9–#23 (see project/ISSUE_LOG.md M02 backlog).

**Exit criteria:** Brian approves architecture set; ADRs recorded.

## M03: Spreadsheet Integration

**Goal:** Import RACI data from agreed spreadsheet formats.

**Deliverables:** import module, format specs, ingestion tests,
error reporting.

## M04: RACI GUI

**Goal:** Usable web UI for matrix management per persona.

**Deliverables:** frontend + API for CRUD, versioning, persona
authorization, WCAG 2.2 AA conformance, P12 UI quality gates
(visual regression, responsive/cross-browser, interaction E2E,
design-system consistency — see TESTING_ARCHITECTURE.md).

## M05: Matching and Reconciliation

**Goal:** Suggested matches with mandatory human confirmation.

**Deliverables:** matching module, reconciliation workflow,
match audit trail.

## M06: Governance and Audit

**Goal:** Immutable audit and ownership-transfer sign-off.

**Deliverables:** audit module, transfer workflow, immutability
enforcement, audit query UI/API.

## M07: Integrated MVP

**Goal:** Integrated, tested, UAT-approved MVP.

**Deliverables:** integrated build, full T1–T3 + UAT evidence,
release notes, Brian sign-off, measured Core Web Vitals (LCP/INP/
CLS) against approved thresholds + task-based usability evidence
(P12).
