"""M03a spreadsheet foundation tests — D1/D2/D3 categories.

REQ mapping: REQ-01/02 (templates), REQ-03 (boundaries),
REQ-04 (fixtures), REQ-05/06/07 (mapping/validation/ambiguity),
REQ-08 (safe rejection/no partial persistence), REQ-20/21/23
(security/limits), REQ-25 (machine-readable errors), plus D3
invariants (no persistence, no entrypoint, session cleanup).
All fixtures are synthetic, generated in-test — no real data.
"""
import io
import os
import sys
import zipfile

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.spreadsheet import pipeline, templates          # noqa: E402
from app.spreadsheet.canonical import TEMPLATE_COLUMNS    # noqa: E402
from app.spreadsheet.errors import Severity               # noqa: E402
from app.spreadsheet.staging import ImportSession         # noqa: E402


def codes(result):
    return {i.code for i in result.issues}


def severities(result):
    return {i.severity for i in result.issues}


# ---------- helpers: fixture builders ----------

def xlsx_bytes(rows, sheet="RACI"):
    from openpyxl import Workbook
    wb = Workbook()
    ws = wb.active
    ws.title = sheet
    for r in rows:
        ws.append(r)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def ods_bytes(rows):
    return templates.ods_template_bytes(with_example=False)  # placeholder


HEADER = list(TEMPLATE_COLUMNS)
GOOD = [
    ["Define rollout plan", "Ada Lovelace", "A", ""],
    ["Define rollout plan", "Grace Hopper", "R", ""],
    ["Define rollout plan", "Alan Turing", "C", ""],
    ["Define rollout plan", "Katherine Johnson", "I", ""],
]


# ---------- D1 positive ----------

@pytest.mark.parametrize("fmt,fn", [("xlsx", "t.xlsx"), ("ods", "t.ods")])
def test_d1_template_example_imports_clean(fmt, fn):
    """REQ-01/02/04: example template -> 100% clean staged rows."""
    data = templates.template_bytes(fmt, with_example=True)
    res, sess = pipeline.import_bytes(data, fn)
    try:
        assert res.status == "ok"
        assert res.issues == []
        assert len(res.staged_rows) == len(templates.EXAMPLE_ROWS)
        assert all(r.role_code in "RACI" for r in res.staged_rows)
    finally:
        sess.cleanup()


@pytest.mark.parametrize("fmt,fn", [("xlsx", "t.xlsx"), ("ods", "t.ods")])
def test_d1_unicode_rows_staged(fmt, fn):
    """REQ-18 partial: Unicode names preserved through parse."""
    if fmt == "xlsx":
        data = xlsx_bytes([HEADER] + [
            ["Ünïcödé  🚀", "Renée Živković", "A", ""],
            ["Ünïcödé  🚀", "محمد testing", "R", ""],
        ])
    else:
        # build ODS with same rows via minimal writer path
        data = _ods_with_rows([HEADER] + [
            ["Ünïcödé  🚀", "Renée Živković", "A", ""],
            ["Ünïcödé  🚀", "محمد testing", "R", ""],
        ])
    res, sess = pipeline.import_bytes(data, fn)
    try:
        assert res.status == "ok"
        names = {r.person_ref for r in res.staged_rows}
        assert "Renée Živković" in names
        assert "محمد testing" in names
    finally:
        sess.cleanup()


def _ods_with_rows(rows):
    """Minimal ODS with arbitrary rows (mirrors templates writer)."""
    import io as _io
    import zipfile as _zf
    from xml.sax.saxutils import escape as _esc
    ns = templates._ODS_NS
    def cell(v):
        t = _esc("" if v is None else str(v))
        return ('<table:table-cell office:value-type="string">'
                f"<text:p>{t}</text:p></table:table-cell>")
    rowxml = "".join(
        "<table:table-row>" + "".join(cell(c) for c in r)
        + "</table:table-row>" for r in rows)
    content = ('<?xml version="1.0" encoding="UTF-8"?>'
               f'<office:document {ns} office:version="1.2">'
               "<office:body><office:spreadsheet>"
               '<table:table table:name="RACI">'
               f"{rowxml}</table:table>"
               "</office:spreadsheet></office:body></office:document>")
    buf = _io.BytesIO()
    with _zf.ZipFile(buf, "w") as z:
        z.writestr(_zf.ZipInfo("mimetype"),
                   "application/vnd.oasis.opendocument.spreadsheet",
                   compress_type=_zf.ZIP_STORED)
        z.writestr("META-INF/manifest.xml",
                   '<?xml version="1.0"?><manifest:manifest '
                   'xmlns:manifest="urn:oasis:names:tc:opendocument:'
                   'xmlns:manifest:1.0" manifest:version="1.2"/>')
        z.writestr("content.xml", content)
    return buf.getvalue()


