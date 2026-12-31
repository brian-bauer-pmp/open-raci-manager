# PERMISSIONS — Open RACI Manager

> **STATUS: APPROVED — Brian's DEVIN-022 ratification (2026-12-31); see docs/governance/M02_DOCUMENT_RATIFICATION_PACKETS.md (issue #3).**
> Enforcement is server-side (FR-06/FR-04); UI restrictions are
> cosmetic. Corrected DEVIN-005: signatory authority is independent
> of application role.
>
> Reviewer personas (P01–P12, V01–V05, X02) hold **no application
> permissions** — they review artifacts and evidence; they are not
> application users. The active app-user panel is U01–U04; the
> active review panel is 22 personas (21 historical + X02,
> activated DEVIN-017).

## Permission matrix

| Capability | U01 Admin (TPM) | U02 Executive | U03 Reader | U04 Contributor |
|------------|:-:|:-:|:-:|:-:|
| View published matrices | ✅ | ✅ | ✅ | ✅ |
| View draft matrices | ✅ | ❌ | ❌ | own drafts |
| Create/edit matrices | ✅ | ❌ | ❌ | drafts only |
| Import spreadsheets | ✅ | ❌ | ❌ | ❌ |
| Confirm/reject match suggestions | ✅ | ❌ | ❌ | ❌ |
| Propose ownership transfer | ✅ | ❌ | ❌ | ✅ |
| Sign off ownership transfer | if designated signatory | if designated signatory | if designated signatory | **if designated signatory** |
| Perform admin reassignment | ✅ (independent auth required, PR-22) | ❌ | ❌ | ❌ |
| Publish RACI version | ✅ | ❌ | ❌ | ❌ |
| Manage users | ✅ | ❌ | ❌ | ❌ |
| View audit records | ✅ | summary | ❌ | ❌ |
| Enable/disable AI features | ✅* | ❌ | ❌ | ❌ |
| Approve AI recommendations | ✅ | ❌ | ❌ | ❌ |

\* Requires Brian's approval via PR to enable any AI feature.

## Signatory authority model (corrected DEVIN-005)

1. **Four application roles only:** U01 Administrator, U02 Executive,
   U03 Reader, U04 Contributor. No fifth role exists.
2. **Signatory authority is independent of role** (PR-24/FR-04.6):
   any persona — including U04 Contributor — may sign an
   ownership-transfer request **only when explicitly designated as
   an authorized signatory** for that transfer.
3. **Undesignated signing is prohibited** for every persona,
   including U01 (designation still required; role alone does not
   confer sign-off rights).
4. **Self-approval prohibited:** the actor who proposed or initiated
   a transfer may not sign off on it (separation of duties).
5. **Secondary signatories** (PR-09) may be designated per transfer;
   quorum rules TBD.
6. **Timestamped sign-offs** (PR-21) are recorded in the audit
   trail with signatory identity and authority basis.
7. **Admin reassignment** (PR-10/PR-22) requires authorization
   independent of the initiating actor.

## Prohibited actions (all personas)

- AI may not approve ownership changes.
- AI may not publish RACI versions.
- No persona may bypass server-side authorization.
- No user may modify immutable published versions or audit records.
- No user may sign a transfer without explicit signatory designation.
- No user may sign off on a transfer they proposed or initiated.

## Negative authorization tests required

For each restricted cell above, a negative test must verify the
denied persona receives an authorization failure server-side.
Signatory-specific cases: undesignated U04 sign attempt → denied;
designated U04 sign attempt → allowed; self-sign attempt → denied
(see `docs/testing/TEST_CASES.md` SIGN-* cases).
