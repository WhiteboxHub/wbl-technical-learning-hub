"""Tests for Pydantic v2 request validation and path parameter type validation."""

import pytest
from fastapi.testclient import TestClient


def test_invalid_student_id_path_parameter(client: TestClient) -> None:
    response = client.get("/students/not-an-integer")
    assert response.status_code == 422


@pytest.mark.parametrize(
    "bad_payload",
    [
        # Invalid student_code pattern
        {
            "student_code": "INVALID-1",
            "full_name": "Priya Nair",
            "email": "priya@university.edu",
            "age": 20,
            "department": "Computer Science",
            "gpa": 3.5,
        },
        # GPA above 4.0
        {
            "student_code": "STU-2001",
            "full_name": "Priya Nair",
            "email": "priya@university.edu",
            "age": 20,
            "department": "Computer Science",
            "gpa": 4.5,
        },
        # Age below 16
        {
            "student_code": "STU-2001",
            "full_name": "Priya Nair",
            "email": "priya@university.edu",
            "age": 12,
            "department": "Computer Science",
            "gpa": 3.5,
        },
        # Blank full_name after whitespace stripping
        {
            "student_code": "STU-2001",
            "full_name": "   ",
            "email": "priya@university.edu",
            "age": 20,
            "department": "Computer Science",
            "gpa": 3.5,
        },
        # Malformed email
        {
            "student_code": "STU-2001",
            "full_name": "Priya Nair",
            "email": "not-an-email",
            "age": 20,
            "department": "Computer Science",
            "gpa": 3.5,
        },
    ],
)
def test_create_student_validation_errors(
    client: TestClient,
    auth_headers: dict[str, dict[str, str]],
    bad_payload: dict,
) -> None:
    response = client.post("/students", json=bad_payload, headers=auth_headers["admin"])
    assert response.status_code == 422
