# Module 09 — Middleware and CORS

## What You Will Learn
- How HTTP middleware wraps every request/response lifecycle
- Adding request IDs, timing headers (`X-Process-Time-Ms`), and structured logs
- Configuring Cross-Origin Resource Sharing (`CORSMiddleware`) for browser clients

## Prerequisites
- [Module 08 — Redis and Caching](08-redis-and-caching.md)

## Concept
### Beat 1 — Understand
Middleware runs **around** every endpoint:
```text
Browser / Client -> CORSMiddleware -> Request Timing Middleware -> Router Handler -> Response Headers -> Client
```

Without `CORSMiddleware`, a frontend running on `http://localhost:3000` is blocked by the browser's Same-Origin Policy when calling your API on `http://127.0.0.1:8000`.

## Minimal Example
```python
@app.middleware("http")
async def add_process_time(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Process-Time-Ms"] = str(round((time.perf_counter() - start) * 1000, 2))
    return response
```

## Practical Implementation
### Beat 2 — Build
Review [app/middleware.py](../../app/middleware.py):
- `CORSMiddleware` reads `settings.cors_origins_list` and exposes `X-Request-ID`, `X-Process-Time-Ms`, and `X-Cache`.
- `request_lifecycle_middleware` attaches `X-Request-ID`, `X-Process-Time-Ms`, `X-Content-Type-Options: nosniff`, and `X-Frame-Options: DENY`, and logs method, path, status code, and latency.

## Run It
### Beat 3 — Run
```bash
uvicorn app.main:app --reload
```

## Verify It
```bash
curl -i -H "Origin: http://localhost:3000" http://127.0.0.1:8000/students
```
Also test a CORS preflight request:
```bash
curl -i -X OPTIONS http://127.0.0.1:8000/students \
  -H "Origin: http://localhost:3000" \
  -H "Access-Control-Request-Method: POST"
```

## What to Observe
### Beat 4 — Observe
- Every response carries `X-Request-ID`, `X-Process-Time-Ms`, `X-Content-Type-Options`, and `X-Frame-Options`.
- Allowed origins receive `Access-Control-Allow-Origin: http://localhost:3000`; disallowed origins do not.
- Terminal logs show structured timing for each request.

## Practice Exercise
### Beat 5 — Practice
1. Add `http://localhost:5173` (Vite dev server) to `CORS_ORIGINS` in `.env` and restart Uvicorn.
2. Send an `OPTIONS` preflight with `Origin: http://localhost:5173` and verify `Access-Control-Allow-Origin` reflects it.

## Done-check
- [ ] `X-Request-ID` and `X-Process-Time-Ms` appear on responses
- [ ] CORS preflight works for allowed origins
- [ ] Custom origin exercise verified
