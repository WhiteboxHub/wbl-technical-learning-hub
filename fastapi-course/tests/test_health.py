"""Tests for root, health checks, OpenAPI docs, API key auth, and middleware headers."""

from fastapi.testclient import TestClient

from app.config import get_settings


def test_root_endpoint(client: TestClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["docs"] == "/docs"
    assert data["redoc"] == "/redoc"
    assert "X-Request-ID" in response.headers
    assert "X-Process-Time-Ms" in response.headers
    assert response.headers["X-Content-Type-Options"] == "nosniff"


def test_health_endpoint(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["database"] == "ok"


def test_docs_and_openapi_available(client: TestClient) -> None:
    assert client.get("/docs").status_code == 200
    assert client.get("/redoc").status_code == 200
    schema = client.get("/openapi.json")
    assert schema.status_code == 200
    assert "/students" in schema.json()["paths"]


def test_health_details_requires_valid_api_key(client: TestClient) -> None:
    assert client.get("/health/details").status_code == 401
    assert client.get("/health/details", headers={"X-API-Key": "wrong"}).status_code == 401

    valid_key = get_settings().api_key
    ok_resp = client.get("/health/details", headers={"X-API-Key": valid_key})
    assert ok_resp.status_code == 200
    assert ok_resp.json()["database_dialect"] == "sqlite"
