# Security Policy — Open RACI Manager
Version: 0.2 | Status: APPROVED — Brian's DEVIN-017 decision 1
(2026-12-31), baseline effective PR #44 merge 0558c9d |
Owner: Brian Bauer | Maintainer: Devin | Audience: all repo
users and contributors | Last review: 2026-12-31 (creation)
Source of truth: this file | Linked requirements: GOVERNANCE_PRD
NFR-02, RISK_REGISTER.md | Change history: v0.1 initial
(DEVIN-016)

## Reporting a vulnerability

This is a public repository. Report suspected vulnerabilities
privately to Brian Bauer via GitHub private vulnerability
reporting (Security → Report a vulnerability) or the contact
channel Brian designates. Do **not** open public issues for
unpatched vulnerabilities. Devin must never merge security fixes
— Brian reviews and merges.

## Secrets handling

- No real secrets in the repository. `.env.example` contains
  dev-only placeholders only; real values live outside git.
- Least-privilege DB roles: `raci_app` (DML only) vs `raci_owner`
  (migrations only); immutability triggers cannot be bypassed by
  `raci_app` (test-enforced).
- Test cleanup requires the triple guard
  (`RACI_DISPOSABLE_TEST_DB=1` + local host + dev/test DB name).
- Dependency pins: `backend/requirements*.txt`,
  `frontend/package-lock.json`; new deps require ≥7-day-old
  published versions and license review.

## Scope of this document

Vulnerability management workflow, secrets handling, and DB
least-privilege are defined here. A full threat model is a
deferred deliverable (see AGILE_DOCUMENTATION_INVENTORY.md —
proposed for M06 or earlier if Brian prioritizes). Retention
periods remain OPEN (R-07, AUDIT_RETENTION.md).
