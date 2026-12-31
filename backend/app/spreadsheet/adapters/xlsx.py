"""XLSX reader via openpyxl (MIT). Read-only, data_only=True so
formulas resolve to cached values and are never executed.
Macro-bearing workbooks (.xlsm / vbaProject.bin) are rejected."""
from __future__ import annotations

import io
import zipfile

from openpyxl import load_workbook

from ..canonical import ParsedSheet
from .base import SpreadsheetFormatError, SpreadsheetReader

_MACRO_MARKERS = ("vbaproject.bin",)


class XlsxReader(SpreadsheetReader):
    extensions = (".xlsx", ".xlsm")

    def parse(self, data: bytes) -> list[ParsedSheet]:
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as zf:
                names = {n.lower() for n in zf.namelist()}
                if any(m in n for n in names for m in _MACRO_MARKERS):
                    raise SpreadsheetFormatError(
                        "IMP-SEC-01",
                        "macro-enabled workbook content detected")
        except zipfile.BadZipFile:
            raise SpreadsheetFormatError(
                "IMP-FMT-01", "file is not a valid XLSX (zip) container")
        except SpreadsheetFormatError:
            raise

        try:
            wb = load_workbook(io.BytesIO(data), read_only=True,
                               data_only=True)
        except Exception as exc:  # openpyxl raises varied types
            raise SpreadsheetFormatError(
                "IMP-FMT-02", f"XLSX parse failed: {exc}") from exc

        sheets: list[ParsedSheet] = []
        try:
            for ws in wb.worksheets:
                rows = [list(r) for r in ws.iter_rows(values_only=True)]
                sheets.append(ParsedSheet(name=ws.title, rows=rows))
        finally:
            wb.close()
        if not sheets:
            raise SpreadsheetFormatError(
                "IMP-FMT-03", "workbook contains no sheets")
        return sheets
