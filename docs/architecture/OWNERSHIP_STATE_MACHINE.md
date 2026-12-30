# OWNERSHIP APPROVAL STATE MACHINE — M02 (PROPOSED)

> **STATUS: PROPOSED — Q3/Q4 directionally approved by Brian
> (DEVIN-009); quorum default remains OPEN.**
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
`APPROVED` becomes effective only when ALL required signatures for
the current `revision` are recorded; a newer revision resets
signatures (stale approvals cannot carry over).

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

## Signature requirements

- `approval_requests` binds `revision`; signatures reference
  `(approval_request_id, revision)`.
- Required signatories: designated via `signatory_grants` at
  routing time; stored on the request (immutable once routed).
- **Quorum (Q4, DECIDED direction):** configurable approval quorum
  with a documented default policy. **Incoming accountable-owner
  acceptance is MANDATORY** — the proposed new Accountable must
  record an explicit `accept` signature (decision value
  `'accept'` added to `signatures.decision` CHECK) before the
  transfer can reach APPROVED; this is in addition to any
  signatory quorum. The numeric quorum default (e.g., 1 primary +
  N secondary) is **NOT approved** — remains an open Brian decision.
- **Timestamped** signatures (PR-21): `signed_at` server-side;
  identity + grant reference preserved.
- **Self-approval prohibited:** signatory_user_id ≠
  transfer.created_by and ≠ proposer; the incoming owner cannot
  "accept" a transfer they initiated.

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
