# OWNERSHIP APPROVAL STATE MACHINE — M02 (PROPOSED)

> **STATUS: APPROVED — Brian's DEVIN-022 ratification (2026-12-31); see docs/governance/M02_DOCUMENT_RATIFICATION_PACKETS.md (issues #14/#18 — M02 foundation
> scope; D2 + G1 originally approved DEVIN-010/011: owner
> acceptance mandatory, quorum default = 1 primary + 0
> secondary + owner acceptance, revision-bound signatures).
> **Carry-over to M06:** approval status-transition validity
> matrix, supersession semantics, routed_by freeze resolution,
> hash-chain writer — explicitly deferred, not part of M02
> acceptance.**
> Implements PR-08/09/10/21/22/24; FR-04.1–04.9.

## States

```
DRAFT ──submit──> SUBMITTED ──route──> PENDING_APPROVAL
                     │                      │
                     │                 approve (quorum met)
                     │                      ▼
                     │                  APPROVED ──> EFFECTIVE
                     │                      │
                     │                 reject ▼
                     │                  REJECTED (terminal)
                     │                 return ▼
                     └──cancel──> CANCELLED  RETURNED_FOR_REVISION
                                    (terminal)      │
                                            resubmit└──> SUBMITTED
PENDING_APPROVAL ──supersede──> SUPERSEDED (terminal)
```

Any non-terminal state → `CANCELED` by proposer or U01.
`APPROVED` becomes effective only when, for the CURRENT `revision`:
(a) the incoming owner's `accept` signature is recorded AND
(b) the configured quorum of primary/secondary signatory
`approve` signatures is met. A `reject` or `return` from any
required signatory short-circuits to REJECTED /
RETURNED_FOR_REVISION respectively. Revision increments supersede
the open request (see Signature requirements).

## Transition rules

| From | To | Trigger | Authorized actor |
|------|----|---------|------------------|
| DRAFT | SUBMITTED | submit | proposer (U01/U04) |
| SUBMITTED | PENDING_APPROVAL | route to signatories | U01 |
| PENDING_APPROVAL | APPROVED | configured quorum met AND owner-acceptance signature recorded | system (on last required signature) |
| PENDING_APPROVAL | REJECTED | any required signatory rejects | designated signatory |
| PENDING_APPROVAL | RETURNED_FOR_REVISION | signatory returns w/ comment | designated signatory |
| RETURNED_FOR_REVISION | SUBMITTED | resubmit (revision++) | proposer |
| any non-terminal | CANCELED | cancel | proposer or U01 |
| any non-terminal | SUPERSEDED | newer transfer for same row | U01 |
| APPROVED | EFFECTIVE | auto on approval quorum | system |

## Signature requirements (D2 — DEVIN-010)

- **Incoming accountable-owner acceptance is MANDATORY:** the
  proposed new Accountable must record an explicit `accept`
  signature before APPROVED is reachable. This is separate from
  and in addition to any signatory quorum.
- **Approval quorum is configurable (G1 — APPROVED default,
  DEVIN-011):** counts come from `approval_policies` rows (scoped
  global→org→project→matrix, most-specific wins):
  `min_primary_signatories`, `min_secondary_signatories`,
  `owner_acceptance_required`. **Approved default: 1 authorized
  primary approval + explicit incoming-owner acceptance + 0
  secondary approvals.** Scoped policies may raise secondary
  requirements; independent signatory authorization and
  separation of duties always apply.
- **Exact-revision binding:** each `approval_requests` row is
  UNIQUE per `(transfer_id, revision)` and immutable once routed.
  `signatures` carry a denormalized `revision` that must equal the
  request's — **DB-enforced** via composite FK
  `(approval_request_id, revision) → approval_requests(id,
  revision)` (migration `0002`, DEVIN-013). Any material change →
  `current_revision++` → prior
  request auto-`superseded` → new request routed → all prior
  signatures invalid for the new revision (stale approvals cannot
  carry over).
- **Secondary signatories (PR-09):** designated via scoped,
  time-limited `signatory_grants` (D3: max 90 days default,
  renewable only by authorized recorded action); stored on the
  request at routing time (immutable snapshot of designees).
- **Timestamped** signatures (PR-21): `signed_at` server-side;
  identity + grant reference preserved.
- **Self-approval prohibited:** signatory_user_id ≠
  transfer.created_by and ≠ proposer; the incoming owner cannot
  `accept` a transfer they initiated; no user may hold both
  proposer and signatory roles on the same transfer.

## Administrative exceptions

- `admin_reassignments` is a separate, audited path (not a state
  in this machine): requires `initiated_by` (U01) and independent
  `authorized_by` (another U01 or designated authority, PR-22).
  Produces audit event; does not reuse signature quorum.

## Prohibited transitions

- Signing on behalf of another user (identity must match grant).
- Approving a superseded/returned revision.
- Any transition by AI or by the proposer on approval steps.
- Direct DRAFT→APPROVED (must pass SUBMITTED→PENDING_APPROVAL).

## Audit events emitted

`transfer.draft`, `transfer.submit`, `transfer.route`,
`signature.record`, `transfer.approve`, `transfer.reject`,
`transfer.return`, `transfer.cancel`, `transfer.supersede`,
`admin_reassign.execute` — all with actor, revision, timestamp.
