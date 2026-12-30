# MILESTONES — Open RACI Manager

Milestone definitions. No dates assigned; dates require Brian's
prioritization. Status mirrors GitHub Milestones where created.

## M01: Repository Governance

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
`docs/governance/MILESTONE_COMPLETION_POLICY.md`. M01 remains open
pending Brian's approval.

## M02: Architecture and Data Model

**Goal:** Finalize approved architecture and data model.

**Status:** PLANNING — Q1–Q10 directionally approved by Brian
(DEVIN-009); docs revised on `m02/architecture-planning`; remaining
sub-decisions open (retention durations, perf numbers, quorum
default, platform). Implementation NOT authorized.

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
authorization, WCAG 2.2 AA conformance.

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
release notes, Brian sign-off.
