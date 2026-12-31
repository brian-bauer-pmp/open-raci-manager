# PRODUCT GOAL — Open RACI Manager
Version: 0.2 | Status: APPROVED (structure) — Brian's DEVIN-017
decision 1 (2026-12-31); measurable success metrics remain OPEN
for separate Brian decision |
Owner: Brian Bauer | Maintainer: Devin | Audience: Brian, Devin,
contributors, reviewers | Last review: 2026-12-31 (creation)
Source of truth: this file | Linked requirements: GOVERNANCE_PRD,
REQUIREMENTS.md | Change history: v0.1 initial (DEVIN-016)
Review trigger: M02 closure audit or any scope change

## Vision

A governed, auditable web application for creating, versioning,
and approving Responsible-Accountable-Consulted-Informed (RACI)
matrices, with explicit ownership-transfer sign-off — replacing
uncontrolled spreadsheet RACI tracking.

## Target users

The 21-persona roster is authoritative
(`docs/personas/USER_PERSONAS.md`, `SME_PERSONAS.md`):
U01 Administrator (TPM), U02 Executive, U03 Reader,
U04 Contributor; P01–P12 product/technical SMEs; V01–V05
independent validation SMEs.

## Problem statement

RACI matrices managed in spreadsheets suffer unrecorded changes,
no immutable history, unclear accountability for edits, weak
approval evidence, and no audit trail — creating delivery and
compliance risk (see GOVERNANCE_PRD §1).

## Outcomes (MVP, M01–M07)

Per `roadmap/MILESTONES.md`: governed repository and architecture
(M01–M02); spreadsheet import (M03); persona-driven GUI (M04);
human-confirmed matching (M05); immutable audit + ownership
sign-off (M06); integrated UAT-approved MVP (M07).

## MVP boundary

M01–M07 only, per ROADMAP/MILESTONES. No AI features unless
flag-enabled and Brian-approved (FR-07/PR-16, ADR-004). No M08+
scope without a new approved milestone.

## Measurable success metrics

**OPEN — Brian decision required (D-05).** Structure approved
(DEVIN-017 decision 5); the specific metrics below are
**PROPOSED candidates**, not approved targets:

| Candidate metric | Proposed target | Rationale | Status |
|---|---|---|---|
| UAT completion | All 21 historical + X02 personas complete assigned UAT scenarios, zero unresolved sev-1 defects | Direct persona-coverage proof | PROPOSED |
| Performance (P1–P7) | Meet provisional targets in SECURITY_SCALABILITY.md | Already drafted; needs benchmarking | PROPOSED — provisional |
| Quality gate | Zero open sev-1/2 defects; D1/D2/D3 + CI green on release candidate | Matches DoD §4 | PROPOSED |
| Audit completeness | 100% of mutations emit audit_events (verified by test) | Core governance promise | PROPOSED |
| Adoption/usage | Active matrices, weekly active personas | Post-MVP concern; no instrumentation exists | DEFERRED — needs telemetry decision |

Do not treat provisional targets as committed capacity. Brian
selects/approves metrics via D-05; Devin does not set targets.
