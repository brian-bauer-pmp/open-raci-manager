# DECISION LOG — Open RACI Manager

Architectural and governance decisions. Superseded decisions are
retained, not deleted.

## Brian's approved decisions — recorded DEVIN-007 (2026-12-30)

Per DEVIN-007 authorization, Brian accepted the DEVIN-006
recommendations:

1. **Requirements baseline:** PR-01…PR-25 approved as the M01
   requirements baseline, **subject to final verification and the
   actual merge of PR #8**. Baseline is not "merged" until PR #8
   lands on `main`. Tracked via issue #1.
2. **ADR-005:** approved M02 architecture direction confirmed —
   React+TypeScript, Python+FastAPI, PostgreSQL, Docker,
   pytest+Playwright, GitHub Actions, openpyxl, odfpy (preferred
   ODS candidate). Issue #2 acceptance criteria satisfied.
3. **ADR-006:** odfpy confirmed as preferred ODS candidate;
   Apache License 2.0 selected; final compatibility acceptance
   requires M03 testing; XLSX/ODS import/export remain mandatory.
4. **M01 test applicability:** N/A accepted for acceptance
   criteria 4–6 **limited to application-level testing** not
   applicable to repository governance. Functional, authorization,
   security, accessibility, and UAT obligations are preserved for
   implementation milestones.

## ADR-001: Branch protection for `main`

- **Date:** 2026-12-30
- **Status:** Implemented and verified via GitHub API (2026-12-30)
- **Context:** Governance requires PR-only changes, no force pushes,
  no deletion of `main`, merge authority reserved for Brian.
- **Decision:** Configure GitHub branch protection / ruleset on
  `main` requiring pull requests and status checks, blocking force
  pushes and deletions. Devin never merges.
- **Enforced settings:** require PR + 1 approval (stale reviews
  dismissed), required status check `validate`, enforce admins,
  no force pushes, no deletions, conversation resolution required.
- **Limitation:** GitHub cannot distinguish Devin's token from
  Brian's; "Devin never merges" is enforced by policy and by the
  requirement that every merge has Brian's approval. If Brian's
  account approves, either identity could technically click merge.
- **Verification caveat:** the required check context `validate`
  must match the CI job name; verify after the first workflow run.

## ADR-002: Modular monolith architecture

- **Date:** 2026-12-30
- **Status:** Draft — pending Brian's approval
- **Context:** Governance requires modular monolith initially,
  documented boundaries, future scalability, AI readiness.
- **Decision:** Single deployable with bounded modules
  (`api`, `authz`, `raci-core`, `import`, `matching`, `ownership`,
  `audit`, `ai-gateway`) per `docs/architecture/ARCHITECTURE.md`.
- **Consequences:** Module interfaces must be documented; hot
  modules may be extracted later; AI integrates only via
  `ai-gateway`.

## ADR-003: Immutable published versions and audit records

- **Date:** 2026-12-30
- **Status:** Draft — pending Brian's approval
- **Context:** Governance rules 15–17 require immutable historical
  RACI records and sign-off for ownership transfers.
- **Decision:** `RaciVersion` and `AuditRecord` are append-only;
  corrections are new records; transfers require recorded sign-off.
- **Consequences:** No update/delete paths for these entities;
  data-retention policy needed (see RISK R-07).

## ADR-006: ODS library selection (APPROVED DIRECTION)

- **Date:** 2026-12-30 (licensing corrected DEVIN-006)
- **Status:** Approved direction — odfpy preferred candidate under
  **Apache License 2.0** election; final acceptance conditional on
  M03 compatibility/round-trip testing. ezodf rejected
  (unmaintained since 2015; MIT per LICENSE.txt).
- **Correction:** odfpy is dual-licensed GPL-2.0+ OR Apache-2.0
  (upstream README verified), NOT GPL-only. ezodf is MIT, not
  ambiguous (residual: GPL text reported in `__init__.py`, issue
  #34, unverified — moot unless ezodf reconsidered).
- **Full analysis:** `docs/decisions/ADR-006-ods-library.md`

## ADR-005: Technology stack (APPROVED DIRECTION)

- **Date:** 2026-12-30
- **Status:** Approved architecture direction for M02 planning per
  DEVIN-006 authorization; implementation details pending validation
- **Decision:** React+TypeScript frontend; Python+FastAPI backend;
  PostgreSQL; Docker dev environment; pytest+Playwright testing;
  GitHub Actions CI; openpyxl (XLSX) + odfpy/Apache-2.0 (ODS).
- **Full analysis:** `docs/decisions/ADR-005-technology-stack.md`

## ADR-004: AI disabled by default with human authorization

- **Date:** 2026-12-30
- **Status:** Draft — pending Brian's approval
- **Context:** Governance architecture requirements on AI.
- **Decision:** AI behind feature flags (default off); recommendations
  require human authorization; AI cannot approve ownership changes
  or publish versions; server-side enforcement.
- **Consequences:** `ai-gateway` module; AI-safety test plan applies
  to any enablement PR.

## M02-PLAN: Architecture decision package submitted (PROPOSED)

- **Date:** 2026-12-30
- **Status:** Pending Brian's review — NOT approved
- **Context:** DEVIN-008 M02 planning produced 10 PROPOSED docs +
  M02_DECISION_PACKAGE.md with open questions Q1–Q10.
- **Decision needed:** approve/amend each proposal; answer Q1–Q10
  (authn, scoping, signatory delegation, quorum, retention,
  perf targets, platform, encryption, CSV exclusion, CI checks);
  then authorize M02 implementation separately.
