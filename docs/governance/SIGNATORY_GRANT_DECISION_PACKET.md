# SIGNATORY-GRANT GOVERNANCE DECISION PACKET — >90-day renewals
Version: 0.2 | Status: DIRECTION APPROVED (Option B named roster + SoD) — Brian DEVIN-019 WP1; approver names/delegation/>90d implementation remain OPEN |
Owner: Brian Bauer | Author: Devin (DEVIN-018 work package C) |
Date: 2026-12-31 | Linked: G8, R-15 residual, signatory_grants
table, migration 0003, AUTHZ_MODEL.md, PR-24/FR-04.6

## Current state (verified in code)

- `signatory_grants.valid_until` defaults to +90 days and is
  **hard-capped at 90 days**; requests beyond → 422
  "exceeds 90-day cap… approver roster unresolved (BLOCKED)".
- `POST /signatory-grants/{id}/renew` beyond the 90-day window
  → 422 BLOCKED; self-renewal → 403; revoked → 409;
  `renewal_count++`; before/after audit events.
- The >90-day path is **fail-closed by design** — no approver
  identity is invented; the system refuses rather than guesses.
- Signatory authority is **independent of application role**
  (PR-24/FR-04.6): any persona may sign when designated;
  self-approval prohibited; designation still required.

**Distinction preserved:** product signatories (transfer
sign-off authority inside the app) are NOT the same as GitHub
PR merge authority (Brian alone). This packet concerns only
the product-level approver roster for long-duration grants.

## The open problem

Renewals past 90 days need an **independent approver** — someone
to vouch that a long-lived signatory grant remains legitimate.
No roster exists; G8 left it unresolved. Until Brian defines
it, the cap correctly fails closed.

## Approver-roster options

| Option | Model | Pros | Cons / risks | Affected personas | Tests required after ratification |
|---|---|---|---|---|---|
| A — Single executive approver | U02 (Executive) approves all >90d renewals | Simple; clear authority; executive owns risk | Bottleneck; single point of failure; U02 may not be available | U02 (approver), U01 (requester path), V01 (audit) | Approver-authz tests; >90d renewal happy/denied paths; audit completeness |
| B — Designated approver roster | Small named list (e.g., U01+U02 or Brian-designated SMEs) approved via governance doc | Redundancy; separation of duties possible | Roster maintenance; needs appointment record | All listed approvers; P04 (governance review) | Roster-membership tests; multi-approver quorum option; revocation of approver itself |
| C — Quorum (m-of-n) | e.g., 2 of 3 designated approvers must approve | Strongest SoD; matches future M06 quorum design | Most complex; premature before M06 state machine exists | Approvers + P04/V01 | Quorum state machine tests (M06 scope) |
| D — Time-boxed exception process | Brian approves each >90d renewal manually via issue/PR | Zero build; full human control | Doesn't scale; manual toil; still needs policy text | Brian | Process documentation only |

**Devin recommendation:** Option B as the MVP model — a named
roster of 2–3 approvers defined in an approver-registry
document, with Option A as acceptable MVP-minimum if Brian
prefers simplicity. Option C belongs to M06 state-machine
design; Option D is the status quo and already works
(fail-closed + manual workaround).

## Separation-of-duties checks (required regardless of option)

- Approver cannot approve their own grant renewal (self-approval
  already prohibited — extend to approver role).
- Grant requester ≠ approver.
- Approver roster changes themselves require Brian approval +
  audit event.
- Every >90d approval/denial emits audit events with real
  actor_role (denial-audit pattern already implemented).

## Brian decision form

| Decision | Options | Devin recommendation |
|---|---|---|
| Roster model | A / B / C / D | B (A acceptable for MVP) |
| Approver identities | Brian names them (cannot be invented by Devin) | — |
| Quorum requirement | single / m-of-n | single for MVP; quorum at M06 |
| Roster review cadence | per-milestone / quarterly / ad hoc | per-milestone |
| Revocation path | approver removal process | Brian-only, audited |

**Until Brian decides:** >90d renewals remain fail-closed
(422 BLOCKED). No approver is created, no cap relaxed, no M06
workflow implemented. Tests GRANT-01..03 continue to prove the
fail-closed behavior.
