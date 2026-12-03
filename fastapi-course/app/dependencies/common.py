"""Common query and service dependencies."""

from typing import Literal
from fastapi import Depends, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.student_service import StudentService


class StudentQueryParams:
    """Reusable query parameters for filtering, searching, sorting, and paging students."""

    def __init__(
        self,
        skip: int = Query(default=0, ge=0, description="Number of records to skip"),
        limit: int = Query(default=10, ge=1, le=100, description="Maximum records to return"),
        department: str | None = Query(default=None, description="Filter by exact department"),
        min_gpa: float | None = Query(default=None, ge=0.0, le=4.0, description="Minimum GPA"),
        is_active: bool | None = Query(default=None, description="Filter by active enrollment status"),
        q: str | None = Query(default=None, min_length=1, description="Search name, email, or code"),
        sort_by: Literal["id", "full_name", "gpa", "age", "created_at"] = Query(default="id"),
        order: Literal["asc", "desc"] = Query(default="asc"),
    ) -> None:
        self.skip = skip
        self.limit = limit
        self.department = department
        self.min_gpa = min_gpa
        self.is_active = is_active
        self.q = q
        self.sort_by = sort_by
        self.order = order


def get_student_service(db: Session = Depends(get_db)) -> StudentService:
    """Inject a StudentService bound to the current request's database session."""
    return StudentService(db)
