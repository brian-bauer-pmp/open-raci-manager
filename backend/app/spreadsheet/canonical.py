"""Canonical normalized RACI row model (M03_ARCHITECTURE §2).
One CanonicalRow per spreadsheet data row. Fields align with the
approved M02 model: activity name ↔ raci_rows.name, person_ref ↔
persons.display_name, role_code ∈ {R,A,C,I} ↔ assignment role.
"""
from __future__ import annotations

from dataclasses import dataclass, field

ROLE_CODES = frozenset({"R", "A", "C", "I"})

# Canonical template columns (fixed header contract, REQ-01/05).
TEMPLATE_COLUMNS = ("Activity", "Person", "Role", "Notes")


@dataclass
class CanonicalRow:
    sheet: str
    row_number: int          # 1-based sheet row of the data row
    activity_name: str
    person_ref: str          # raw person reference (name/email)
    role_code: str           # R | A | C | I (validated)
    notes: str = ""
    raw_cells: dict[str, object] = field(default_factory=dict)

    @property
    def source_location(self) -> str:
        return f"{self.sheet}!row {self.row_number}"


@dataclass
class ParsedSheet:
    name: str
    rows: list[list[object]]  # cell values, None for empty
