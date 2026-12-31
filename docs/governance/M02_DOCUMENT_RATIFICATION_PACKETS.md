# M02 DOCUMENT RATIFICATION PACKETS — Open RACI Manager
Version: 0.1 | Status: RECOMMENDATIONS ONLY — Brian decides |
Owner: Brian Bauer | Prepared by: Devin | Date: 2026-12-31
Baseline: `main` @ e7266a9 (PR #50 merged; #22/#35/#43/#45
verified CLOSED by Brian 2026-12-31T17:28–17:29Z)
Scope: DEVIN-021 WP1 — every open M02 documentation issue,
issue-by-issue. Deferred-scope M02 issues (#4, #16, #17, #21 —
gated to M03/M04/M05) are listed for completeness but carry
DEFER recommendations, not ratification requests.
Per-issue recommendation vocabulary: **ACCEPT AS WRITTEN** /
**ACCEPT WITH CORRECTION** / **DEFER** / **REJECT**.
DRAFT/PROPOSED headers remain unchanged until Brian ratifies —
Devin does not self-approve.

## Ratification packets — active M02 documentation issues

| Issue | Artifact(s) | Current header status | AC (issue) | Evidence vs code/tests | Recommendation | Brian decision needed |
|---|---|---|---|---|---|---|
| #3 | `docs/personas/PERMISSIONS.md` | **DRAFT — pending Brian** | "Approve the draft persona permission matrix" | Matrix exercised by authz implementation: scope.py enforcement, U04 draft-edit rules, admin denial auditing — all test-covered (AUTH-*, GRANT-*, DENY-*, DRAFT-* IDs green) | **ACCEPT AS WRITTEN** — content proven through C3–C4 implementation + tests; Brian's sign-off is the remaining act | Ratify matrix or mark corrections |
| #10 | `docs/architecture/ARCHITECTURE.md`, `MODULES.md` | DRAFT / PROPOSED | "approved ARCHITECTURE.md with module interface contracts; ADR if boundaries change" | Modular monolith realized: `app/api/routes_*.py`, `app/auth/`, `services/publish.py`, `models/tables.py`; boundaries held through 4 migrations + 75 tests; ADR-005 stack direction | **ACCEPT AS WRITTEN** — as-built matches doc; no boundary ADR needed (none changed) | Ratify or amend |
| #11 | `docs/architecture/DATA_MODEL.md` (DRAFT) + `DATA_MODEL_M02.md` (PROPOSED) + alembic 0001–0004 | DRAFT / PROPOSED | "approved DATA_MODEL.md + DDL/migrations plan; integrity rules enforced" | 21 tables implemented; surrogate-PK + NULLS NOT DISTINCT uniqueness (0004) verified up/down/up; integrity CHECKs + composite FKs tested | **ACCEPT WITH CORRECTION** — ratify `DATA_MODEL_M02.md` as authoritative; annotate `DATA_MODEL.md` as superseded-by-M02 (it already self-describes as draft entity list). Migrations are the schema truth | Ratify M02 model; confirm supersession annotation |
| #12 | `docs/architecture/AUTHZ_MODEL.md` | PROPOSED — Q1–Q3 directional | "approved permission model + auth mechanism; negative authz test plan" | Server-side scope enforcement + denial auditing implemented; negative authz tests green; multi-scope grants (0004) extend the model as designed | **ACCEPT WITH CORRECTION** — ratify implemented model as documented; residual detail items (e.g., sign-in flow, session model) are M04/M06 scope, not M02 gaps | Ratify; note deferred details |
| #13 | ER model (within `DATA_MODEL_M02.md` + DATA_RELATIONSHIPS diagram) | PROPOSED | "documented ER model approved" | Entity relationships verified against code in DEVIN-015 Cycle 4 (diagram-to-code check); single-Accountable + locked-RACI rules enforced in schema/tests | **ACCEPT AS WRITTEN** — ER model proven by implementation | Ratify |
| #14 | `docs/architecture/OWNERSHIP_STATE_MACHINE.md` (versioning portion) | PROPOSED — D2+G1 approved | "approved versioning design + integrity tests planned" | Immutable `raci_versions` + publish service + concurrency proofs green; snapshot strategy documented | **ACCEPT AS WRITTEN** for M02 scope; status-transition validity matrix explicitly deferred to M06 (already documented) | Ratify M02 scope; confirm M06 carry-over |
| #15 | Audit-event architecture (`DATA_MODEL_M02.md` audit_events + audit routes) | PROPOSED | "approved audit design" | Append-only audit_events implemented; actor attribution + denial events tested; retention-policy input pending D-02 (OPEN — correctly not fabricated) | **ACCEPT AS WRITTEN** for M02 scope; retention durations remain OPEN under D-02 | Ratify design; D-02 stays open |
| #18 | `docs/architecture/OWNERSHIP_STATE_MACHINE.md` (transfer workflow portion) | PROPOSED — D2+G1 approved | "approved state machine + transition rules" | Transfer entities (0002) + signature composite FK + INSERT-only guards tested; `routed_by` freeze decision recorded (M02-IMPL-3); full workflow = M06 | **ACCEPT WITH CORRECTION** — ratify entity/state foundation; transition-rule completion + workflow is M06 scope per milestone plan | Ratify foundation; confirm M06 carry-over |
| #19 | `docs/architecture/SCALABILITY.md`, `SECURITY_SCALABILITY.md` (P1–P7) | PROPOSED / DRAFT | "approved targets + async job strategy for import/matching" | Provisional targets APPROVED for planning (DEVIN-011) but explicitly "NOT demonstrated results"; async strategy documented; measurable thresholds OPEN (D-06) | **ACCEPT WITH CORRECTION** — ratify provisional targets *as planning targets*; measurable thresholds remain D-06/#5 (M07) | Confirm provisional-target status; thresholds stay open |
| #20 | `docs/architecture/AI_READINESS.md` | **DRAFT** | "approved interface spec" | Module boundary documented; AI disabled by default; no AI surface exists to test; spec incomplete for approval | **DEFER** → M05/M07 — boundaries recorded; approving a spec for unbuilt surface adds no evidence. Revisit when AI work is authorized | Confirm deferral or request completion now |
| #23 | `docs/architecture/TESTING_ARCHITECTURE.md` + CI workflows + snapshot test | PROPOSED — Q10 directional | "approved test-architecture approach; tooling identified" | Approach implemented: pytest suite (75 tests), OpenAPI snapshot gate, D1/D2/D3 validators, persona parity checker, progressive CI; tooling identified (pytest/pytest-asyncio, alembic, gh CLI) | **ACCEPT WITH CORRECTION** — ratify approach/tooling as implemented; the "required checks" element depends on D-04 pytest promotion (still not applied — see WP3) | Ratify approach; D-04 tracked separately |
| #42 | `docs/governance/RETROSPECTIVE_TEMPLATE.md` | PROPOSED v0.1 | Format decision (RETROSPECTIVES.md vs STATUS section); first entry at M02 closure | Template exists but unratified; no retro entry yet — none may be invented | **ACCEPT WITH CORRECTION** — v0.2 ratification-ready revision delivered in this PR (lightweight, milestone-gated); Brian ratifies format → first entry due at M02 closure audit | Ratify v0.2 format or amend |

