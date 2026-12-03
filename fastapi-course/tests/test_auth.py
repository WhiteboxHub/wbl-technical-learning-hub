"""Tests for registration, OAuth2/JWT login, 401/403 RBAC, and preferences."""

from datetime import timedelta
from fastapi.testclient import TestClient

from app.dependencies.auth import create_access_token


def test_register_login_and_me(client: TestClient) -> None:
    reg_resp = client.post(
        "/auth/register",
        json={
            "email": "new.user@fapi.dev",
            "full_name": "New User",
            "password": "strongpassword",
        },
    )
    assert reg_resp.status_code == 201
    assert reg_resp.json()["role"] == "student"

    dup_resp = client.post(
        "/auth/register",
        json={
            "email": "new.user@fapi.dev",
            "full_name": "New User",
            "password": "strongpassword",
        },
    )
    assert dup_resp.status_code == 409

    login_resp = client.post(
        "/auth/login",
        data={"username": "new.user@fapi.dev", "password": "strongpassword"},
    )
    assert login_resp.status_code == 200
    token = login_resp.json()["access_token"]

    me_resp = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me_resp.status_code == 200
    assert me_resp.json()["email"] == "new.user@fapi.dev"


def test_invalid_and_expired_jwt_return_401(client: TestClient, seeded_users) -> None:
    assert client.get("/auth/me").status_code == 401
    assert (
        client.get("/auth/me", headers={"Authorization": "Bearer invalid.token.here"}).status_code
        == 401
    )

    expired = create_access_token(
        subject="admin@fapi.dev",
        role="admin",
        expires_delta=timedelta(seconds=-10),
    )
    expired_resp = client.get("/auth/me", headers={"Authorization": f"Bearer {expired}"})
    assert expired_resp.status_code == 401


def test_rbac_401_and_403_enforcement(
    client: TestClient,
    seeded_students,
    auth_headers: dict[str, dict[str, str]],
) -> None:
    student_id = seeded_students[0].id
    new_student = {
        "student_code": "STU-9001",
        "full_name": "Test Student",
        "email": "test.student@university.edu",
        "age": 20,
        "department": "Mathematics",
        "gpa": 3.5,
    }

    # Unauthenticated write -> 401
    assert client.post("/students", json=new_student).status_code == 401

    # Student role write -> 403
    assert (
        client.post("/students", json=new_student, headers=auth_headers["student"]).status_code
        == 403
    )

    # Instructor role can create (201) but cannot delete (403)
    assert (
        client.post("/students", json=new_student, headers=auth_headers["instructor"]).status_code
        == 201
    )
    assert (
        client.delete(
            f"/students/{student_id}", headers=auth_headers["instructor"]
        ).status_code
        == 403
    )

    # Admin role can delete (204)
    assert (
        client.delete(f"/students/{student_id}", headers=auth_headers["admin"]).status_code == 204
    )


def test_preferences_form_header_and_cookie(client: TestClient) -> None:
    client.cookies.set("preferred_page_size", "25")
    resp = client.post(
        "/auth/preferences",
        data={"theme": "dark"},
        headers={"X-Client-Version": "2.1.0"},
    )
    assert resp.status_code == 200
    assert resp.json() == {
        "theme": "dark",
        "client_version": "2.1.0",
        "preferred_page_size": "25",
    }
