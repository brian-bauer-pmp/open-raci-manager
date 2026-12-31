# UI QUALITY CHECKLIST — Open RACI Manager

> **STATUS: DRAFT** — rubric authorized by Brian via DEVIN-012
> addendum (UI Quality Checklist and 21-Persona Review).
> Canonical home for UI-01…UI-17 acceptance criteria, milestone
> gates, and simulated persona reviews. Simulated reviews are
> **not** human approval or UAT (`UAT_PLAN.md`).

## Rubric and milestone gates

Verdicts: `PASS` (observable evidence required — design intention
is not enough), `CONDITIONAL` (tracked remediation or Brian-
approved deferral), `FAIL`, `NOT YET TESTABLE` (unbuilt interface —
never reported as PASS).

| ID | Quality dimension | Acceptance evidence / questions | Earliest gate |
|----|-------------------|----------------------------------|---------------|
| UI-01 | Visual hierarchy and polish | Consistent typography, spacing, alignment, density, color, icons, meaningful emphasis; no arbitrary styles | M04 |
| UI-02 | Design system | Semantic tokens, reusable components, documented states, light/dark/high-contrast support | M02 scaffold / M04 implementation |
| UI-03 | Navigation and discoverability | Primary tasks obvious; breadcrumbs/context, search, predictable actions, role-appropriate navigation | M04 |
| UI-04 | RACI grid usability | Large-matrix readability, sticky context, edit affordances, filtering/sorting/search, keyboard operation, clear A/R/C/I distinction without color alone | M04 |
| UI-05 | Workflow feedback | Loading, empty, error, retry, validation, success, conflict and permission-denied states useful and actionable | M04 |
| UI-06 | Ownership approval UX | Exact revision shown; signatory scope/expiration visible; primary/secondary and incoming-owner acceptance understandable; no accidental approval | M06 |
| UI-07 | Spreadsheet UX | Template download, import preview, validation errors, human-confirmed matching, line-by-line reconciliation, original-file evidence | M03–M05 |
| UI-08 | Responsive layouts | Desktop, tablet, mobile and zoom behavior documented and tested; no inaccessible horizontal traps | M04 |
| UI-09 | Accessibility | WCAG 2.2 AA testing, semantics, focus order/visibility, screen reader, keyboard, target size, non-drag alternative, reduced motion, contrast | M04/M07 |
| UI-10 | Themes and preferences | Light/dark/high contrast, font size, accessible color customization, persisted preferences | M04 |
| UI-11 | Interaction performance | Measured latency, responsive controls, stable layout, realistic RACI datasets, virtualization where justified | M04/M07 |
| UI-12 | Web Vitals | LCP, INP, CLS measured with declared browser, device, network, workload and method; thresholds separately approved | M07 |
| UI-13 | Cross-browser and visual regression | Screenshot baselines, supported browser/device matrix, visual diffs reviewed, no regressions | M04/M07 |
| UI-14 | Error prevention and recovery | Confirm destructive actions, unsaved changes, concurrency conflicts, retry and recovery without data loss | M04/M06 |
| UI-15 | Security and privacy UX | No leaked cross-tenant data, permission-aware affordances, sensitive data minimized, audit views authorized | M04/M06 |
| UI-16 | Usability evidence | Task scenarios by role, task completion, error rate, comprehension, qualitative feedback; actual user testing distinguished from simulations | M04/M07 |
| UI-17 | Consistency with APIs and requirements | UI labels, permission behavior, errors and workflows match API contracts, glossary and approved requirements | M04–M07 |

**Reference targets (not automatic approvals):** W3C WCAG 2.2
Level AA; Google's good Core Web Vitals — LCP ≤2.5 s, INP ≤200 ms,
CLS ≤0.1 — evaluated in appropriate field conditions.
Project-specific targets and test environments require Brian's
approval before becoming hard gates.

## Acceptance and approval rules

1. **M02 Cycle 1:** P12 and all 21 personas review the
   scaffold/design-system direction. Unbuilt UI behavior is
   `NOT YET TESTABLE`; no blanket UI PASS.
2. **M04 UI implementation:** all applicable UI-01–UI-17 criteria
   have executed tests or explicitly approved deferrals; no
   unresolved critical/high visual, accessibility, security or
   functional defects.
3. **M07 release:** actual usability, visual regression,
   accessibility, cross-browser and measured performance evidence;
   P08, P12, V04, V05 provide separate simulated assessments.
   Brian is final acceptance authority.
4. Any `FAIL` or unresolved critical/high issue blocks the
   applicable UI acceptance gate. `CONDITIONAL` requires a tracked
   remediation or Brian-approved deferral with risk.
5. Simulated unanimous PASS is not proof of actual user
   acceptance. Never claim approval by real experts or actual UAT
   without human evidence.

## Cycle-1 scaffold evidence (verified 2026-12-31, UTC)

Source: `frontend/` on `m02/foundation-cycle1` (commit `7ca2657`+).

