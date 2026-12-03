# Module 06 — Dependency Injection and Architecture

## What You Will Learn
- Eliminating repeated setup code with FastAPI `Depends()`
- Grouping query parameters into a reusable class dependency
- Separating HTTP routing from business logic with a Service Layer
- Managing typed configuration via `pydantic-settings`

## Prerequisites
- [Module 05 — Database and SQLAlchemy](05-database-and-sqlalchemy.md)

## Concept
### Beat 1 — Understand
**The problem:** Repeating `skip`, `limit`, `department`, `min_gpa`, `sort_by` across routes—and putting raw SQLAlchemy queries inside route handlers—creates duplicated code that is hard to test.

**The FastAPI solution (`Depends()` + Service Layer):**
```text
Repeated query params & DB logic -> Problem -> Depends(StudentQueryParams) + Depends(get_student_service) -> Clean, testable routes
```

- **Router** (`app/routers/students.py`): HTTP status codes, headers, response models
- **Dependency** (`app/dependencies/common.py`): request extraction and object wiring
- **Service** (`app/services/student_service.py`): database queries and business rules
- **Config** (`app/config.py`): centralized `BaseSettings` with `@lru_cache`

## Minimal Example
```python
class StudentQueryParams:
    def __init__(self, skip: int = 0, limit: int = 10, department: str | None = None):
        self.skip = skip
        self.limit = limit
        self.department = department

def get_student_service(db: Session = Depends(get_db)) -> StudentService:
    return StudentService(db)

@router.get("")
def list_students(
    params: StudentQueryParams = Depends(),
    service: StudentService = Depends(get_student_service),
):
    return service.list_students(skip=params.skip, limit=params.limit, department=params.department)
```

## Practical Implementation
### Beat 2 — Build
Inspect:
- [app/config.py](../../app/config.py): `Settings` and `get_settings()`
- [app/dependencies/common.py](../../app/dependencies/common.py): `StudentQueryParams` and `get_student_service`
- [app/services/student_service.py](../../app/services/student_service.py): `StudentService`

## Run It
### Beat 3 — Run
```bash
uvicorn app.main:app --reload
```

## Verify It
Open `/docs` and inspect `GET /students`: all query parameters from `StudentQueryParams` appear cleanly in OpenAPI without cluttering the route signature. Run `pytest tests/test_filtering_pagination.py -v`.

## What to Observe
### Beat 4 — Observe
- `app/routers/students.py` contains zero raw SQLAlchemy `select(...)` statements.
- Swapping `get_db` in `tests/conftest.py` automatically redirects `StudentService` to an isolated test database!

## Practice Exercise
### Beat 5 — Practice
1. Add a `GET /students/stats` route (remember: declare it *before* `/{student_id}`!) that calls a new `service.get_department_stats()` method returning student counts and average GPA per department.
2. Verify `GET /students/stats` in Swagger UI.

## Done-check
- [ ] Routers delegate DB logic to `StudentService`
- [ ] `Depends()` injects both query params and services
- [ ] `GET /students/stats` implemented via `StudentService` and verified
