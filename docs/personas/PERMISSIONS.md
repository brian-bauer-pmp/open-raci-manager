# PERMISSIONS — Open RACI Manager

> **STATUS: DRAFT** — permission matrix pending Brian's approval.
> Enforcement is server-side (FR-06); UI restrictions are cosmetic.

## Permission matrix

| Capability | U01 Admin (TPM) | U02 Executive | U03 Reader | U04 Contributor |
|------------|:-:|:-:|:-:|:-:|
| View published matrices | ✅ | ✅ | ✅ | ✅ |
| View draft matrices | ✅ | ❌ | ❌ | own drafts |
| Create/edit matrices | ✅ | ❌ | ❌ | drafts only |
| Import spreadsheets | ✅ | ❌ | ❌ | ❌ |
| Confirm/reject match suggestions | ✅ | ❌ | ❌ | ❌ |
| Propose ownership transfer | ✅ | ❌ | ❌ | ✅ |
| Sign off ownership transfer | ✅ | ❌ | ❌ | ❌ |
| Publish RACI version | ✅ | ❌ | ❌ | ❌ |
| Manage users | ✅ | ❌ | ❌ | ❌ |
| View audit records | ✅ | summary | ❌ | ❌ |
| Enable/disable AI features | ✅* | ❌ | ❌ | ❌ |
| Approve AI recommendations | ✅ | ❌ | ❌ | ❌ |

\* Requires Brian's approval via PR to enable any AI feature.

## Prohibited actions (all personas)

- AI may not approve ownership changes.
- AI may not publish RACI versions.
- No persona may bypass server-side authorization.
- No user may modify immutable published versions or audit records.

## Negative authorization tests required

For each ✅-restricted cell above, a negative test must verify the
denied persona receives an authorization failure server-side
(see `docs/testing/TEST_CASES.md`).
