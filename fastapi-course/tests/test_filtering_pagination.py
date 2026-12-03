"""Tests for student filtering, full-text search, sorting, and pagination."""

from fastapi.testclient import TestClient


def test_filter_by_department_and_min_gpa(client: TestClient, seeded_students) -> None:
    resp = client.get("/students?department=Computer+Science&min_gpa=3.8")
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] == 1
    assert body["items"][0]["student_code"] == "STU-1001"


def test_search_and_active_filter(client: TestClient, seeded_students) -> None:
    resp = client.get("/students?q=maya&is_active=true")
    assert resp.status_code == 200
    body = resp.json()
    assert body["total"] == 1
    assert body["items"][0]["full_name"] == "Maya Lin"


def test_sorting_and_pagination(client: TestClient, seeded_students) -> None:
    page1 = client.get("/students?sort_by=gpa&order=desc&skip=0&limit=2")
    assert page1.status_code == 200
    body1 = page1.json()
    assert body1["total"] == 3
    assert len(body1["items"]) == 2
    assert body1["items"][0]["gpa"] >= body1["items"][1]["gpa"]

    page2 = client.get("/students?sort_by=gpa&order=desc&skip=2&limit=2")
    assert page2.status_code == 200
    assert len(page2.json()["items"]) == 1