| Check | Evidence | Verdict |
|-------|----------|---------|
| Semantic HTML | `src/App.tsx`: `<main>`, `<section aria-labelledby>`, `<h1>/<h2>` hierarchy, `role="alert"` on error | PASS (structure) |
| Focus visibility | `src/styles/app.css`: `:focus-visible` outline using `--color-focus` token | PASS (mechanism present; visibility unverified visually) |
| Design tokens | `src/styles/tokens.css`: semantic color/space/radius/font vars; light + dark + `prefers-contrast: more` + `forced-colors` + `prefers-reduced-motion` (added C2) | CONDITIONAL — tokens exist; contrast ratios UNMEASURED |
| Loading/empty/error states | `App.tsx`: "checking…", "No matrices visible…", error `role="alert"` | CONDITIONAL — minimal states only; retry/validation/conflict states absent (M04) |
| Build | `tsc --noEmit` + `vite build` via `node:20-alpine` — PASS | PASS |
| Responsive behavior | No breakpoints/media queries beyond color scheme | **NOT YET TESTABLE** (M04) |
| Contrast (WCAG AA) | Not measured — no tooling run | **NOT YET TESTABLE** (M04) |
| Web Vitals LCP/INP/CLS | Not measured | **NOT YET TESTABLE** (M07) |
| Keyboard/touch interaction | No interactive widgets beyond links/list yet | **NOT YET TESTABLE** (M04) |
| Visual regression / cross-browser | No baselines, no matrix | **NOT YET TESTABLE** (M04/M07) |

## Test-cleanup privilege-bypass review (addendum §Special concern)

**What exists:** `backend/tests/conftest.py` `seed` fixture deletes
test rows as `raci_owner` with `SET session_replication_role =
'replica'` for that session only, because immutability triggers
(correctly) block `raci_app` DELETEs.

