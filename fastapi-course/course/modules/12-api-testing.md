# Module 12 — API Testing

## What You Will Learn
- Testing FastAPI endpoints with `pytest` and `TestClient` (backed by HTTPX)
- Isolating tests with `app.dependency_overrides[get_db]` and an in-memory SQLite database
- Testing validation, CRUD, filtering/pagination, JWT auth (`401`/`403`), caching, and rate limits

## Prerequisites
- [Module 11 — Rate Limiting and API Security](11-rate-limiting-and-api-security.md)

## Concept
### Beat 1 — Understand
Automated tests should never touch your production or development database. FastAPI's `dependency_overrides` lets tests swap `get_db` for a fresh isolated database per test function:
```text
TestClient -> FastAPI Router -> Depends(get_db) [overridden in conftest.py] -> Isolated In-Memory DB
```

## Minimal Example
```python
def test_health_endpoint(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
```

## Practical Implementation
### Beat 2 — Build
Review the test suite in [tests/](../../tests/):
- [tests/conftest.py](../../tests/conftest.py): isolated SQLite DB, `client`, `seeded_users`, `auth_headers`, `seeded_students`
- [tests/test_health.py](../../tests/test_health.py): health, OpenAPI, middleware headers, API key
- [tests/test_validation.py](../../tests/test_validation.py): parameterized `422` validation tests
- [tests/test_students_crud.py](../../tests/test_students_crud.py): CRUD, `409`, `404`, uploads, async summary, background audit
- [tests/test_filtering_pagination.py](../../tests/test_filtering_pagination.py): query filtering, search, sorting, pagination
- [tests/test_auth.py](../../tests/test_auth.py): registration, login, expired JWT (`401`), RBAC (`403`)
- [tests/test_rate_limit_and_cache.py](../../tests/test_rate_limit_and_cache.py): cache `HIT`/`MISS`/invalidation and `429`

## Run It
### Beat 3 — Run
```bash
pytest -v
```

## Verify It
Confirm all test modules execute and pass without creating leftover files or mutating `students.db`.

## What to Observe
### Beat 4 — Observe
- Each test receives a clean database, clean cache, and reset rate-limit counters.
- `monkeypatch` isolates environment variables and upload paths (`tmp_path`).

## Practice Exercise
### Beat 5 — Practice
1. Add a new test in [tests/test_students_crud.py](../../tests/test_students_crud.py) verifying that `PATCH /students/99999` returns `404 Not Found`.
2. Run `pytest -v` and confirm your new test passes.

## Done-check
- [ ] Understand `dependency_overrides` test isolation
- [ ] Full `pytest -v` suite passes
- [ ] New `404` PATCH test added and passing
