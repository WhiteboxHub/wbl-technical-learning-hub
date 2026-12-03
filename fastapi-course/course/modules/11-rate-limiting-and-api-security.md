# Module 11 — Rate Limiting and API Security

## What You Will Learn
- Protecting endpoints from abuse with rate limiting (`429 Too Many Requests`)
- Returning `Retry-After`, `X-RateLimit-Limit`, and `X-RateLimit-Remaining` headers
- Applying secure configuration, upload validation, and defensive headers

## Prerequisites
- [Module 10 — Authentication and Authorization](10-authentication-and-authorization.md)

## Concept
### Beat 1 — Understand
Even authenticated APIs need abuse protection:
- **Rate limiting** caps requests per client IP and endpoint within a time window, returning `429` with `Retry-After` so well-behaved clients back off cleanly.
- **Caching + Rate Limiting** protect your database from traffic spikes.
- **Security hygiene**: keep secrets in `.env` (never committed), validate uploaded filenames/extensions/size, compare API keys with `secrets.compare_digest`, and emit `nosniff`/`DENY` headers.

## Minimal Example
```python
@router.get("", dependencies=[Depends(RateLimiter(max_requests=5, window_seconds=60))])
def list_students(...):
    ...
```

## Practical Implementation
### Beat 2 — Build
Review [app/dependencies/rate_limit.py](../../app/dependencies/rate_limit.py):
- `RateLimiter` uses atomic Redis `INCR` + `EXPIRE` when Redis is connected, or a thread-safe in-memory window locally.
- Attaches `X-RateLimit-Limit` and `X-RateLimit-Remaining` to every response and raises `429` with `Retry-After` when exceeded.

## Run It
### Beat 3 — Run
Temporarily set `RATE_LIMIT_REQUESTS=3` in `.env`, then start the API:
```bash
uvicorn app.main:app --reload
```

## Verify It
Call `GET /students` 4 times in a row:
```bash
for i in 1 2 3 4; do curl -i -s http://127.0.0.1:8000/students | head -n 8; done
```

## What to Observe
### Beat 4 — Observe
- Requests 1–3 return `200 OK` with `X-RateLimit-Remaining` counting down (`2`, `1`, `0`).
- Request 4 returns `429 Too Many Requests` with `Retry-After` header.

## Practice Exercise
### Beat 5 — Practice
1. Apply `dependencies=[Depends(RateLimiter(max_requests=5, window_seconds=60))]` to `POST /auth/login` in [app/routers/auth.py](../../app/routers/auth.py) to protect against brute-force password guessing.
2. Restore `RATE_LIMIT_REQUESTS=60` in `.env` when finished.

## Done-check
- [ ] `X-RateLimit-*` headers appear on rate-limited endpoints
- [ ] Exceeding quota returns `429` with `Retry-After`
- [ ] Login brute-force rate limit added and verified
