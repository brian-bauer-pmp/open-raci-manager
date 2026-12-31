"""Import pipeline: bytes -> adapter -> canonical rows ->
validation -> ephemeral staging. No persistence, no entrypoint.

Security guards enforced BEFORE parsing (pipeline-level):
size cap, extension allowlist, macro/zip checks inside adapters.
All limits below are PROVISIONAL TEST GUARDS — B-06/D-21 values
(10MB/50k rows) are PROPOSED ONLY, not approved product limits.
"""
from __future__ import annotations

from .adapters.base import SpreadsheetFormatError, SpreadsheetReader
from .adapters.ods import OdsReader
from .adapters.xlsx import XlsxReader
from .canonical import CanonicalRow, ParsedSheet
from .errors import ImportIssue, ImportResult, Severity
from .staging import ImportSession
from . import validation

# PROVISIONAL — pending B-06/D-21 Brian ratification. Conservative
# test guards only; NOT product enforcement limits.
MAX_FILE_BYTES = 10 * 1024 * 1024      # PROPOSED 10 MB
MAX_ROWS_PER_SHEET = 50_000            # PROPOSED 50k
MAX_COLS_PER_ROW = 128
MAX_SHEETS = 16

_READERS: dict[str, SpreadsheetReader] = {
    ".xlsx": XlsxReader(), ".xlsm": XlsxReader(), ".ods": OdsReader(),
}


def _ext(filename: str) -> str:
    return "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""


def _preflight(data: bytes, filename: str) -> list[ImportIssue]:
    issues: list[ImportIssue] = []
    if len(data) > MAX_FILE_BYTES:
        issues.append(ImportIssue(
            "IMP-SEC-04", Severity.FATAL,
            f"file exceeds provisional size limit "
            f"({len(data)} > {MAX_FILE_BYTES} bytes)",
            field="file", suggestion="split the workbook"))
    ext = _ext(filename)
    if ext not in _READERS:
        issues.append(ImportIssue(
            "IMP-FMT-07", Severity.FATAL,
            f"unsupported extension {ext or '(none)'}; "
            "supported: .xlsx, .ods", field="file"))
    return issues


def _sheet_guards(sheets: list[ParsedSheet]) -> list[ImportIssue]:
    issues: list[ImportIssue] = []
    if len(sheets) > MAX_SHEETS:
        issues.append(ImportIssue(
            "IMP-SEC-05", Severity.FATAL,
            f"workbook has {len(sheets)} sheets > {MAX_SHEETS}",
            suggestion="reduce sheet count"))
    for sh in sheets:
        if len(sh.rows) > MAX_ROWS_PER_SHEET:
            issues.append(ImportIssue(
                "IMP-SEC-06", Severity.FATAL,
                f"sheet {sh.name!r} exceeds row limit",
                sheet=sh.name, suggestion="split the data"))
        for i, row in enumerate(sh.rows, start=1):
            if len(row) > MAX_COLS_PER_ROW:
                issues.append(ImportIssue(
                    "IMP-SEC-07", Severity.ERROR,
                    f"row {i} exceeds column limit",
                    sheet=sh.name, row=i,
                    suggestion="remove excess columns"))
                break
    return issues


def import_bytes(data: bytes, filename: str, *,
                 person_lookup=None) -> tuple[ImportResult, ImportSession]:
    """Full M03a pass. Returns (result, session); caller MUST call
    session.cleanup() (or use `with`) — session holds staged rows
    in memory only."""
    session = ImportSession()
    issues: list[ImportIssue] = []
    staged: list[CanonicalRow] = []
    sheets_seen: list[str] = []

    try:
        session.transition("VALIDATING")
        issues.extend(_preflight(data, filename))
        if any(i.severity is Severity.FATAL for i in issues):
            session.transition("FAILED")
            return ImportResult("failed", issues), session

        reader = _READERS[_ext(filename)]
        try:
            sheets = reader.parse(data)
        except SpreadsheetFormatError as exc:
            issues.append(ImportIssue(exc.code, Severity.FATAL, exc.message))
            session.transition("FAILED")
            return ImportResult("failed", issues), session

        sheets_seen = [s.name for s in sheets]
        issues.extend(_sheet_guards(sheets))

        for sheet in sheets:
            header_idx, mapping, hdr_issues = validation.find_header_row(sheet)
            issues.extend(hdr_issues)
            if header_idx < 0:
                continue  # fatal for this sheet; others may still parse
            canon, _ = validation.to_canonical(sheet, header_idx, mapping)
            row_issues = validation.validate_rows(canon, person_lookup)
            issues.extend(row_issues)
            bad_rows = {i.row for i in row_issues
                        if i.severity is Severity.ERROR
                        and i.sheet == sheet.name}
            staged.extend(r for r in canon
                          if r.row_number not in bad_rows)

        fatal = any(i.severity is Severity.FATAL for i in issues)
        if fatal:
            session.transition("FAILED")
            result = ImportResult("failed", issues, sheets_seen=sheets_seen)
        else:
            session.transition("REVIEW")
            session.staged_rows = list(staged)
            session.issues = list(issues)
            status = ("ok" if not issues
                      else "completed_with_issues")
            result = ImportResult(status, issues, list(staged),
                                  sheets_seen)
        return result, session
    finally:
        pass  # session cleanup is caller's responsibility
