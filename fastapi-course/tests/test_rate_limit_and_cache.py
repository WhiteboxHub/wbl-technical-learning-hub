"""Tests for cache-aside HIT/MISS/invalidation and rate limiting (429)."""

from fastapi.testclient import TestClient

from app.config import get_settings


def test_cache_miss_then_hit_and_invalidation(
    client: TestClient,
    seeded_students,
    auth_headers: dict[str, dict[str, str]],
) -> None:
    first = client.get("/students")
    assert first.status_code == 200
    assert first.headers["X-Cache"] == "MISS"

    second = client.get("/students")
    assert second.status_code == 200
    assert second.headers["X-Cache"] == "HIT"

    # Mutating a student invalidates cached list keys
    create_resp = client.post(
        "/students",
        json={
            "student_code": "STU-5001",
            "full_name": "Cache Breaker",
            "email": "cache.breaker@university.edu",
            "age": 20,
            "department": "Physics",
            "gpa": 3.4,
        },
        headers=auth_headers["admin"],
    )
    assert create_resp.status_code == 201

    after_write = client.get("/students")
    assert after_write.status_code == 200
    assert after_write.headers["X-Cache"] == "MISS"
    assert after_write.json()["total"] == 4


def test_rate_limiter_returns_429_when_quota_exceeded(
    client: TestClient,
    seeded_students,
    monkeypatch,
) -> None:
    monkeypatch.setenv("RATE_LIMIT_REQUESTS", "3")
    monkeypatch.setenv("RATE_LIMIT_WINDOW_SECONDS", "60")
    get_settings.cache_clear()

    for _ in range(3):
        ok = client.get("/students")
        assert ok.status_code == 200
        assert ok.headers["X-RateLimit-Limit"] == "3"

    blocked = client.get("/students")
    assert blocked.status_code == 429
    assert "Retry-After" in blocked.headers
