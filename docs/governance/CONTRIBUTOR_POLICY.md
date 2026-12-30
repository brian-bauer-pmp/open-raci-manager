# CONTRIBUTOR POLICY — Open RACI Manager

## Roles

- **Product Owner (Brian Bauer):** sole authority to approve and
  merge pull requests. Final arbiter of requirements and scope.
- **Development Agent (Devin):** executes tasks on branches,
  opens pull requests, never merges.
- **Subject Matter Experts:** validate RACI domain rules and UAT.

## Contribution rules

1. Work only on branches per `docs/governance/BRANCH_POLICY.md`.
2. Every change must link to a GitHub Issue or roadmap item.
3. Never commit credentials, secrets, or confidential data.
   Use synthetic test data only.
4. Documentation changes follow the same PR and review process
   as code changes.
5. Architectural changes require an ADR in `docs/decisions/`
   before implementation.
6. Scope changes require explicit approval from Brian Bauer;
   do not implement unapproved requirements.
7. Keep `project/` logs synchronized with GitHub Issues,
   Milestones, and Projects.
8. All PRs must include executed test evidence; unexecuted
   tests must be labeled as such.
9. AI-generated content (code or docs) is subject to the same
   review standards as human-authored content.

## Definition of done

A change is done when:

- It is merged via an approved PR.
- Required test categories (T1–T3 for application changes)
  have been executed with recorded evidence.
- Documentation, traceability, and logs are updated.
- GitHub tracking reflects the change status.
