# Module 08 — Redis and Caching

## What You Will Learn
- Cache-aside pattern (`GET` -> `MISS` -> DB -> `SET` with TTL -> `HIT`)
- Designing deterministic cache keys
- Cache invalidation on writes (`POST`, `PUT`, `PATCH`, `DELETE`)
- Observing cache behavior via `X-Cache` headers

## Prerequisites
- [Module 07 — Async and Background Tasks](07-async-and-background-tasks.md)

## Concept
### Beat 1 — Understand
**The problem:** Repeated `GET /students` requests query the database even when nothing has changed.

**The Redis cache-aside solution:**
```text
Client -> GET /students
            ├── Cache HIT  -> return JSON immediately (X-Cache: HIT)
            └── Cache MISS -> query DB -> store in Redis with TTL -> return JSON (X-Cache: MISS)

Write (POST / PUT / PATCH / DELETE) -> update DB -> delete "students:*" keys (invalidate cache)
```

## Minimal Example
```python
cached = cache_service.get_json(cache_key)
if cached is not None:
    response.headers["X-Cache"] = "HIT"
    return cached

data = fetch_from_db()
cache_service.set_json(cache_key, data, ttl=60)
response.headers["X-Cache"] = "MISS"
return data
```

## Practical Implementation
### Beat 2 — Build
Review [app/services/cache_service.py](../../app/services/cache_service.py) and `list_students` / `get_student` in [app/routers/students.py](../../app/routers/students.py):
- When `REDIS_URL` is configured (e.g. `redis://localhost:6379/0`), `CacheService` uses Redis `GET`, `SETEX`, and `SCAN` + `DELETE`.
- When `REDIS_URL` is empty, `CacheService` uses a thread-safe in-memory TTL fallback so early modules work without Redis running.

## Run It
### Beat 3 — Run
With Redis (via Docker Compose):
```bash
docker compose up -d redis
```
Set `REDIS_URL="redis://localhost:6379/0"` in `.env`, then start the API:
```bash
uvicorn app.main:app --reload
```

## Verify It
```bash
curl -i http://127.0.0.1:8000/students
curl -i http://127.0.0.1:8000/students
```

## What to Observe
### Beat 4 — Observe
- First request returns header `X-Cache: MISS`.
- Second identical request returns `X-Cache: HIT`.
- Creating or updating a student invalidates `"students:*"`, so the next `GET /students` is `X-Cache: MISS` with fresh data.

## Practice Exercise
### Beat 5 — Practice
1. Lower `CACHE_TTL_SECONDS=5` in `.env`, restart Uvicorn, and verify `GET /students` transitions from `HIT` back to `MISS` after 5 seconds.
2. Check `GET /health` and confirm `"cache": "redis"` when connected to Redis.

## Done-check
- [ ] First `GET /students` returns `X-Cache: MISS`
- [ ] Second `GET /students` returns `X-Cache: HIT`
- [ ] `POST`/`PATCH`/`DELETE` invalidates cached entries
- [ ] TTL expiration verified
