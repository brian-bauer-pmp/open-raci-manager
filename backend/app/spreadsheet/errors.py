"""M03 error taxonomy (IMP-* codes per M03_ARCHITECTURE §4).
Machine-readable issues; every error carries code, severity,
location and an actionable suggestion."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Severity(str, Enum):
    FATAL = "fatal"      # job-level failure; nothing staged
    ERROR = "error"      # row rejected; file may continue
    WARNING = "warning"  # staged but flagged for human review


# Code families: IMP-FMT (format/parse), IMP-COL (mapping),
# IMP-ROW (row validation), IMP-REF (referential),
# IMP-AMB (ambiguity), IMP-SEC (security), IMP-IO (storage/limits)
@dataclass(frozen=True)
class ImportIssue:
    code: str
    severity: Severity
    message: str
    sheet: str | None = None
    row: int | None = None
    field: str | None = None
    suggestion: str | None = None

    def to_dict(self) -> dict:
        return {
            "code": self.code, "severity": self.severity.value,
            "sheet": self.sheet, "row": self.row,
            "field": self.field, "message": self.message,
            "suggestion": self.suggestion,
        }


@dataclass
class ImportResult:
    """Outcome of one parse+validate pass. `staged_rows` contains
    only rows that passed validation; `issues` lists everything."""
    status: str  # "ok" | "completed_with_issues" | "failed"
    issues: list[ImportIssue] = field(default_factory=list)
    staged_rows: list["CanonicalRow"] = field(default_factory=list)  # noqa: F821
    sheets_seen: list[str] = field(default_factory=list)

    @property
    def fatal(self) -> bool:
        return any(i.severity is Severity.FATAL for i in self.issues)

    def to_dict(self) -> dict:
        return {
            "status": self.status,
            "issues": [i.to_dict() for i in self.issues],
            "staged_row_count": len(self.staged_rows),
            "sheets": self.sheets_seen,
        }
