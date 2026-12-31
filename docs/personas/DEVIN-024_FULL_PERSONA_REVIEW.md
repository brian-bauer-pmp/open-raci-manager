# DEVIN-024 FULL PERSONA REVIEW — Roadmap M01–M07
Version: 0.1 | Status: SIMULATED — not UAT |
Date: 2026-12-31 | Panel: 22 active (U01–U04, P01–P12, V01–V05,
X02). Scope: completed-vs-remaining baseline
(COMPLETED_VS_REMAINING.md) + full roadmap. Historical verdicts
preserved; P02 scope-split dissent stands. No unanimity claimed.

Workstream keys: **GOV** governance · **DATA** schema/versioning ·
**SEC** security/privacy · **IMP** M03 import · **GUI** M04 ·
**REC** M05 reconciliation · **AUD** M06 audit/approval ·
**MVP** M07 release.

## U01 — Administrator / TPM
- Reviewed: all milestones, issue board, control log.
- GOV PASS · DATA PASS · SEC CONDITIONAL (retention #51 open) ·
  IMP CONDITIONAL (B-02/B-05/B-06 gates) · GUI NYT · REC NYT ·
  AUD CONDITIONAL (#37 timing) · MVP CONDITIONAL (D-05/06/07).
- Finding: tracking hygiene strong; milestone trackers #30–33
  will need closure criteria defined at each gate.
- Rec: define per-milestone "ready for next" checklist in
  MILESTONE_COMPLETION_POLICY — APPLY NOW (planning scope).
- Five Whys: why CONDITIONAL on IMP? → decisions gate build →
  correct fail-closed posture, not a defect.

## U02 — Executive
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP CONDITIONAL ·
  GUI NYT · REC NYT · AUD CONDITIONAL · MVP CONDITIONAL.
- Finding: no dates/priority order — "Priority ordering within
  milestones" still an open input; M03–M07 sequence is logical
  but unprioritized against business value.
- Rec: Brian set priority order + target timeframe (already an
  open input) — PROPOSE FOR BRIAN (already tracked).

## U03 — Reader
- GOV PASS · DATA PASS · SEC N/A · IMP NYT · GUI NYT · REC NYT ·
  AUD NYT · MVP NYT.
- Finding: read-only consumption path is thin — no export/read
  API documented for end users until M03 export + M04 GUI.
- Rec: ensure M03 export (REQ-16/17) delivers standalone value
  before GUI — CARRY FORWARD (already scoped).

## U04 — Contributor
- GOV PASS · DATA PASS · SEC CONDITIONAL (authz on import) ·
  IMP CONDITIONAL · GUI NYT · REC NYT · AUD CONDITIONAL · MVP NYT.
- Finding: CONTRIBUTING.md deferred to M07 (#41); external
  contribution impossible before then — acceptable for MVP but
  should be explicit.
- Rec: none new — already tracked via #41/D-12.

## P01 — Principal TPM
- GOV PASS · DATA PASS · SEC PASS(plan) · IMP PASS(plan) ·
  GUI NYT · REC NYT · AUD PASS(plan) · MVP CONDITIONAL.
- Finding: requirement IDs unique; traceability complete;
  decision statuses now precise (APPROVED DIRECTION vs
  PROPOSED).
- Rec: none — planning artifacts meet bar.

## P02 — Senior Program Manager
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP CONDITIONAL ·
  GUI NYT · REC NYT · AUD CONDITIONAL · MVP CONDITIONAL.
- **Dissent preserved:** "M03's 29 REQs may exceed one reviewable
  cycle; optional split M03a/M03b is Brian's sequencing choice."
  B-04 records-only direction reduces but does not eliminate
  the concern — 29 REQs still span templates, import, staging,
  export, round-trip, security.
- Rec: at M03 authorization, Brian choose single cycle vs
  M03a/M03b split — PROPOSE FOR BRIAN (sequencing).
- Five Whys: why does size matter? → reviewability + rollback
  granularity → milestone-gated flow tolerates either → Brian's
  call, not a defect.

## P03 — Senior Engineering Manager
- GOV PASS · DATA PASS · SEC PASS(plan) · IMP PASS(plan) ·
  GUI NYT · REC NYT · AUD PASS(plan) · MVP CONDITIONAL.
- Finding: module boundaries clean; staging isolation preserves
  M02 invariants; error taxonomy machine-readable.
- Rec: none.

## P04 — Senior PMO/Governance Director
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP CONDITIONAL ·
  GUI NYT · REC NYT · AUD CONDITIONAL · MVP CONDITIONAL.
- Finding: append-only decision history intact; D-17..D-22
  statuses precise; no silent approvals.
- Rec: keep decision ledger as single source — already doing.

## P05 — Senior Data Migration Architect
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP CONDITIONAL ·
  GUI NYT · REC NYT · AUD CONDITIONAL · MVP CONDITIONAL.
- Finding: canonical row model good; **person/role resolution
  strategy underspecified** — fuzzy vs exact matching, "create-
  new" flags, and spreadsheet-vs-canonical person identity need
  explicit contract before build.
- Rec: add REQ-level detail or design-note for person/role
  resolution semantics in M03 — APPLY NOW (draft planning doc).

## P06 — Senior Business Systems Analyst
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP PASS(plan) ·
  GUI NYT · REC NYT · AUD CONDITIONAL · MVP CONDITIONAL.
- Finding: error taxonomy actionable; row-level errors carry
  line+field+suggestion.
- Rec: none.

## P07 — Senior Security Architect
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP CONDITIONAL ·
  GUI NYT · REC NYT · AUD CONDITIONAL · MVP CONDITIONAL.
- Finding: SEC-01..14 coverage strong; ezodf correction applied;
  threat model still #37/D-09 OPEN — M03 hostile-file defenses
  proceed without full threat model (acceptable, documented).
- Rec: pull #37 earlier if M03 build starts before M06 —
  PROPOSE FOR BRIAN (timing already D-09).

## P08 — Senior UX/Accessibility Architect
- GOV PASS · DATA PASS · SEC N/A · IMP CONDITIONAL (contracts
  only) · GUI NYT · REC NYT · AUD NYT · MVP NYT.
- Finding: error payloads machine-readable; AA validation is
  M04 — contract review only, correctly gated.
- Rec: none.

## P09 — Principal AI Orchestration Architect
- GOV PASS · DATA PASS · SEC PASS(plan) · IMP PASS(plan) ·
  GUI NYT · REC NYT · AUD PASS(plan) · MVP CONDITIONAL.
- Finding: match suggestions human-gated; no AI auto-accept;
  AI readiness deferred M05/M07 consistently.
- Rec: none.

## P10 — Principal DevSecOps Architect
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP CONDITIONAL ·
  GUI CONDITIONAL · REC NYT · AUD CONDITIONAL · MVP CONDITIONAL.
- Finding: async job lifecycle planned; golden-file corpus good;
  perf thresholds honestly D-06-gated; **no load-test plan for
  import pipeline beyond PERF-01..04 placeholders**.
- Rec: expand PERF test definitions with concrete fixture sizes
  + timing assertions before M03 build — APPLY NOW (test plan).

## P11 — Senior Open-Source Maintainer
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP CONDITIONAL ·
  GUI NYT · REC NYT · AUD CONDITIONAL · MVP CONDITIONAL.
- Finding: license evidence now accurate (ezodf MIT, odfpy
  dual); odfpy maintenance is minimal — supply-chain/maintenance
  risk real; #36 LICENSE still open.
- Rec: pin dependency versions + record license texts in repo
  when deps are added — CARRY FORWARD (M03 build gate).

## P12 — Principal Frontend Experience Architect
- GOV PASS · DATA PASS · SEC N/A · IMP CONDITIONAL · GUI NYT ·
  REC NYT · AUD NYT · MVP NYT.
- Finding: no UI in M03; contracts don't preclude AA.
- Rec: none.

## V01 — Senior TPM Governance Auditor
- GOV PASS · DATA PASS · SEC PASS(plan) · IMP PASS(plan) ·
  GUI NYT · REC NYT · AUD PASS(plan) · MVP CONDITIONAL.
- Finding: every REQ has test mapping + persona owner + decision
  status; reconciliation counts reconcile exactly.
- Rec: none.

## V02 — Senior Data Integrity Architect
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP CONDITIONAL ·
  GUI NYT · REC NYT · AUD CONDITIONAL · MVP CONDITIONAL.
- Finding: atomic staging + immutability invariants well-specified;
  **round-trip loss manifest rules need her sign-off criteria**
  (what counts as acceptable loss vs FAIL).
- Rec: define loss-manifest acceptance rubric in SPREADSHEET_SPEC
  update — APPLY NOW (planning doc).

## V03 — Senior Application Security Auditor
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP CONDITIONAL ·
  GUI NYT · REC NYT · AUD CONDITIONAL · MVP NYT.
- Finding: SEC fixtures comprehensive; formula-injection +
  zip-bomb coverage planned but not executed.
- Rec: none beyond existing SEC test plan.

## V04 — Senior Accessibility/UX Auditor
- GOV PASS · DATA PASS · SEC N/A · IMP CONDITIONAL · GUI NYT ·
  REC NYT · AUD NYT · MVP NYT.
- Finding: A11Y-01 design-review gate appropriate.
- Rec: none.

## V05 — Senior Release Assurance Director
- GOV PASS · DATA PASS · SEC CONDITIONAL · IMP CONDITIONAL ·
  GUI CONDITIONAL · REC NYT · AUD CONDITIONAL · MVP CONDITIONAL.
- Finding: test matrix honest (all PLANNED); M03 exit needs
  executed evidence; UAT cannot be simulated.
- Rec: none.

## X02 — Privacy and Data Lifecycle Reviewer
- GOV CONDITIONAL · DATA CONDITIONAL · SEC CONDITIONAL ·
  IMP CONDITIONAL · GUI NYT · REC NYT · AUD CONDITIONAL · MVP NYT.
- Finding: REQ-22 correctly BLOCKED on #51; metadata stripping
  proposed; **uploaded source files create a new personal-data
  surface needing retention schedule + erasure path before any
  production import**; synthetic fixtures OK.
- Rec: retention schedule for import staging files must be part
  of #51 resolution — CARRY FORWARD (linked to #51).

## Tally (this review dimension)

PASS-direction: GOV 22/22 plan-level · DATA 22/22 · IMP plan
~20 · MVP ~0 (all gated). CONDITIONAL concentrated on open
decisions — expected and honest. FAIL: 0. NYT where no
implementation exists.

## Material Five Whys

1. **Why is MVP all-conditional?** → every release gate depends
   on open Brian decisions (license, thresholds, platform,
   metrics) → decisions are the critical path, not code.
2. **Why does IMP carry the most conditions?** → largest new
   attack/data surface (file parsing) + retention unknowns →
   mitigations specified; execution gated on B-02/B-05/B-06.
3. **Why no FAIL anywhere?** → planning artifacts are internally
   consistent and fail-closed; defects would surface at build —
   CONDITIONAL is the honest verdict, not PASS.