## Deferred-scope M02-milestone issues (no ratification requested)

| Issue | Artifact | Recommendation | Gate |
|---|---|---|---|
| #4 | SPREADSHEET_SPEC.md (PROPOSED) | **DEFER** → M03 | Format detail decision + M03 authorization |
| #16 | API_CONTRACTS.md / import contracts | **DEFER** → M03 | "No endpoints implemented" is correct — build is M03 |
| #17 | Reconciliation interfaces | **DEFER** → M05 | MatchSuggestion build is M05 |
| #21 | UI_QUALITY_CHECKLIST.md (DRAFT rubric) | **DEFER** → M04 | UI build + D-06 thresholds |

## Factual-consistency sweep (WP1 mandate)

- Validators: `validate_repo.py`, `validate_docs.py` D2/D3,
  persona parity — all PASS on this baseline.
- Known-and-fixed inconsistencies this cycle: open-issue count
  (30→33, CTRL-026); #22 disposition (SPLIT→scope-limited CLOSE,
  Brian-closed); stale "PENDING" register cells for merged PRs
  (updated through DEVIN-020).
- No broken relative links found (D2 link check PASS).
- No duplicated authority found: DATA_MODEL.md vs
  DATA_MODEL_M02.md overlap resolved via supersession
  recommendation above (packet #11) — pending Brian ratification.
- No test-mapping defects found: all TEST_CASES IDs resolve
  (D3 PASS).

## #42 — ratification-ready retrospective format (v0.2 proposal)

Lightweight, milestone-gated — matches actual delivery cadence
(4 implementation cycles + 6 governance cycles, no sprints):

- **Location:** `RETROSPECTIVES.md` (new file at first entry) —
  NOT a STATUS.md section (keeps STATUS scannable).
- **Entry format (per milestone/cycle):** Date · Scope · What
  went well · What didn't · Root cause (5 Whys where material)
  · Action items with owner + target · Linked PRs/issues/risks.
- **Cadence:** one entry per merged milestone or per
  Brian-requested cycle — not per PR (too granular).
- **First entry:** due at M02 closure audit (whoever closes M02
  drafts it from CONTROL_LOG + TEST_EVIDENCE — no invented
  history; entries reconstruct only from recorded evidence).
- **Governance:** entries are records, not approvals; Brian
  may amend. Simulated persona findings cite their source docs.

## Summary for Brian

- **ACCEPT AS WRITTEN (5):** #3, #10, #13, #14, #15
- **ACCEPT WITH CORRECTION (6):** #11, #12, #18, #19, #23, #42
- **DEFER (5):** #20 + #4, #16, #17, #21
- **REJECT:** none recommended.

Ratifying the ACCEPT* rows resolves the 12-issue KEEP-OPEN
backlog identified in DEVIN-020 — the dominant M02 gate.

## Ratification applied — DEVIN-022 (2026-12-31)

Brian approved **all 16 dispositions** + the #47 split via
written DEVIN-022 instructions; PR #54 verified merged
(`c80fe58`, 2026-12-31T17:44:49Z). Applied on
`docs/devin-022-ratification-implementation`:

| Issue | Disposition | Applied change | Closure recommendation to Brian |
|---|---|---|---|
| #3 | ACCEPT AS WRITTEN | PERMISSIONS.md → APPROVED | **Recommend CLOSE** — AC "approve the matrix" now satisfied |
| #10 | ACCEPT AS WRITTEN | ARCHITECTURE.md + MODULES.md → APPROVED | **Recommend CLOSE** |
| #11 | ACCEPT WITH CORRECTION | DATA_MODEL_M02.md → APPROVED (schema/ER/audit); DATA_MODEL.md → SUPERSEDED annotation | **Recommend CLOSE** |
| #12 | ACCEPT WITH CORRECTION | AUTHZ_MODEL.md → APPROVED + deferred-details note (sign-in→M04, workflow→M06) | **Recommend CLOSE** |
| #13 | ACCEPT AS WRITTEN | Covered by DATA_MODEL_M02.md approval (ER model) | **Recommend CLOSE** |
| #14 | ACCEPT AS WRITTEN | OWNERSHIP_STATE_MACHINE.md → APPROVED (versioning scope) | **Recommend CLOSE** |
| #15 | ACCEPT AS WRITTEN | Covered by DATA_MODEL_M02.md approval (audit_events) | **Recommend CLOSE** |
| #18 | ACCEPT WITH CORRECTION | OWNERSHIP_STATE_MACHINE.md → APPROVED + M06 carry-over note (transition matrix, supersession, routed_by, hash-chain) | **Recommend CLOSE** — M06 items tracked in #33 |
| #19 | ACCEPT WITH CORRECTION | SCALABILITY.md + SECURITY_SCALABILITY.md → APPROVED as provisional planning targets; thresholds OPEN (D-06/#5) | **Recommend CLOSE** — measurable thresholds remain #5 (M07) |
| #20 | DEFER | AI_READINESS.md → DEFERRED M05/M07 | Keep OPEN (deferred) |
| #23 | ACCEPT WITH CORRECTION | TESTING_ARCHITECTURE.md → APPROVED + residual note (#53/D-04) | **Recommend CLOSE** — required-check element tracked by #53 |
| #42 | ACCEPT WITH CORRECTION | RETROSPECTIVE_TEMPLATE.md → v0.2 APPROVED (RETROSPECTIVES.md storage, milestone cadence) | **Recommend CLOSE** — D-10 resolved; first entry at M02 closure |
| #4 | DEFER | SPREADSHEET_SPEC.md → DEFERRED M03 | Keep OPEN (deferred) |
| #16 | DEFER | API_CONTRACTS.md → DEFERRED M03 | Keep OPEN (deferred) |
| #17 | DEFER | API_CONTRACTS.md → DEFERRED M05 note | Keep OPEN (deferred) |
| #21 | DEFER | UI_QUALITY_CHECKLIST.md → DEFERRED M04 | Keep OPEN (deferred) |

**No issue closed by Devin** — closure recommendations above
await Brian's explicit instruction per issue.
