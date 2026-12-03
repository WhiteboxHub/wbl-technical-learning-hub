# Module 05 — Database and SQLAlchemy

## What You Will Learn
- Moving from temporary memory to persistent relational storage with SQLAlchemy 2.x
- Defining ORM models (`Mapped`, `mapped_column`, `relationship`)
- Managing per-request database sessions (`SessionLocal`, `get_db`) and transactions
- Connecting the Student Management API to MySQL (with SQLite for local fallback)

## Prerequisites
- [Module 04 — Response Models and CRUD](04-response-models-and-crud.md)

## Concept
### Beat 1 — Understand
In-memory Python lists disappear whenever Uvicorn reloads. **SQLAlchemy 2.x** maps Python classes (`Student`, `Enrollment`, `User`) to SQL tables and manages transactions safely.

Why MySQL + SQLAlchemy 2.x:
- Type-safe models using `Mapped[...]` and `mapped_column(...)`
- Foreign keys and 1-to-many relationships (`Student.enrollments`)
- Session lifecycle via generator dependency (`try: yield db finally: db.close()`) so connections never leak

*(Note: Document databases like MongoDB can be added as an optional advanced extension later, but one solid relational database avoids unnecessary complexity.)*

## Minimal Example
```python
from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

class Student(Base):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    full_name: Mapped[str] = mapped_column(String(120), nullable=False)
    enrollments = relationship("Enrollment", back_populates="student", cascade="all, delete-orphan")
```

## Practical Implementation
### Beat 2 — Build
Review:
- [app/database/session.py](../../app/database/session.py): `create_db_engine`, `SessionLocal`, `get_db`, `init_db`, `seed_initial_data`
- [app/models/student.py](../../app/models/student.py): `Student` and `Enrollment` models with explicit `String(length)` columns for MySQL compatibility
- [app/models/user.py](../../app/models/user.py): `User` model linked via `created_by_id`

## Run It
### Beat 3 — Run
Start MySQL + Redis + API via Docker Compose (or just start MySQL and update `DATABASE_URL` in `.env`):
```bash
docker compose up -d db
```
Set `.env`:
```env
DATABASE_URL="mysql+pymysql://fapi_user:fapi_pass@localhost:3306/student_db"
```
Then run:
```bash
uvicorn app.main:app --reload
```

## Verify It
```bash
curl -H "X-API-Key: dev-service-api-key" http://127.0.0.1:8000/health/details
```
Check `"database_dialect": "mysql"` (or `"sqlite"` if running locally without MySQL). Restart Uvicorn and confirm previously created students persist!

## What to Observe
### Beat 4 — Observe
- Creating a student with `POST /students` followed by a server restart keeps the record intact.
- Deleting a student automatically deletes its `Enrollment` rows via `cascade="all, delete-orphan"`.

## Practice Exercise
### Beat 5 — Practice
1. Add an optional `phone: Mapped[str | None] = mapped_column(String(20), nullable=True)` column to `Student` in [app/models/student.py](../../app/models/student.py) and expose it in [app/schemas/student.py](../../app/schemas/student.py).
2. Run `bash scripts/reset.sh` (or recreate tables), restart Uvicorn, and verify `phone` persists across requests.

## Done-check
- [ ] Database tables auto-create on startup
- [ ] Student + Enrollment 1-to-many relationship works
- [ ] Records survive server restarts
- [ ] `phone` field added and persisted
