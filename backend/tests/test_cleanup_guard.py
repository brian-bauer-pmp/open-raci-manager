"""Negative tests for the disposable-test-database cleanup guard.

No database connection is made — the guard must refuse BEFORE
connecting. Run: python -m pytest tests/test_cleanup_guard.py
"""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from conftest import (  # noqa: E402
    DISPOSABLE_MARKER_ENV, _assert_disposable_owner_db,
)

LOCAL_DEV = ("postgresql+psycopg://raci_owner:pw@localhost:5432/"
             "raci_dev")
REMOTE_PROD = ("postgresql+psycopg://raci_owner:pw@db.example.com:5432/"
               "proddb")
LOCAL_PROD_NAME = ("postgresql+psycopg://raci_owner:pw@localhost:5432/"
                   "proddb")


@pytest.fixture(autouse=True)
def _clean_marker(monkeypatch):
    monkeypatch.delenv(DISPOSABLE_MARKER_ENV, raising=False)


def test_refused_without_marker():
    with pytest.raises(RuntimeError, match=DISPOSABLE_MARKER_ENV):
        _assert_disposable_owner_db(LOCAL_DEV)


def test_refused_remote_host_even_with_marker(monkeypatch):
    monkeypatch.setenv(DISPOSABLE_MARKER_ENV, "1")
    with pytest.raises(RuntimeError, match="not local"):
        _assert_disposable_owner_db(REMOTE_PROD)


def test_refused_non_disposable_name_even_with_marker(monkeypatch):
    monkeypatch.setenv(DISPOSABLE_MARKER_ENV, "1")
    with pytest.raises(RuntimeError, match="disposable"):
        _assert_disposable_owner_db(LOCAL_PROD_NAME)


def test_allowed_local_disposable_with_marker(monkeypatch):
    monkeypatch.setenv(DISPOSABLE_MARKER_ENV, "1")
    _assert_disposable_owner_db(LOCAL_DEV)  # must not raise


def test_marker_must_equal_1(monkeypatch):
    monkeypatch.setenv(DISPOSABLE_MARKER_ENV, "true")
    with pytest.raises(RuntimeError, match=DISPOSABLE_MARKER_ENV):
        _assert_disposable_owner_db(LOCAL_DEV)
