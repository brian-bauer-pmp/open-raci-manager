#!/usr/bin/env python3
"""Documentation validation for Open RACI Manager (DEVIN-002).

Categories:
  D2 - Markdown formatting and link validation
  D3 - Requirements, personas, and traceability consistency

Usage: python scripts/validate_docs.py [--category D2|D3|ALL]
Exit code 0 = pass, 1 = failures.
"""

import argparse
import os
import re
import sys
from pathlib import Path

# DEVIN_REPO_ROOT allows running checks against an isolated fixture
# tree (used for negative tests) without touching the real repo.
ROOT = Path(
    os.environ.get("DEVIN_REPO_ROOT", Path(__file__).resolve().parent.parent)
)

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
REQ_ID_RE = re.compile(r"\b(?:FR|NFR|PR)-(\d+)\b")
PERSONA_RE = re.compile(r"\bU(\d{2})\b")
MILESTONE_RE = re.compile(r"\bM0([1-7])\b")
TEST_ID_RE = re.compile(r"\b([A-Z]{2,}-(?:\d+))\b")


def markdown_files():
    return [p for p in ROOT.rglob("*.md")
            if ".git" not in p.parts and "node_modules" not in p.parts]


def read(rel):
    p = ROOT / rel
    return p.read_text(encoding="utf-8", errors="replace") if p.is_file() else None


# ---------------- D2: markdown formatting & links ----------------

def check_d2(failures):
    for md in markdown_files():
        rel = md.relative_to(ROOT)
        text = md.read_text(encoding="utf-8", errors="replace")
        lines = text.split("\n")

        if text and not text.endswith("\n"):
            failures.append(f"{rel}: missing trailing newline")

        h1 = sum(1 for l in lines if l.startswith("# "))
        if h1 > 1:
            failures.append(f"{rel}: multiple H1 headings ({h1})")

        fences = sum(1 for l in lines if l.strip().startswith("```"))
        if fences % 2 != 0:
            failures.append(f"{rel}: unbalanced code fences ({fences})")

        for i, line in enumerate(lines, 1):
            if line != line.rstrip():
                failures.append(f"{rel}:{i}: trailing whitespace")

        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if path_part and not (md.parent / path_part).resolve().exists():
                failures.append(f"{rel}: broken link -> {target}")


# ---------------- D3: consistency ----------------

def ids_in(text, pattern):
    return set(pattern.findall(text)) if text else set()


def check_d3(failures):
    req = read("docs/requirements/REQUIREMENTS.md") or ""
    trace = read("docs/requirements/TRACEABILITY.md") or ""
    personas = read("docs/personas/USER_PERSONAS.md") or ""
    perms = read("docs/personas/PERMISSIONS.md") or ""
    roadmap = read("roadmap/ROADMAP.md") or ""
    milestones = read("roadmap/MILESTONES.md") or ""
    test_cases = read("docs/testing/TEST_CASES.md") or ""
    uat = read("docs/testing/UAT_PLAN.md") or ""
    ai_safety = read("docs/testing/AI_SAFETY_TEST_PLAN.md") or ""
    perf = read("docs/testing/PERFORMANCE_TEST_PLAN.md") or ""

    # Requirement IDs defined vs traced (top-level IDs only)
    defined = set(REQ_ID_RE.findall(req))
    traced = set(REQ_ID_RE.findall(trace))
    # Map "FR-3" style: pattern captures digits; reconstruct prefixes
    defined_full = set(re.findall(r"\b(?:FR|NFR|PR)-\d+\b", req))
    traced_full = set(re.findall(r"\b(?:FR|NFR|PR)-\d+\b", trace))
    for rid in sorted(defined_full):
        if rid not in traced_full:
            failures.append(f"D3: requirement {rid} not traced in TRACEABILITY.md")

    # Personas defined vs permission matrix vs traceability
    defined_p = set("U" + d for d in PERSONA_RE.findall(personas))
    perm_p = set("U" + d for d in PERSONA_RE.findall(perms))
    trace_p = set("U" + d for d in PERSONA_RE.findall(trace))
    for p in sorted(defined_p):
        if p not in perm_p:
            failures.append(f"D3: persona {p} missing from PERMISSIONS.md")
        if p not in trace_p:
            failures.append(f"D3: persona {p} missing from TRACEABILITY.md")

    # Milestones M01-M07 in both roadmap docs
    for m in [f"M0{i}" for i in range(1, 8)]:
        if m not in roadmap:
            failures.append(f"D3: {m} missing from ROADMAP.md")
        if m not in milestones:
            failures.append(f"D3: {m} missing from MILESTONES.md")

    # Test IDs referenced in TRACEABILITY must exist in test docs.
    # Only prefixes that denote test cases are checked; requirement
    # IDs (FR/NFR/PR), ADRs, and assignment IDs are ignored.
    test_sources = "\n".join([test_cases, uat, ai_safety, perf])
    known_tests = set(TEST_ID_RE.findall(test_sources))
    test_prefixes = {tid.split("-", 1)[0] for tid in known_tests}
    # Exclude prefixes that are requirement/decision/control IDs,
    # not test cases
    test_prefixes -= {"FR", "NFR", "PR", "ADR", "DEVIN", "CTRL"}
    for tid in sorted(set(TEST_ID_RE.findall(trace))):
        prefix = tid.split("-", 1)[0]
        if prefix in test_prefixes and tid not in known_tests:
            failures.append(
                f"D3: test ID {tid} referenced in TRACEABILITY.md "
                f"not found in testing docs"
            )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--category", default="ALL",
                    choices=["D2", "D3", "ALL"])
    args = ap.parse_args()

    failures = []
    if args.category in ("D2", "ALL"):
        check_d2(failures)
    if args.category in ("D3", "ALL"):
        check_d3(failures)

    label = args.category
    if failures:
        print(f"{label} VALIDATION FAILED")
        for f in failures:
            print(f"  - {f}")
        print(f"\n{len(failures)} failure(s)")
        return 1
    print(f"{label} VALIDATION PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
