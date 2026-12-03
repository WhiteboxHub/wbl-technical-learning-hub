"""Tests for Student CRUD lifecycle, enrollments, uploads, async summary, and error cases."""

from pathlib import Path
from fastapi.testclient import TestClient

from app.services import student_service
from app.services.notification_service import audit_events


def test_full_student_crud_lifecycle(
    client: TestClient,
    auth_headers: dict[str, dict[str, str]],
) -> None:
    # Create
    payload = {
        "student_code": "STU-3001",
        "full_name": "  Elena   Vance  ",
        "email": "elena@university.edu",
        "age": 21,
        "department": "Computer Science",
        "gpa": 3.9,
        "is_active": True,
    }
    create_resp = client.post("/students", json=payload, headers=auth_headers["instructor"])
    assert create_resp.status_code == 201
    created = create_resp.json()
    assert created["full_name"] == "Elena Vance"  # Normalized by Pydantic validator
    student_id = created["id"]

    # Background task ran after response
    assert len(audit_events) == 1
    assert audit_events[0]["student_code"] == "STU-3001"

    # Duplicate conflict
    dup_resp = client.post("/students", json=payload, headers=auth_headers["admin"])
    assert dup_resp.status_code == 409

    # Read
    get_resp = client.get(f"/students/{student_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["email"] == "elena@university.edu"

    # PUT full update
    put_payload = {
        "student_code": "STU-3001",
        "full_name": "Elena Vance",
        "email": "elena.vance@university.edu",
        "age": 22,
        "department": "Data Science",
        "gpa": 3.95,
        "is_active": True,
    }
    put_resp = client.put(
        f"/students/{student_id}",
        json=put_payload,
        headers=auth_headers["instructor"],
    )
    assert put_resp.status_code == 200
    assert put_resp.json()["department"] == "Data Science"

    # PATCH partial update
    patch_resp = client.patch(
        f"/students/{student_id}",
        json={"gpa": 3.98},
        headers=auth_headers["instructor"],
    )
    assert patch_resp.status_code == 200
    assert patch_resp.json()["gpa"] == 3.98

    # Delete (admin only)
    del_resp = client.delete(f"/students/{student_id}", headers=auth_headers["admin"])
    assert del_resp.status_code == 204

    # 404 after delete
    assert client.get(f"/students/{student_id}").status_code == 404


def test_add_enrollment_and_upload_avatar(
    client: TestClient,
    seeded_students,
    auth_headers: dict[str, dict[str, str]],
    tmp_path: Path,
    monkeypatch,
) -> None:
    monkeypatch.setattr(student_service, "UPLOAD_DIR", tmp_path)
    student_id = seeded_students[0].id

    enroll_resp = client.post(
        f"/students/{student_id}/enrollments",
        json={"course_code": "CS301", "course_name": "Distributed Systems", "grade": "A"},
        headers=auth_headers["instructor"],
    )
    assert enroll_resp.status_code == 201
    assert enroll_resp.json()["course_code"] == "CS301"

    bad_upload = client.post(
        f"/students/{student_id}/avatar",
        files={"file": ("notes.txt", b"hello", "text/plain")},
        headers=auth_headers["admin"],
    )
    assert bad_upload.status_code == 400

    good_upload = client.post(
        f"/students/{student_id}/avatar",
        files={"file": ("avatar.png", b"\x89PNG\r\n\x1a\n", "image/png")},
        headers=auth_headers["admin"],
    )
    assert good_upload.status_code == 200
    assert good_upload.json()["avatar_filename"] == f"student_{student_id}.png"
    assert (tmp_path / f"student_{student_id}.png").exists()


def test_async_summary_endpoint(client: TestClient) -> None:
    response = client.get("/students/async-summary?department=Computer+Science")
    assert response.status_code == 200
    data = response.json()
    assert data["scholarship"]["department_filter"] == "Computer Science"
    assert data["registrar"]["registrar_sync"] == "healthy"
