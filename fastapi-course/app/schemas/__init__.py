"""Pydantic v2 schemas package."""

from app.schemas.auth import Token, TokenPayload, UserRegister, UserResponse
from app.schemas.student import (
    EnrollmentCreate,
    EnrollmentResponse,
    PaginatedStudentsResponse,
    StudentCreate,
    StudentPatch,
    StudentResponse,
    StudentUpdate,
)

__all__ = [
    "Token",
    "TokenPayload",
    "UserRegister",
    "UserResponse",
    "EnrollmentCreate",
    "EnrollmentResponse",
    "StudentCreate",
    "StudentUpdate",
    "StudentPatch",
    "StudentResponse",
    "PaginatedStudentsResponse",
]
