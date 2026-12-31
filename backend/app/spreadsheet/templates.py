"""Standardized template generation (REQ-01/02 partial, M03a).

XLSX via openpyxl. ODS via a minimal stdlib writer producing a
valid flat table (mimetype + content.xml + manifest) — sufficient
for the canonical 4-column template and round-trip through our
own OdsReader. NOT a general ODS writer; production export is
M03b scope.
"""
from __future__ import annotations

import io
import zipfile
from xml.sax.saxutils import escape

from .canonical import TEMPLATE_COLUMNS

EXAMPLE_ROWS = [
    ["Define rollout plan", "Ada Lovelace", "A", "Sponsor sign-off"],
    ["Define rollout plan", "Grace Hopper", "R", ""],
    ["Define rollout plan", "Alan Turing", "C", "Review weekly"],
    ["Define rollout plan", "Katherine Johnson", "I", "Status updates"],
]


def xlsx_template_bytes(*, with_example: bool = False) -> bytes:
    from openpyxl import Workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "RACI"
    ws.append(list(TEMPLATE_COLUMNS))
    if with_example:
        for row in EXAMPLE_ROWS:
            ws.append(row)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


_ODS_NS = (
    'xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
    'xmlns:table="urn:oasis:names:tc:opendocument:xmlns:table:1.0" '
    'xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0"')


def _ods_cell(value: object) -> str:
    text = escape("" if value is None else str(value))
    return (f'<table:table-cell office:value-type="string">'
            f"<text:p>{text}</text:p></table:table-cell>")


def ods_template_bytes(*, with_example: bool = False) -> bytes:
    rows = [list(TEMPLATE_COLUMNS)]
    if with_example:
        rows.extend(EXAMPLE_ROWS)
    row_xml = "".join(
        "<table:table-row>" + "".join(_ods_cell(c) for c in r)
        + "</table:table-row>" for r in rows)
    content = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        f'<office:document {_ODS_NS} office:version="1.2">'
        "<office:body><office:spreadsheet>"
        '<table:table table:name="RACI">'
        f"{row_xml}</table:table>"
        "</office:spreadsheet></office:body></office:document>")
    manifest = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<manifest:manifest '
        'xmlns:manifest="urn:oasis:names:tc:opendocument:'
        'xmlns:manifest:1.0" manifest:version="1.2">'
        '<manifest:file-entry manifest:full-path="/" '
        'manifest:media-type="application/vnd.oasis.opendocument'
        '.spreadsheet"/>'
        '<manifest:file-entry manifest:full-path="content.xml" '
        'manifest:media-type="text/xml"/>'
        "</manifest:manifest>")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr(zipfile.ZipInfo("mimetype"),
                    "application/vnd.oasis.opendocument.spreadsheet",
                    compress_type=zipfile.ZIP_STORED)
        zf.writestr("META-INF/manifest.xml", manifest)
        zf.writestr("content.xml", content)
    return buf.getvalue()


def template_bytes(fmt: str, *, with_example: bool = False) -> bytes:
    if fmt == "xlsx":
        return xlsx_template_bytes(with_example=with_example)
    if fmt == "ods":
        return ods_template_bytes(with_example=with_example)
    raise ValueError(f"unsupported template format {fmt!r}")