**Isolation evidence (executed 2026-12-31, UTC; strengthened same
day per Brian's final corrections):**

Guard = `backend/tests/conftest.py::_assert_disposable_owner_db`,
required BEFORE any connection. All three conditions must hold:

1. **Explicit marker:** env `RACI_DISPOSABLE_TEST_DB=1` (exact
   string `"1"` — `"true"` refused; negative-tested).
2. **Local host only:** localhost / 127.0.0.1 / ::1.
3. **Disposable name:** database name contains `test` or `dev`.

| Check | Result |
|-------|--------|
| `raci_app` attempts `SET session_replication_role='replica'` | **DENIED** — `ProgrammingError`; also enforced as automated test `test_app_role_cannot_bypass_immutability` (26-test suite) |
| `raci_owner` same statement | Allowed — docker dev container superuser only |
| Application code path | No app code issues this SET; only `tests/conftest.py` |
| Production workflows | `session_replication_role` requires superuser; production `raci_app` credential cannot invoke it; migrations contain no trigger-disabling statements |
| Missing marker | **REFUSED** — RuntimeError before connect (negative tests `test_refused_without_marker`, `test_marker_must_equal_1`) |
| Remote host + marker | **REFUSED** — `test_refused_remote_host_even_with_marker` |
| Non-disposable name + marker | **REFUSED** — `test_refused_non_disposable_name_even_with_marker` |
| Immutability triggers | **Not weakened** — triggers and revokes unchanged |

**Residual risk:** the bypass exists at all in the test harness —
mitigated by (a) app-role denial proof + automated test, (b)
triple guard (marker + local host + disposable name), (c) tests
gated behind `RUN_DB_TESTS=1`, (d) owner URL separate env var.
Recorded as R-17 (MITIGATED). Safer long-term alternative for
M06+: per-test schema/database provisioning — deferred.

## M02 Cycle-1 simulated review — 21 personas

Reviewer type for every row: **SIMULATED** (Devin applying persona
criteria). Scope: frontend scaffold + design-system direction +
Cycle-1 foundation deliverables. Evidence refs: `frontend/`,
`backend/tests/`, TEST_EVIDENCE.md DEVIN-012 sections.

| Persona | UI IDs reviewed | Verdict | Evidence | Top concern | Severity | Remediation | Milestone |
|---------|-----------------|---------|----------|-------------|----------|-------------|-----------|
| U01 Administrator | UI-02, UI-05, UI-15 | CONDITIONAL | Scaffold has no admin surfaces; API enforces U01 server-side (tested 403) | No UI affordance model for admin actions yet | Medium | Define permission-aware affordances in M04 | M04 |
| U02 Executive | UI-03, UI-16 | NOT YET TESTABLE | No executive views exist | Read-only summary UX undesigned | Medium | M04 dashboards/read-only views | M04 |
| U03 Reader | UI-03, UI-04, UI-09 | NOT YET TESTABLE | Cross-tenant denial proven at API (404, no leak) | Readable published-RACI presentation unbuilt | Medium | M04 reader UX + a11y pass | M04 |
| U04 Contributor | UI-04, UI-05, UI-14 | NOT YET TESTABLE | Draft-edit API exists; no UI | Draft editing + signatory UX unspecified | High | M04 grid editing + M06 signatory UX (UI-06) | M04/M06 |
| P01 Principal TPM | UI-17 | CONDITIONAL | API contracts doc exists; UI labels not yet mapped | UI↔glossary/contract consistency unverified | Low | Traceability pass at M04 | M04 |
| P02 Senior Program Manager | UI-03, UI-16 | CONDITIONAL | Milestone docs honest about scaffold-only state | Task-flow usability unevidenced | Medium | Task-based usability sessions M04/M07 | M04/M07 |
| P03 Engineering Manager | UI-02, UI-11 | CONDITIONAL | Token architecture + typed client are maintainable; component layer absent | No component library boundaries yet | Medium | Component architecture proposal at M04 planning | M04 |
| P04 PMO/Governance Director | UI-06, UI-15 | NOT YET TESTABLE | Audit API events exist; no audit UI | Approval/audit presentation undesigned | Medium | M06 audit UX per UI-06/UI-15 | M06 |
| P05 Data Migration Architect | UI-07 | NOT YET TESTABLE | No import UI (correctly — M03+) | Import preview/reconciliation UX undefined | Medium | M03–M05 per UI-07 | M03–M05 |
| P06 Business Systems Analyst | UI-05, UI-17 | CONDITIONAL | problem+json error shape consistent; no forms yet | Field labels/rules UX unspecified | Low | M04 form/validation spec | M04 |
| P07 Security Architect | UI-15 | CONDITIONAL | API-level cross-tenant/forged-claim tests pass; UI permission-awareness unbuilt | Risk of client-side-only affordance leakage later | Medium | Server-side enforcement stays authoritative; UI-15 tests M04 | M04 |
| P08 UX/Accessibility Architect | UI-09, UI-10 | CONDITIONAL | Semantic HTML + focus-visible mechanism + dark tokens present; contrast UNMEASURED | WCAG AA conformance unproven | High | axe + manual AT testing M04; contrast audit first | M04 |
| P09 AI Orchestration Architect | UI-17 | CONDITIONAL | No AI UI; AI disabled by default preserved | Future AI suggestion labeling must be unmistakable | Low | AI-01…07 + UI labeling rules at M05 | M05 |
| P10 DevSecOps Architect | UI-13 | CONDITIONAL | Build reproducible via lockfile + containerized Node; no visual/E2E CI yet | Visual regression infra absent | Medium | Add screenshot/E2E jobs per progressive gates (G9) | M04+ |
| P11 Open-Source Maintainer | UI-02 | CONDITIONAL | Pinned deps, lockfile committed, permissive licenses | Design-system dependency choices unmade | Low | Token/component lib ADR at M04 | M04 |
| **P12 Principal Frontend Experience & Interaction Architect** | **UI-01…UI-05, UI-08, UI-10, UI-11, UI-13, UI-16 (lead)** | **CONDITIONAL** | Tokens, semantics, focus ring, states skeleton verified; build PASS; contrast/responsive/Web-Vitals UNMEASURED | No visual polish evidence possible at scaffold stage; thresholds OPEN | Medium | Execute defined gates M04/M07; propose numeric UI thresholds for Brian approval | M02/M04/M07 |
| V01 TPM Governance Auditor | UI-17 | PASS | This document + ledgers record honest verdicts; no invented approvals | — | — | — | — |
| V02 Data Integrity Architect | UI-14 | CONDITIONAL | Immutable history enforced server-side (tested); conflict UX unbuilt | Stale-write UX (409) not surfaced yet | Medium | M04 conflict-state design per UI-05/UI-14 | M04 |
| V03 Security Auditor | UI-15 | CONDITIONAL | Negative authz tested at API; UI-level denial UX absent | Permission-denied states undefined | Medium | UI-15 negative UI tests M04 | M04 |
| V04 Accessibility/UX Auditor | UI-09 | CONDITIONAL | A11y obligations preserved; no AT testing possible yet | Independent a11y audit owed at M04 | High | Coordinate with P08; axe + AT sessions M04 | M04 |
| V05 Release Assurance Director | UI-16 | CONDITIONAL | Evidence complete for Cycle-1 scope; release gates defined | Release-blocking criteria need Brian-approved thresholds | Medium | Threshold approval + M07 evidence plan | M07 |

**Tally:** PASS 1 (V01) · CONDITIONAL 15 · NOT YET TESTABLE 5 ·
FAIL 0. No blanket UI PASS claimed; all UI-01…17 items without
executed evidence are marked NOT YET TESTABLE or CONDITIONAL with
named milestones.

**Reconciliation (verified 2026-12-31, UTC — DEVIN-012 final
corrections):** the table contains exactly **21 data rows — one
per persona, each with exactly one verdict** — and the tally
matches: PASS = {V01}; CONDITIONAL = {U01, P01, P02, P03, P06,
P07, P08, P09, P10, P11, P12, V02, V03, V04, V05} (15);
NOT YET TESTABLE = {U02, U03, U04, P04, P05} (5); FAIL = {} (0).
1 + 15 + 5 + 0 = 21. ✓