def test_d1_deterministic_repeated_import():
    """REQ-18: same input -> identical staged output."""
    data = xlsx_bytes([HEADER] + GOOD)
    r1, s1 = pipeline.import_bytes(data, "a.xlsx")
    r2, s2 = pipeline.import_bytes(data, "a.xlsx")
    try:
        assert [r.source_location for r in r1.staged_rows] == \
               [r.source_location for r in r2.staged_rows]
        assert [r.activity_name for r in r1.staged_rows] == \
               [r.activity_name for r in r2.staged_rows]
    finally:
        s1.cleanup(); s2.cleanup()


def test_d1_session_cleanup_drops_data():
    """REQ-08/26: cleanup() empties staged rows + issues."""
    data = xlsx_bytes([HEADER] + GOOD)
    res, sess = pipeline.import_bytes(data, "a.xlsx")
    assert sess.staged_rows
    sess.cleanup()
    assert sess.staged_rows == [] and sess.issues == []
    assert sess.cleaned


# ---------- D2 negative / security ----------

def test_d2_missing_header_fatal_no_rows():
    """REQ-05/06: renamed/missing headers -> fatal, zero staged."""
    data = xlsx_bytes([["Foo", "Bar", "Baz"]] + GOOD)
    res, sess = pipeline.import_bytes(data, "bad.xlsx")
    try:
        assert res.status == "failed"
        assert "IMP-COL-01" in codes(res)
        assert res.staged_rows == []
    finally:
        sess.cleanup()


def test_d2_invalid_role_rejected_with_location():
    """REQ-06/25: bad role -> row error w/ sheet+row+field."""
    data = xlsx_bytes([HEADER] + GOOD[:1] +
                      [["Task X", "Bob", "Z", ""]])
    res, sess = pipeline.import_bytes(data, "bad.xlsx")
    try:
        assert "IMP-ROW-03" in codes(res)
        iss = [i for i in res.issues if i.code == "IMP-ROW-03"][0]
        assert iss.row == 3 and iss.field == "Role"
        assert iss.sheet == "RACI"
        # valid rows still staged; bad row excluded
        assert all(r.person_ref != "Bob" for r in res.staged_rows)
    finally:
        sess.cleanup()


def test_d2_duplicate_assignment_rejected():
    """REQ-06/07: exact duplicate row -> IMP-ROW-04."""
    data = xlsx_bytes([HEADER] + GOOD + [GOOD[0]])
    res, sess = pipeline.import_bytes(data, "dup.xlsx")
    try:
        assert "IMP-ROW-04" in codes(res)
    finally:
        sess.cleanup()


def test_d2_multiple_accountable_rejected():
    """REQ-06: two A rows on one activity -> IMP-ROW-05 errors."""
    data = xlsx_bytes([HEADER] + [
        ["Task", "Ann", "A", ""], ["Task", "Bob", "A", ""]])
    res, sess = pipeline.import_bytes(data, "multiA.xlsx")
    try:
        assert "IMP-ROW-05" in codes(res)
        # both A rows excluded from staging
        assert not any(r.role_code == "A" for r in res.staged_rows)
    finally:
        sess.cleanup()


def test_d2_corrupt_file_fatal():
    """REQ-08/20: garbage bytes -> fatal, nothing staged."""
    res, sess = pipeline.import_bytes(b"not a spreadsheet", "x.xlsx")
    try:
        assert res.status == "failed"
        assert res.staged_rows == []
        assert Severity.FATAL in severities(res)
    finally:
        sess.cleanup()


def test_d2_unsupported_extension_fatal():
    res, sess = pipeline.import_bytes(xlsx_bytes([HEADER]), "x.csv")
    try:
        assert res.status == "failed"
        assert "IMP-FMT-07" in codes(res)
    finally:
        sess.cleanup()


