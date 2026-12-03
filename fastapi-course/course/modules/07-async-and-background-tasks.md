# Module 07 — Async and Background Tasks

## What You Will Learn
- When to use `async def` vs standard `def` routes in FastAPI
- Running concurrent async I/O operations with `asyncio.gather`
- Offloading non-blocking post-response work with `BackgroundTasks`

## Prerequisites
- [Module 06 — Dependency Injection and Architecture](06-dependency-injection-and-architecture.md)

## Concept
### Beat 1 — Understand
- **Use `async def`** when your route `await`s non-blocking I/O (HTTPX calls, async Redis/DB drivers, `asyncio.gather`).
- **Use `def`** for synchronous blocking libraries (like standard synchronous SQLAlchemy/PyMySQL)—FastAPI automatically runs `def` routes in an AnyIO worker threadpool so the event loop is never blocked!
- **Use `BackgroundTasks`** for work the client shouldn't wait for (sending welcome emails, writing audit logs) after returning `201 Created`.

## Minimal Example
```python
from fastapi import BackgroundTasks

def write_audit(code: str) -> None:
    print(f"Audited {code}")

@app.post("/students")
def create_student(background_tasks: BackgroundTasks):
    background_tasks.add_task(write_audit, "STU-1006")
    return {"status": "created"}
```

## Practical Implementation
### Beat 2 — Build
Review [app/services/notification_service.py](../../app/services/notification_service.py) and [app/routers/students.py](../../app/routers/students.py):
- `GET /students/async-summary` uses `async def` + `asyncio.gather` to run two simulated external checks concurrently (~50 ms total instead of ~100 ms).
- `POST /students` schedules `record_student_audit_event` via `BackgroundTasks`.

## Run It
### Beat 3 — Run
```bash
uvicorn app.main:app --reload
```

## Verify It
1. Call `GET /students/async-summary?department=Computer+Science` and inspect the `X-Process-Time-Ms` response header (~50 ms, not 100+ ms).
2. Create a student via `POST /students` (authenticated as `admin@fapi.dev`), then query:
   ```bash
   curl -H "X-API-Key: dev-service-api-key" http://127.0.0.1:8000/health/details
   ```
   Observe your new event inside `recent_audit_events`.

## What to Observe
### Beat 4 — Observe
- `asyncio.gather` executes independent `await` tasks concurrently.
- `POST /students` returns immediately while the background audit event is recorded right after the response.

## Practice Exercise
### Beat 5 — Practice
1. Add a third simulated async check (`check_library_holds`) inside `fetch_external_academic_summary` in [app/services/notification_service.py](../../app/services/notification_service.py) with `await asyncio.sleep(0.05)` and include it in `asyncio.gather(...)`.
2. Call `GET /students/async-summary` and verify `X-Process-Time-Ms` stays around ~50–65 ms rather than 150 ms.

## Done-check
- [ ] Understand when to choose `def` vs `async def`
- [ ] `GET /students/async-summary` runs concurrently
- [ ] `BackgroundTasks` logs audit event visible in `/health/details`
