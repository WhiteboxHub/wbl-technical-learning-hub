"""Pytest fixtures providing an isolated in-memory database, clean cache, and role tokens."""

from collections.abc import Generator
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.config import get_settings
from app.database.session import Base, get_db
from app.dependencies.auth import create_access_token, hash_password
from app.dependencies.rate_limit import reset_rate_limiter
from app.main import create_app
from app.models.student import Enrollment, Student
from app.models.user import User
from app.services.cache_service import cache_service
from app.services.notification_service import audit_events


@pytest.fixture()
def db_session() -> Generator[Session, None, None]:
    """Create a fresh isolated SQLite in-memory database for each test."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def client(db_session: Session, monkeypatch) -> Generator[TestClient, None, None]:
    """Provide a FastAPI TestClient wired to the isolated test database."""
    monkeypatch.setenv("AUTO_SEED", "false")
    get_settings.cache_clear()
    cache_service.clear_memory()
    reset_rate_limiter()
    audit_events.clear()

    test_app = create_app()

    def override_get_db() -> Generator[Session, None, None]:
        yield db_session

    test_app.dependency_overrides[get_db] = override_get_db

    with TestClient(test_app) as test_client:
        yield test_client

    test_app.dependency_overrides.clear()
    get_settings.cache_clear()


@pytest.fixture()
def seeded_users(db_session: Session) -> dict[str, User]:
    """Create admin, instructor, and student users in the test DB."""
    users = {
        "admin": User(
            email="admin@fapi.dev",
            full_name="Admin User",
            hashed_password=hash_password("admin123"),
            role="admin",
        ),
        "instructor": User(
            email="instructor@fapi.dev",
            full_name="Instructor User",
            hashed_password=hash_password("instructor123"),
            role="instructor",
        ),
        "student": User(
            email="student@fapi.dev",
            full_name="Student User",
            hashed_password=hash_password("student123"),
            role="student",
        ),
    }
    db_session.add_all(users.values())
    db_session.commit()
    for user in users.values():
        db_session.refresh(user)
    return users


@pytest.fixture()
def auth_headers(seeded_users: dict[str, User]) -> dict[str, dict[str, str]]:
    """Return Bearer authorization headers keyed by role."""
    headers: dict[str, dict[str, str]] = {}
    for role, user in seeded_users.items():
        token = create_access_token(subject=user.email, role=user.role)
        headers[role] = {"Authorization": f"Bearer {token}"}
    return headers


@pytest.fixture()
def seeded_students(db_session: Session, seeded_users: dict[str, User]) -> list[Student]:
    """Populate sample students for CRUD, filtering, and pagination tests."""
    admin_id = seeded_users["admin"].id
    students = [
        Student(
            student_code="STU-1001",
            full_name="Aarav Sharma",
            email="aarav@university.edu",
            age=20,
            department="Computer Science",
            gpa=3.85,
            is_active=True,
            created_by_id=admin_id,
            enrollments=[Enrollment(course_code="CS101", course_name="Algorithms", grade="A")],
        ),
        Student(
            student_code="STU-1002",
            full_name="Maya Lin",
            email="maya@university.edu",
            age=21,
            department="Data Science",
            gpa=3.92,
            is_active=True,
            created_by_id=admin_id,
        ),
        Student(
            student_code="STU-1003",
            full_name="Noah Kim",
            email="noah@university.edu",
            age=23,
            department="Physics",
            gpa=3.10,
            is_active=False,
            created_by_id=admin_id,
        ),
    ]
    db_session.add_all(students)
    db_session.commit()
    for student in students:
        db_session.refresh(student)
    return students
