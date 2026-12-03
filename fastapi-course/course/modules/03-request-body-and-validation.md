# Module 03 — Request Body and Validation

## What You Will Learn
- Why unvalidated `dict` payloads cause subtle bugs
- How Pydantic v2 `BaseModel`, `Field`, and `@field_validator` enforce strict contracts
- Separating request schemas from database models
- Handling multipart file uploads (`UploadFile`)

## Prerequisites
- [Module 02 — Routing and Parameters](02-routing-and-parameters.md)

## Concept
### Beat 1 — Understand
**The problem:** Accepting raw JSON (`payload: dict`) allows negative ages, `gpa: 99.0`, malformed emails, or whitespace-only names to reach your database.

**The FastAPI + Pydantic v2 solution:**
```text
Invalid JSON payload -> Pydantic v2 validation -> Automatic 422 JSON error -> Only clean data enters your handler
```

Key Pydantic v2 tools:
- `Field(ge=0.0, le=4.0, pattern=r"^STU-\d{4,}$")` for numeric bounds and regex constraints
- `EmailStr` for email validation
- `@field_validator` for normalizing whitespace and custom business rules
- `UploadFile = File(...)` for streaming and validating uploaded files

## Minimal Example
```python
from pydantic import BaseModel, EmailStr, Field, field_validator

class StudentCreate(BaseModel):
    student_code: str = Field(pattern=r"^STU-\d{4,}$")
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    age: int = Field(ge=16, le=100)
    gpa: float = Field(ge=0.0, le=4.0)

    @field_validator("full_name")
    @classmethod
    def clean_name(cls, v: str) -> str:
        cleaned = " ".join(v.split())
        if len(cleaned) < 2:
            raise ValueError("Name cannot be blank")
        return cleaned
```

## Practical Implementation
### Beat 2 — Build
Review [app/schemas/student.py](../../app/schemas/student.py) and `save_avatar` in [app/services/student_service.py](../../app/services/student_service.py):
- `StudentBase` defines shared rules (`student_code`, `age`, `gpa`, `EmailStr`, `@field_validator`).
- `StudentPatch` makes every field optional for `PATCH` requests.
- `POST /students/{student_id}/avatar` validates extension (`.png`, `.jpg`, `.jpeg`, `.webp`) and size (<= 2 MB).

## Run It
### Beat 3 — Run
```bash
uvicorn app.main:app --reload
```

## Verify It
In Swagger UI (`/docs`), click **Authorize** (`admin@fapi.dev` / `admin123`), then send an invalid payload to `POST /students` (for example `gpa: 4.5` or `student_code: "BAD"`). Next send a valid payload:
```json
{
  "student_code": "STU-1099",
  "full_name": "  Priya   Nair  ",
  "email": "priya.nair@university.edu",
  "age": 21,
  "department": "Computer Science",
  "gpa": 3.85,
  "is_active": true
}
```

## What to Observe
### Beat 4 — Observe
- `gpa: 4.5` is rejected with HTTP `422` showing the exact field path `["body", "gpa"]`.
- Extra spaces in `"  Priya   Nair  "` are collapsed to `"Priya Nair"` before hitting the database.

## Practice Exercise
### Beat 5 — Practice
1. Add a `@field_validator("department")` check in [app/schemas/student.py](../../app/schemas/student.py) (or extend `EnrollmentBase`) so `course_code` is automatically converted to uppercase (`.strip().upper()`).
2. Test `POST /students/1/enrollments` with `"course_code": "cs305"` and confirm the response returns `"CS305"`.

## Done-check
- [ ] Invalid payloads return structured `422` errors
- [ ] Valid payloads normalize whitespace and succeed with `201 Created`
- [ ] Uppercase `course_code` validator implemented and verified
