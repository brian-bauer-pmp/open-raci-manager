# GLOSSARY — Open RACI Manager

Consistent terminology is required across all documentation,
code, and UI copy. Terms below are normative.

| Term | Definition |
|------|------------|
| RACI | Responsibility assignment matrix: Responsible, Accountable, Consulted, Informed |
| RACI Matrix | A single matrix assigning RACI roles to activities and persons |
| RACI Version | An immutable snapshot of a RACI matrix at a point in time |
| Activity | A discrete piece of work within a RACI matrix |
| Role | A function or position (e.g., Project Manager) that persons may hold |
| Person | An individual who can be assigned RACI responsibilities |
| Assignment | The RACI designation of a person to an activity |
| Match | A proposed link between a spreadsheet row and an existing matrix record |
| Suggested Match | A machine-proposed match requiring human confirmation before acceptance |
| Reconciliation | The process of aligning imported spreadsheet data with existing records |
| Ownership Transfer | A signed change of accountability for an activity between persons |
| Sign-off | Explicit human approval recorded for an ownership transfer |
| Signatory | A person explicitly designated as authorized to sign a specific ownership transfer; authority is independent of application role |
| Authorized Signatory | A signatory holding a valid designation for the transfer in question |
| Secondary Signatory | An additional designated signatory required by transfer quorum rules (PR-09) |
| Self-approval | Prohibited act of signing a transfer one proposed or initiated |
| Publish | The act of making a draft RACI version immutable and current |
| Audit Record | An immutable log entry recording who changed what and when |
| Persona | A defined user class with fixed permissions (see `docs/personas/`) |
| Administrator (TPM) | U01 — manages users, matrices, and publishes versions |
| Executive | U02 — read-only oversight with reporting access |
| Reader | U03 — read-only access to published matrices |
| Contributor | U04 — proposes edits subject to approval |
| AI Recommendation | Any suggestion produced by AI features; always requires human authorization |
| Module | A bounded unit of the modular monolith with a documented interface |
