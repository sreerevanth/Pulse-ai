import importlib
import os
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

TRUSTED_ORIGIN = "http://localhost:5173"
UNTRUSTED_ORIGIN = "https://evil.example"


@pytest.fixture(scope="module")
def app_module():
    previous_cwd = os.getcwd()
    os.chdir(BACKEND_DIR)
    try:
        module = importlib.import_module("app")
    finally:
        os.chdir(previous_cwd)
    return module


@pytest.fixture()
def client(app_module):
    return TestClient(app_module.app)


def preflight(client, origin, method="POST", request_headers="content-type"):
    headers = {
        "Origin": origin,
        "Access-Control-Request-Method": method,
    }
    if request_headers:
        headers["Access-Control-Request-Headers"] = request_headers
    return client.options("/assess", headers=headers)


def test_trusted_origin_preflight_is_allowed(client):
    response = preflight(client, TRUSTED_ORIGIN)

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == TRUSTED_ORIGIN
    assert response.headers["access-control-allow-credentials"] == "true"
    assert "POST" in response.headers["access-control-allow-methods"]


def test_untrusted_origin_preflight_is_rejected(client):
    response = preflight(client, UNTRUSTED_ORIGIN)

    assert response.status_code == 400
    assert "access-control-allow-origin" not in response.headers


def test_untrusted_origin_gets_no_cors_grant_on_actual_request(client):
    response = client.get("/openapi.json", headers={"Origin": UNTRUSTED_ORIGIN})

    assert response.status_code == 200
    assert "access-control-allow-origin" not in response.headers


def test_trusted_origin_gets_cors_grant_on_actual_request(client):
    response = client.get("/openapi.json", headers={"Origin": TRUSTED_ORIGIN})

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == TRUSTED_ORIGIN
    assert response.headers["access-control-allow-credentials"] == "true"


def test_disallowed_method_is_rejected(client):
    response = preflight(client, TRUSTED_ORIGIN, method="DELETE")

    assert response.status_code == 400
    allowed_methods = response.headers.get("access-control-allow-methods", "")
    assert "DELETE" not in allowed_methods


def test_disallowed_header_is_rejected(client):
    response = preflight(client, TRUSTED_ORIGIN, request_headers="x-custom-header")

    assert response.status_code == 400
    allowed_headers = response.headers.get("access-control-allow-headers", "").lower()
    assert "x-custom-header" not in allowed_headers


def test_dev_and_prod_origin_lists_are_separate(app_module, monkeypatch):
    monkeypatch.delenv("CORS_ALLOWED_ORIGINS", raising=False)

    monkeypatch.setenv("APP_ENV", "development")
    dev_origins = app_module.get_allowed_origins()

    monkeypatch.setenv("APP_ENV", "production")
    prod_origins = app_module.get_allowed_origins()

    assert dev_origins == app_module.DEV_ALLOWED_ORIGINS
    assert prod_origins == app_module.PROD_ALLOWED_ORIGINS
    assert set(dev_origins).isdisjoint(prod_origins)
    assert "*" not in dev_origins + prod_origins


def test_explicit_origins_env_override(app_module, monkeypatch):
    monkeypatch.setenv(
        "CORS_ALLOWED_ORIGINS",
        "https://app.example.com/, https://admin.example.com",
    )

    assert app_module.get_allowed_origins() == [
        "https://app.example.com",
        "https://admin.example.com",
    ]


def test_wildcard_entries_are_ignored(app_module, monkeypatch):
    monkeypatch.setenv("CORS_ALLOWED_ORIGINS", "*, https://app.example.com")

    assert app_module.get_allowed_origins() == ["https://app.example.com"]


def test_wildcard_only_config_results_in_empty_allowlist(app_module, monkeypatch):
    monkeypatch.setenv("CORS_ALLOWED_ORIGINS", "*")

    assert app_module.get_allowed_origins() == []
