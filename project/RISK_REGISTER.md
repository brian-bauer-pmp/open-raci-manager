# RISK REGISTER — Open RACI Manager

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|----|------|-----------|--------|------------|-------|
| R-01 | Approved requirements unavailable; drafts may diverge from intent | High | High | Label all docs DRAFT; require Brian approval before implementation | Brian |
| R-02 | Technology stack undecided delays M02+ | Medium | High | Escalate stack decision as first M02 item | Brian |
| R-03 | Branch protection not enforceable on current GitHub plan | Low | Medium | RESOLVED 2026-12-30: protection configured and API-verified (ADR-001). Residual: required check `validate` CI runs queued — monitor | Devin → Brian |
| R-08 | GitHub Project board unavailable | Low | Low | RESOLVED 2026-12-30: Project #4 created; issues #1–#7 added; Status field set to required workflow statuses | Devin |
| R-09 | GitHub Actions degraded_performance incident blocks required `validate` check on PR #8 | Medium | Medium | Monitor githubstatus.com; do not modify working validation code or bypass checks; CI acceptance item stays open until incident resolves | Devin → GitHub |
| R-04 | Scope creep from unapproved requirements | Medium | High | Strict PR scope; stop-and-ask rule #20 | Devin |
| R-05 | AI features could violate governance if enabled carelessly | Low | High | Disabled-by-default flags; server-side prohibitions; AI-safety tests | Devin |
| R-06 | Spreadsheet formats unknown → import rework | Medium | Medium | Obtain format spec before M03 build (BL-03) | Brian |
| R-07 | Immutable-history requirement conflicts with deletion/GDPR needs | Low | Medium | Escalate conflict per rule #20; propose soft-delete/archive ADR | Brian |
