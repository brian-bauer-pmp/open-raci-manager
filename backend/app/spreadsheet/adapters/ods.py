"""ODS reader using ONLY stdlib (zipfile + ElementTree) with
explicit hostile-input guards. This is a bounded M03a parser for
synthetic fixtures — NOT a production ODS implementation.

odfpy remains the CONDITIONAL preferred candidate (B-02/D-18);
this adapter exists so M03a is testable without installing it.
Guards: zip-bomb caps, DOCTYPE/ENTITY rejection (billion-laughs),
macro/script entry rejection, namespace-agnostic table walk.
"""
from __future__ import annotations

import io
import posixpath
import xml.etree.ElementTree as ET
import zipfile

from ..canonical import ParsedSheet
from .base import SpreadsheetFormatError, SpreadsheetReader

_MAX_UNCOMPRESSED = 64 * 1024 * 1024   # 64 MiB total uncompressed
_MAX_ENTRY = 32 * 1024 * 1024          # 32 MiB single entry
_FORBIDDEN_ENTRIES = ("basic/", ".xba", "scripts/", "vnd.sun.star")


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


class OdsReader(SpreadsheetReader):
    extensions = (".ods",)

    def parse(self, data: bytes) -> list[ParsedSheet]:
        try:
            zf = zipfile.ZipFile(io.BytesIO(data))
        except zipfile.BadZipFile:
            raise SpreadsheetFormatError(
                "IMP-FMT-01", "file is not a valid ODS (zip) container")
        with zf:
            infos = zf.infolist()
            total = sum(i.file_size for i in infos)
            if total > _MAX_UNCOMPRESSED or any(
                    i.file_size > _MAX_ENTRY for i in infos):
                raise SpreadsheetFormatError(
                    "IMP-SEC-02", "archive exceeds size limits")
            names = [i.filename.lower() for i in infos]
            if any(any(bad in n for bad in _FORBIDDEN_ENTRIES)
                   for n in names):
                raise SpreadsheetFormatError(
                    "IMP-SEC-01", "script/macro content detected")
            if "content.xml" not in names:
                raise SpreadsheetFormatError(
                    "IMP-FMT-04", "missing content.xml — not a table ODS")
            raw = zf.read("content.xml")

        head = raw[:4096].upper()
        if b"<!DOCTYPE" in head or b"<!ENTITY" in head:
            raise SpreadsheetFormatError(
                "IMP-SEC-03", "DTD/entity declarations are not allowed")
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as exc:
            raise SpreadsheetFormatError(
                "IMP-FMT-05", f"content.xml parse failed: {exc}") from exc

        sheets: list[ParsedSheet] = []
        for table in root.iter():
            if _local(table.tag) != "table":
                continue
            rows: list[list[object]] = []
            for row in table.iter():
                if _local(row.tag) != "table-row":
                    continue
                cells: list[object] = []
                for cell in row:
                    if _local(cell.tag) not in (
                            "table-cell", "covered-table-cell"):
                        continue
                    rep = int(cell.get(
                        "{urn:oasis:names:tc:opendocument:"
                        "xmlns:table:1.0}number-columns-repeated",
                        cell.get("number-columns-repeated", "1")) or 1)
                    text = "".join(
                        t.text or "" for t in cell.iter()
                        if _local(t.tag) == "p")
                    cells.extend([text] * min(rep, 1024))
                rows.append(cells)
            name = table.get(
                "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}name") \
                or f"sheet{len(sheets) + 1}"
            sheets.append(ParsedSheet(name=name, rows=rows))
        if not sheets:
            raise SpreadsheetFormatError(
                "IMP-FMT-06", "no table elements found")
        return sheets
