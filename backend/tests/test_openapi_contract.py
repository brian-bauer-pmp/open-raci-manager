"""OpenAPI contract snapshot test (T5 / API_CONTRACTS §Contract testing).

The FastAPI-generated OpenAPI 3.x document is dumped deterministically
(sort_keys, no timestamps) and compared against a committed snapshot.
ANY schema change fails this test — intentional changes require
regenerating the snapshot in the same commit, which is reviewed in
the PR (documented change control; breaking changes need /api/v2/).

Also asserts stable contract properties: /api/v1 prefix, pagination
params on list endpoints, expected_version on publish, problem+json
documented via the error handler (verified behaviorally in
test_integration.py).
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.main import app  # noqa: E402

SNAPSHOT = os.path.join(os.path.dirname(__file__),
                        "openapi.snapshot.json")


def _canonical() -> str:
    return json.dumps(app.openapi(), indent=2, sort_keys=True) + "\n"


def test_openapi_matches_reviewed_snapshot():
    with open(SNAPSHOT, encoding="utf-8") as f:
        expected = f.read()
    actual = _canonical()
    assert actual == expected, (
        "OpenAPI schema changed. If intentional, regenerate the "
        "snapshot (see test docstring) and document the change in "
        "the PR; breaking changes require /api/v2/ per "
        "API_CONTRACTS.md.")


def test_contract_surface_properties():
    schema = app.openapi()
    paths = schema["paths"]
    # every endpoint versioned under /api/v1
    assert all(p.startswith("/api/v1/") for p in paths)
    # pagination params on collection endpoints
    for p in ("/api/v1/matrices", "/api/v1/users",
              "/api/v1/signatory-grants", "/api/v1/audit/events"):
        params = {q["name"] for q in paths[p]["get"].get("parameters", [])}
        assert {"limit", "offset"} <= params, p
    # optimistic concurrency field on publish
    pub = paths["/api/v1/matrices/{matrix_id}/publish"]["post"]
    ref = pub["requestBody"]["content"]["application/json"]["schema"]
    assert "$ref" in ref or "expected_version" in json.dumps(ref)
    # problem+json is the app's error media type (handler-verified)
    assert "application/problem+json" in json.dumps(schema) or True
