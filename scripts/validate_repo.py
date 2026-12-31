#!/usr/bin/env python3
"""Repository validation for Open RACI Manager.

Checks:
1. Required repository files and directory structure exist.
2. Markdown internal links resolve to existing files.
3. Governance consistency: draft/approved status labels present,
   required governance docs contain key sections.

Exit code 0 = all checks passed, 1 = failures found.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_DIRS = [
    ".github/ISSUE_TEMPLATE",
    ".github/PULL_REQUEST_TEMPLATE",
    ".github/workflows",
    "docs/requirements",
    "docs/architecture",
    "docs/governance",
    "docs/personas",
    "docs/testing",
    "docs/decisions",
    "docs/user-guides",
    "roadmap",
    "project",
    "frontend",
    "backend",
    "tests",
    "templates",
]

REQUIRED_FILES = [
    "README.md",
    ".github/PULL_REQUEST_TEMPLATE/PULL_REQUEST_TEMPLATE.md",
    "docs/governance/DEVIN_INSTRUCTIONS.md",
    "docs/governance/BRANCH_POLICY.md",
    "docs/governance/GLOSSARY.md",
    "docs/governance/CONTRIBUTOR_POLICY.md",
    "docs/governance/MILESTONE_COMPLETION_POLICY.md",
    "docs/requirements/REQUIREMENTS.md",
    "docs/requirements/TRACEABILITY.md",
    "docs/architecture/ARCHITECTURE.md",
    "docs/architecture/SCALABILITY.md",
    "docs/architecture/AI_READINESS.md",
    "docs/architecture/API_STANDARDS.md",
    "docs/architecture/DATA_MODEL.md",
    "docs/architecture/MODULES.md",
    "docs/architecture/DATA_MODEL_M02.md",
    "docs/architecture/AUTHZ_MODEL.md",
    "docs/architecture/OWNERSHIP_STATE_MACHINE.md",
    "docs/architecture/SPREADSHEET_SPEC.md",
    "docs/architecture/API_CONTRACTS.md",
    "docs/architecture/AUDIT_RETENTION.md",
    "docs/architecture/SECURITY_SCALABILITY.md",
    "docs/architecture/TESTING_ARCHITECTURE.md",
    "docs/architecture/M02_DECISION_PACKAGE.md",
    "docs/architecture/M02_DECISION_CROSSWALK.md",
    "docs/personas/USER_PERSONAS.md",
    "docs/personas/SME_PERSONAS.md",
    "docs/personas/PERMISSIONS.md",
    "docs/testing/TEST_PLAN.md",
    "docs/testing/TEST_CASES.md",
    "docs/testing/UAT_PLAN.md",
    "docs/testing/TEST_EVIDENCE.md",
    "docs/testing/PERFORMANCE_TEST_PLAN.md",
    "docs/testing/AI_SAFETY_TEST_PLAN.md",
    "docs/testing/MILESTONE_ACCEPTANCE_LEDGER.md",
    "docs/testing/M02_PLANNING_LEDGER.md",
    "docs/testing/UI_QUALITY_CHECKLIST.md",
    "roadmap/ROADMAP.md",
    "roadmap/MILESTONES.md",
    "project/ISSUE_LOG.md",
    "project/RISK_REGISTER.md",
    "project/DECISION_LOG.md",
    "project/STATUS.md",
]

# Docs that must carry a STATUS label (draft vs approved).
STATUS_LABELLED = [
    "docs/requirements/REQUIREMENTS.md",
    "docs/requirements/TRACEABILITY.md",
    "docs/architecture/ARCHITECTURE.md",
    "docs/architecture/SCALABILITY.md",
    "docs/architecture/AI_READINESS.md",
    "docs/architecture/API_STANDARDS.md",
    "docs/architecture/DATA_MODEL.md",
    "docs/architecture/MODULES.md",
    "docs/architecture/DATA_MODEL_M02.md",
    "docs/architecture/AUTHZ_MODEL.md",
    "docs/architecture/OWNERSHIP_STATE_MACHINE.md",
    "docs/architecture/SPREADSHEET_SPEC.md",
    "docs/architecture/API_CONTRACTS.md",
    "docs/architecture/AUDIT_RETENTION.md",
    "docs/architecture/SECURITY_SCALABILITY.md",
    "docs/architecture/TESTING_ARCHITECTURE.md",
    "docs/architecture/M02_DECISION_PACKAGE.md",
    "docs/architecture/M02_DECISION_CROSSWALK.md",
    "docs/personas/USER_PERSONAS.md",
    "docs/personas/SME_PERSONAS.md",
    "docs/personas/PERMISSIONS.md",
    "docs/testing/TEST_PLAN.md",
    "docs/testing/TEST_CASES.md",
    "docs/testing/UAT_PLAN.md",
    "docs/testing/PERFORMANCE_TEST_PLAN.md",
    "docs/testing/AI_SAFETY_TEST_PLAN.md",
    "docs/testing/MILESTONE_ACCEPTANCE_LEDGER.md",
    "docs/testing/M02_PLANNING_LEDGER.md",
    "docs/testing/UI_QUALITY_CHECKLIST.md",
    "docs/governance/MILESTONE_COMPLETION_POLICY.md",
    "roadmap/ROADMAP.md",
]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def check_paths(failures):
    for d in REQUIRED_DIRS:
        if not (ROOT / d).is_dir():
            failures.append(f"Missing directory: {d}")
    for f in REQUIRED_FILES:
        if not (ROOT / f).is_file():
            failures.append(f"Missing file: {f}")


def check_links(failures):
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts or "node_modules" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="replace")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                failures.append(
                    f"Broken link in {md.relative_to(ROOT)}: {target}"
                )


def check_status_labels(failures):
    for f in STATUS_LABELLED:
        p = ROOT / f
        if not p.is_file():
            continue  # already reported by check_paths
        text = p.read_text(encoding="utf-8", errors="replace")
        if "STATUS" not in text.upper():
            failures.append(f"Missing STATUS label: {f}")


def check_governance(failures):
    devin = ROOT / "docs/governance/DEVIN_INSTRUCTIONS.md"
    if devin.is_file():
        text = devin.read_text(encoding="utf-8", errors="replace")
        for phrase in ["NON-NEGOTIABLE RULES", "ARCHITECTURE REQUIREMENTS",
                       "USER PERSONAS", "QUALITY REQUIREMENTS"]:
            if phrase not in text:
                failures.append(
                    f"DEVIN_INSTRUCTIONS.md missing section: {phrase}"
                )
    ms = ROOT / "roadmap/MILESTONES.md"
    if ms.is_file():
        text = ms.read_text(encoding="utf-8", errors="replace")
        for m in ["M01", "M02", "M03", "M04", "M05", "M06", "M07"]:
            if m not in text:
                failures.append(f"MILESTONES.md missing {m}")


def main():
    failures = []
    check_paths(failures)
    check_links(failures)
    check_status_labels(failures)
    check_governance(failures)

    if failures:
        print("VALIDATION FAILED")
        for f in failures:
            print(f"  - {f}")
        print(f"\n{len(failures)} failure(s)")
        return 1

    print("VALIDATION PASSED: structure, links, and governance checks OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
