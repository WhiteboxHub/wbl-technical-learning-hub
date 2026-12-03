"""Pydantic v2 schemas for Student and Enrollment resources."""

from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class EnrollmentBase(BaseModel):
    """Shared enrollment attributes."""

    course_code: str = Field(min_length=2, max_length=20, examples=["CS301"])
    course_name: str = Field(min_length=2, max_length=120, examples=["Distributed Systems"])
    grade: str | None = Field(default=None, max_length=8, examples=["A"])


class EnrollmentCreate(EnrollmentBase):
    """Request schema for adding a course enrollment."""


class EnrollmentResponse(EnrollmentBase):
    """Response schema for an enrollment record."""

    id: int
    student_id: int

    model_config = ConfigDict(from_attributes=True)


class StudentBase(BaseModel):
    """Shared validated student fields."""

    student_code: str = Field(
        pattern=r"^STU-\d{4,}$",
        examples=["STU-1006"],
        description="Unique code matching STU-XXXX",
    )
    full_name: str = Field(min_length=2, max_length=120, examples=["Priya Nair"])
    email: EmailStr = Field(examples=["priya.nair@university.edu"])
    age: int = Field(ge=16, le=100, examples=[21])
    department: str = Field(min_length=2, max_length=100, examples=["Computer Science"])
    gpa: float = Field(ge=0.0, le=4.0, examples=[3.82])
    is_active: bool = True

    @field_validator("full_name", "department")
    @classmethod
    def strip_and_validate_non_blank(cls, value: str) -> str:
        cleaned = " ".join(value.split())
        if len(cleaned) < 2:
            raise ValueError("Value must contain at least 2 non-space characters")
        return cleaned


class StudentCreate(StudentBase):
    """Request body schema for creating a student."""


class StudentUpdate(StudentBase):
    """Request body schema for full student replacement (PUT)."""


class StudentPatch(BaseModel):
    """Request body schema for partial student updates (PATCH)."""

    student_code: str | None = Field(default=None, pattern=r"^STU-\d{4,}$")
    full_name: str | None = Field(default=None, min_length=2, max_length=120)
    email: EmailStr | None = None
    age: int | None = Field(default=None, ge=16, le=100)
    department: str | None = Field(default=None, min_length=2, max_length=100)
    gpa: float | None = Field(default=None, ge=0.0, le=4.0)
    is_active: bool | None = None

    @field_validator("full_name", "department")
    @classmethod
    def strip_optional_text(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = " ".join(value.split())
        if len(cleaned) < 2:
            raise ValueError("Value must contain at least 2 non-space characters")
        return cleaned


class StudentResponse(StudentBase):
    """Response schema returned to API consumers."""

    id: int
    avatar_filename: str | None = None
    created_at: datetime
    updated_at: datetime
    enrollments: list[EnrollmentResponse] = []

    model_config = ConfigDict(from_attributes=True)


class PaginatedStudentsResponse(BaseModel):
    """Paginated student list envelope."""

    items: list[StudentResponse]
    total: int
    skip: int
    limit: int