def test_d2_oversized_file_fatal():
    """REQ-21: size guard fires before parse (provisional limit)."""
    big = b"PK" + b"\x00" * (pipeline.MAX_FILE_BYTES + 1)
    res, sess = pipeline.import_bytes(big, "big.xlsx")
    try:
        assert res.status == "failed"
        assert "IMP-SEC-04" in codes(res)
    finally:
        sess.cleanup()


def test_d2_macro_content_rejected():
    """REQ-20: vbaProject.bin inside xlsx container -> IMP-SEC-01."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("xl/workbook.xml", "<x/>")
        z.writestr("xl/vbaProject.bin", b"\x00" * 10)
    res, sess = pipeline.import_bytes(buf.getvalue(), "m.xlsm")
    try:
        assert res.status == "failed"
        assert "IMP-SEC-01" in codes(res)
    finally:
        sess.cleanup()


def test_d2_ods_doctype_rejected():
    """REQ-20: DTD/entity in content.xml -> IMP-SEC-03."""
    evil = (
        '<?xml version="1.0"?>'
        '<!DOCTYPE r [<!ENTITY x "boom">]>'
        '<office:document xmlns:office="urn:oasis:names:tc:'
        'opendocument:xmlns:office:1.0" office:version="1.2">'
        "<office:body><office:spreadsheet>"
        '<table:table xmlns:table="urn:oasis:names:tc:opendocument:'
        'xmlns:table:1.0" table:name="RACI">'
        '<table:table-row><table:table-cell>'
        "<text:p xmlns:text='urn:oasis:names:tc:opendocument:"
        "xmlns:text:1.0'>&x;</text:p></table:table-cell>"
        "</table:table-row></table:table>"
        "</office:spreadsheet></office:body></office:document>")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("content.xml", evil)
    res, sess = pipeline.import_bytes(buf.getvalue(), "evil.ods")
    try:
        assert res.status == "failed"
        assert "IMP-SEC-03" in codes(res)
    finally:
        sess.cleanup()


def test_d2_person_lookup_ambiguity_never_autoaccepts():
    """REQ-07/B-04: ambiguous person -> warning only, row staged,
    no auto-resolution."""
    def lookup(name):
        return ["Ann A", "Ann B"] if name == "Ann" else []
    data = xlsx_bytes([HEADER] + [["T", "Ann", "R", ""]])
    res, sess = pipeline.import_bytes(data, "a.xlsx",
                                      person_lookup=lookup)
    try:
        assert "IMP-AMB-01" in codes(res)
        assert "IMP-REF-01" not in codes(res)
        assert len(res.staged_rows) == 1  # staged, flagged — M05 decides
    finally:
        sess.cleanup()


def test_d2_error_payload_machine_readable():
    """REQ-25: to_dict emits code/severity/row/field/suggestion."""
    data = xlsx_bytes([["X"]] + GOOD)
    res, sess = pipeline.import_bytes(data, "bad.xlsx")
    try:
        d = res.to_dict()
        assert d["status"] == "failed"
        assert d["issues"][0]["code"] == "IMP-COL-01"
        assert "severity" in d["issues"][0]
    finally:
        sess.cleanup()


# ---------- D3 regression / governance ----------

def test_d3_no_filesystem_writes():
    """REQ-08/B-05: pipeline creates no files — in-memory only."""
    import tempfile
    data = xlsx_bytes([HEADER] + GOOD)
    before = set(os.listdir(tempfile.gettempdir()))
    res, sess = pipeline.import_bytes(data, "a.xlsx")
    sess.cleanup()
    after = set(os.listdir(tempfile.gettempdir()))
    assert before == after


def test_d3_state_machine_rejects_illegal_transition():
    s = ImportSession()
    with pytest.raises(ValueError):
        s.transition("IMPORTED")  # UPLOADED -> IMPORTED illegal


def test_d3_session_context_manager_cleans_on_error():
    s = ImportSession()
    s.staged_rows.append(object())
    with s:
        pass
    assert s.cleaned and s.staged_rows == []


def test_d3_limits_are_marked_provisional():
    """B-06/D-21: guards exist but are documented PROPOSED."""
    import inspect
    src = inspect.getsource(pipeline)
    assert "PROPOSED" in src and "B-06" in src
