# RISK REGISTER — Open RACI Manager

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|----|------|-----------|--------|------------|-------|
| R-01 | Approved requirements unavailable; drafts may diverge from intent | High | High | Label all docs DRAFT; require Brian approval before implementation | Brian |
| R-02 | Technology stack undecided delays M02+ | Medium | High | Escalate stack decision as first M02 item | Brian |
| R-03 | Branch protection not enforceable on current GitHub plan | Medium | Medium | Verify via API; provide manual steps; do not claim protection without evidence | Devin → Brian |
| R-04 | Scope creep from unapproved requirements | Medium | High | Strict PR scope; stop-and-ask rule #20 | Devin |
| R-05 | AI features could violate governance if enabled carelessly | Low | High | Disabled-by-default flags; server-side prohibitions; AI-safety tests | Devin |
| R-06 | Spreadsheet formats unknown → import rework | Medium | Medium | Obtain format spec before M03 build (BL-03) | Brian |
| R-07 | Immutable-history requirement conflicts with deletion/GDPR needs | Low | Medium | Escalate conflict per rule #20; propose soft-delete/archive ADR | Brian |
