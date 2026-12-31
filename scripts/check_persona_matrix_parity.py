#!/usr/bin/env python3
"""Persona coverage matrix parity check (DEVIN-017).

Verifies that docs/personas/PERSONA_COVERAGE_MATRIX.xlsx and its
Markdown companion PERSONA_COVERAGE_MATRIX.md carry identical
cell values for every sheet/row/column. Also enforces panel
rules: 22 active personas (21 historical + X02), X01/X03/X04
not active, unique IDs, no duplicate rows.

Usage: python scripts/check_persona_matrix_parity.py
Exit 0 = pass, 1 = failures. DEVIN_REPO_ROOT overrides root for
isolated negative fixtures.
"""
import os
import re
import sys
from pathlib import Path

try:
    import openpyxl
except ImportError:
    print("FAIL: openpyxl not installed")
    sys.exit(1)

ROOT = Path(os.environ.get("DEVIN_REPO_ROOT",
                           Path(__file__).resolve().parent.parent))
XLSX = ROOT / "docs/personas/PERSONA_COVERAGE_MATRIX.xlsx"
MD = ROOT / "docs/personas/PERSONA_COVERAGE_MATRIX.md"

ACTIVE_21 = ([f"U{i:02d}" for i in range(1, 5)]
             + [f"P{i:02d}" for i in range(1, 13)]
             + [f"V{i:02d}" for i in range(1, 6)])
CANDIDATES = ["X01", "X02", "X03", "X04"]


def norm(v):
    if v is None:
        return ""
    return str(v).strip()


def xlsx_cells(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    sheets = {}
    for ws in wb.worksheets:
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
        while rows and all(norm(v) == "" for v in rows[-1]):
            rows.pop()
        ncol = max(len(r) for r in rows) if rows else 0
        sheets[ws.title] = [[norm(r[i]) if i < len(r) else ""
                             for i in range(ncol)] for r in rows]
    return sheets


def md_tables(text):
    """Return {sheet_title: list-of-rows} parsed from '## Sheet: X'."""
    sheets = {}
    cur = None
    for line in text.splitlines():
        m = re.match(r"^## Sheet: (.+)$", line.strip())
        if m:
            cur = m.group(1).strip()
            sheets[cur] = []
            continue
        if cur and line.strip().startswith("|"):
            # split on unescaped pipes only (cell text may contain \|)
            cells = [c.strip() for c in
                     re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            # skip separator rows
            if all(set(c) <= set("-: ") for c in cells):
                continue
            # unescape markdown pipes
            cells = [c.replace("\\|", "|") for c in cells]
            sheets[cur].append(cells)
    return sheets


def main():
    failures = []
    if not XLSX.is_file():
        failures.append("missing PERSONA_COVERAGE_MATRIX.xlsx")
    if not MD.is_file():
        failures.append("missing PERSONA_COVERAGE_MATRIX.md")
    if failures:
        print("PARITY VALIDATION FAILED")
        for f in failures:
            print("  -", f)
        return 1

    xs = xlsx_cells(XLSX)
    md = md_tables(MD.read_text(encoding="utf-8"))

    if set(xs) != set(md):
        failures.append(f"sheet mismatch: xlsx={sorted(xs)} md={sorted(md)}")

    for name, xrows in xs.items():
        mrows = md.get(name, [])
        if len(xrows) != len(mrows):
            failures.append(f"{name}: row count xlsx={len(xrows)} "
                            f"md={len(mrows)}")
            continue
        for i, (xr, mr) in enumerate(zip(xrows, mrows)):
            ncol = max(len(xr), len(mr))
            xr += [""] * (ncol - len(xr))
            mr += [""] * (ncol - len(mr))
            for j, (a, b) in enumerate(zip(xr, mr)):
                if a != b:
                    failures.append(
                        f"{name} row{i} col{j}: xlsx={a!r} md={b!r}")

    # Panel rules on the Coverage Matrix sheet
    cm = xs.get("Coverage Matrix", [])
    if cm:
        ids = [r[0] for r in cm[1:] if r and r[0]]
        if len(ids) != len(set(ids)):
            dupes = sorted({i for i in ids if ids.count(i) > 1})
            failures.append(f"duplicate persona IDs: {dupes}")
        status = {r[0]: r[3] for r in cm[1:] if len(r) > 3 and r[0]}
        for pid in ACTIVE_21:
            if status.get(pid) != "Active":
                failures.append(f"{pid}: status={status.get(pid)!r}, "
                                "expected 'Active'")
        if "Active" not in str(status.get("X02", "")):
            failures.append("X02 not marked Active")
        for pid in ("X01", "X03", "X04"):
            if "Active" in str(status.get(pid, "")):
                failures.append(f"{pid} must not be Active")

    if failures:
        print("PARITY VALIDATION FAILED")
        for f in failures:
            print("  -", f)
        print(f"\n{len(failures)} failure(s)")
        return 1
    print("PARITY VALIDATION PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
