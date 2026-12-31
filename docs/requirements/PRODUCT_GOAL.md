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

**OPEN — Brian decision required.** Candidate metrics proposed
for ratification (none are approved targets):

- UAT: all 21 personas complete assigned UAT scenarios with no
  unresolved severity-1 defects (UAT_PLAN.md).
- Performance: provisional targets P1–P7 in
  `docs/architecture/SECURITY_SCALABILITY.md` (DEVIN-011
  provisional — subject to benchmarking, NOT committed).
- Quality: zero open severity-1/2 defects at M07; D1/D2/D3 +
  CI green on release candidate.
- Adoption/usage metrics: none defined — deferred to post-MVP.

Do not treat provisional targets as committed capacity.
