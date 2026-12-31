"""Deterministic validation: header contract, required fields,
role enum, duplicates, exactly-one-A invariant, referential
checks via optional lookup. Produces IMP-* issues only."""
from __future__ import annotations

import re
import unicodedata
from collections import defaultdict

from .canonical import (ROLE_CODES, TEMPLATE_COLUMNS, CanonicalRow,
                        ParsedSheet)
from .errors import ImportIssue, Severity

_HEADER_MAP = {c.lower(): c for c in TEMPLATE_COLUMNS}
_MAX_ROW_TEXT = 10_000


def _norm_header(h: object) -> str:
    if h is None:
        return ""
    s = unicodedata.normalize("NFKC", str(h))
    return re.sub(r"\s+", " ", s).strip().lower()


def _norm_key(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).lower()
    return re.sub(r"\s+", " ", s).strip()


def find_header_row(sheet: ParsedSheet) -> tuple[int, dict[str, int],
                                                list[ImportIssue]]:
    """Return (1-based data-start row index, {canonical_col:
    sheet_col}, issues). Header row itself is reported via
    header_idx-1; returns (-1, {}, [fatal]) when absent."""
    issues: list[ImportIssue] = []
    for idx, row in enumerate(sheet.rows[:20], start=1):
        mapping = {}
        for col, cell in enumerate(row):
            canon = _HEADER_MAP.get(_norm_header(cell))
            if canon and canon not in mapping:
                mapping[canon] = col
        if all(c in mapping for c in TEMPLATE_COLUMNS[:3]):
            return idx + 1, mapping, issues
    seen = set()
    for row in sheet.rows[:20]:
        for cell in row:
            canon = _HEADER_MAP.get(_norm_header(cell))
            if canon:
                seen.add(canon)
    absent = [c for c in TEMPLATE_COLUMNS[:3] if c not in seen]
    issues.append(ImportIssue(
        "IMP-COL-01", Severity.FATAL,
        f"required header columns missing: {', '.join(absent)}",
        sheet=sheet.name, row=None, field="header",
        suggestion="use the standardized template header row"))
    return -1, {}, issues


def to_canonical(sheet: ParsedSheet, header_idx: int,
                 mapping: dict[str, int]) -> tuple[list[CanonicalRow],
                                                  list[ImportIssue]]:
    rows: list[CanonicalRow] = []
    issues: list[ImportIssue] = []
    # header_idx is the 1-based sheet row of the FIRST DATA row
    for offset, raw in enumerate(sheet.rows[header_idx - 1:], start=0):
        row_no = header_idx + offset
        if all(c is None or str(c).strip() == "" for c in raw):
            continue  # skip blank rows silently
        def cell(col: str) -> object:
            ci = mapping.get(col)
            return raw[ci] if ci is not None and ci < len(raw) else None
        activity = cell("Activity")
        person = cell("Person")
        role = cell("Role")
        notes = cell("Notes")
        rows.append(CanonicalRow(
            sheet=sheet.name, row_number=row_no,
            activity_name="" if activity is None else str(activity)[:_MAX_ROW_TEXT],
            person_ref="" if person is None else str(person)[:_MAX_ROW_TEXT],
            role_code="" if role is None else str(role).strip().upper()[:8],
            notes="" if notes is None else str(notes)[:_MAX_ROW_TEXT],
            raw_cells={c: cell(c) for c in TEMPLATE_COLUMNS}))
    return rows, issues


def validate_rows(rows: list[CanonicalRow],
                  person_lookup=None) -> list[ImportIssue]:
    """Row-level + cross-row validation. Returns issues; callers
    keep rows whose issues are none-or-warning."""
    issues: list[ImportIssue] = []
    seen: set[tuple[str, str, str]] = set()
    a_rows: dict[str, list[CanonicalRow]] = defaultdict(list)

    for r in rows:
        loc = (r.sheet, r.row_number)
        if not r.activity_name.strip():
            issues.append(ImportIssue(
                "IMP-ROW-01", Severity.ERROR,
                "activity name is required", *loc, field="Activity",
                suggestion="enter the RACI activity/deliverable"))
        if not r.person_ref.strip():
            issues.append(ImportIssue(
                "IMP-ROW-02", Severity.ERROR,
                "person reference is required", *loc, field="Person",
                suggestion="enter the responsible person's name"))
        if r.role_code not in ROLE_CODES:
            issues.append(ImportIssue(
                "IMP-ROW-03", Severity.ERROR,
                f"invalid role {r.role_code!r}; expected one of "
                "R/A/C/I", *loc, field="Role",
                suggestion="use R=Responsible, A=Accountable, "
                           "C=Consulted, I=Informed"))
        key = (_norm_key(r.activity_name), _norm_key(r.person_ref),
               r.role_code)
        if key in seen and r.activity_name.strip():
            issues.append(ImportIssue(
                "IMP-ROW-04", Severity.ERROR,
                "duplicate activity/person/role assignment",
                *loc, field=None,
                suggestion="remove the duplicate row"))
        seen.add(key)
        if r.role_code == "A":
            a_rows[_norm_key(r.activity_name)].append(r)

        if person_lookup is not None and r.person_ref.strip():
            matches = person_lookup(r.person_ref)
            if not matches:
                issues.append(ImportIssue(
                    "IMP-REF-01", Severity.WARNING,
                    "person not found in directory — draft match "
                    "required", *loc, field="Person",
                    suggestion="confirm or create the person in M05 "
                               "reconciliation"))
            elif len(matches) > 1:
                issues.append(ImportIssue(
                    "IMP-AMB-01", Severity.WARNING,
                    f"person matches {len(matches)} candidates — "
                    "ambiguous", *loc, field="Person",
                    suggestion="human selection required; never "
                               "auto-accept"))

    for act, a_list in a_rows.items():
        if len(a_list) > 1:
            for r in a_list:
                issues.append(ImportIssue(
                    "IMP-ROW-05", Severity.ERROR,
                    "activity has multiple Accountable (A) rows",
                    sheet=r.sheet, row=r.row_number, field="Role",
                    suggestion="exactly one A per activity"))

    return issues
