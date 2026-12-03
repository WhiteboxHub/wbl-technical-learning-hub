"""Student business logic and database query service."""

from pathlib import Path
from typing import Literal

from fastapi import HTTPException, UploadFile, status
from sqlalchemy import asc, desc, func, or_, select
from sqlalchemy.orm import Session

from app.models.student import Enrollment, Student
from app.schemas.student import (
    EnrollmentCreate,
    StudentCreate,
    StudentPatch,
    StudentUpdate,
)

SORT_COLUMNS = {
    "id": Student.id,
    "full_name": Student.full_name,
    "gpa": Student.gpa,
    "age": Student.age,
    "created_at": Student.created_at,
}

ALLOWED_AVATAR_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
MAX_AVATAR_BYTES = 2 * 1024 * 1024  # 2 MB
UPLOAD_DIR = Path("uploads")


class StudentService:
    """Encapsulates student CRUD, filtering, sorting, pagination, and uploads."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def list_students(
        self,
        *,
        skip: int = 0,
        limit: int = 10,
        department: str | None = None,
        min_gpa: float | None = None,
        is_active: bool | None = None,
        q: str | None = None,
        sort_by: Literal["id", "full_name", "gpa", "age", "created_at"] = "id",
        order: Literal["asc", "desc"] = "asc",
    ) -> tuple[list[Student], int]:
        stmt = select(Student)

        if department:
            stmt = stmt.where(func.lower(Student.department) == department.strip().lower())
        if min_gpa is not None:
            stmt = stmt.where(Student.gpa >= min_gpa)
        if is_active is not None:
            stmt = stmt.where(Student.is_active == is_active)
        if q:
            pattern = f"%{q.strip()}%"
            stmt = stmt.where(
                or_(
                    Student.full_name.ilike(pattern),
                    Student.email.ilike(pattern),
                    Student.student_code.ilike(pattern),
                    Student.department.ilike(pattern),
                )
            )

        count_stmt = select(func.count()).select_from(stmt.subquery())
        total = int(self.db.scalar(count_stmt) or 0)

        sort_column = SORT_COLUMNS[sort_by]
        sort_expr = asc(sort_column) if order == "asc" else desc(sort_column)
        items = list(self.db.scalars(stmt.order_by(sort_expr).offset(skip).limit(limit)).all())
        return items, total

    def get_student(self, student_id: int) -> Student:
        student = self.db.get(Student, student_id)
        if student is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Student with id={student_id} not found",
            )
        return student

    def _ensure_unique_fields(
        self,
        *,
        student_code: str | None = None,
        email: str | None = None,
        exclude_id: int | None = None,
    ) -> None:
        if student_code is not None:
            stmt = select(Student).where(Student.student_code == student_code)
            if exclude_id is not None:
                stmt = stmt.where(Student.id != exclude_id)
            if self.db.scalar(stmt) is not None:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail=f"Student code '{student_code}' already exists",
                )

        if email is not None:
            stmt = select(Student).where(func.lower(Student.email) == email.lower())
            if exclude_id is not None:
                stmt = stmt.where(Student.id != exclude_id)
            if self.db.scalar(stmt) is not None:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail=f"Student email '{email}' already exists",
                )

    def create_student(self, payload: StudentCreate, created_by_id: int | None = None) -> Student:
        self._ensure_unique_fields(student_code=payload.student_code, email=payload.email)
        student = Student(**payload.model_dump(), created_by_id=created_by_id)
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)
        return student

    def update_student(self, student_id: int, payload: StudentUpdate) -> Student:
        student = self.get_student(student_id)
        self._ensure_unique_fields(
            student_code=payload.student_code,
            email=payload.email,
            exclude_id=student_id,
        )
        for field, value in payload.model_dump().items():
            setattr(student, field, value)
        self.db.commit()
        self.db.refresh(student)
        return student

    def patch_student(self, student_id: int, payload: StudentPatch) -> Student:
        student = self.get_student(student_id)
        updates = payload.model_dump(exclude_unset=True)
        if not updates:
            return student

        self._ensure_unique_fields(
            student_code=updates.get("student_code"),
            email=updates.get("email"),
            exclude_id=student_id,
        )
        for field, value in updates.items():
            setattr(student, field, value)
        self.db.commit()
        self.db.refresh(student)
        return student

    def delete_student(self, student_id: int) -> None:
        student = self.get_student(student_id)
        self.db.delete(student)
        self.db.commit()

    def add_enrollment(self, student_id: int, payload: EnrollmentCreate) -> Enrollment:
        student = self.get_student(student_id)
        enrollment = Enrollment(student_id=student.id, **payload.model_dump())
        self.db.add(enrollment)
        self.db.commit()
        self.db.refresh(enrollment)
        return enrollment

    async def save_avatar(self, student_id: int, file: UploadFile) -> Student:
        student = self.get_student(student_id)
        filename = Path(file.filename or "").name
        ext = Path(filename).suffix.lower()
        if ext not in ALLOWED_AVATAR_EXTENSIONS:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only .png, .jpg, .jpeg, and .webp avatars are allowed",
            )

        content = await file.read()
        if len(content) > MAX_AVATAR_BYTES:
            raise HTTPException(
                status_code=status.HTTP_413_CONTENT_TOO_LARGE,
                detail="Avatar file exceeds 2 MB limit",
            )

        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
        safe_name = f"student_{student.id}{ext}"
        (UPLOAD_DIR / safe_name).write_bytes(content)

        student.avatar_filename = safe_name
        self.db.commit()
        self.db.refresh(student)
        return student
