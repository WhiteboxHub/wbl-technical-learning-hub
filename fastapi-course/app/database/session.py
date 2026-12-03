"""SQLAlchemy 2.x engine, session management, and startup seeding."""

from collections.abc import Generator
from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import get_settings


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy ORM models."""


def create_db_engine(database_url: str):
    """Create a SQLAlchemy engine configured for SQLite or MySQL."""
    connect_args = {"check_same_thread": False} if database_url.startswith("sqlite") else {}
    return create_engine(
        database_url,
        connect_args=connect_args,
        pool_pre_ping=True,
    )


settings = get_settings()
engine = create_db_engine(settings.database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Yield a scoped SQLAlchemy session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def check_db_health(db: Session) -> bool:
    """Verify database connectivity with a lightweight query."""
    try:
        db.execute(text("SELECT 1"))
        return True
    except Exception:
        return False


def init_db(target_engine=None) -> None:
    """Create database tables if they do not exist."""
    # Import models so SQLAlchemy registers every table on Base.metadata
    from app.models import student, user  # noqa: F401

    Base.metadata.create_all(bind=target_engine or engine)


def seed_initial_data(db: Session) -> None:
    """Populate initial demo users and students when the database is empty."""
    from app.dependencies.auth import hash_password
    from app.models.student import Enrollment, Student
    from app.models.user import User

    if db.query(User).count() == 0:
        demo_users = [
            User(
                email="admin@fapi.dev",
                full_name="Admin User",
                hashed_password=hash_password("admin123"),
                role="admin",
            ),
            User(
                email="instructor@fapi.dev",
                full_name="Instructor User",
                hashed_password=hash_password("instructor123"),
                role="instructor",
            ),
            User(
                email="student@fapi.dev",
                full_name="Student User",
                hashed_password=hash_password("student123"),
                role="student",
            ),
        ]
        db.add_all(demo_users)
        db.flush()

    if db.query(Student).count() == 0:
        admin = db.query(User).filter(User.email == "admin@fapi.dev").first()
        creator_id = admin.id if admin else None
        sample_students = [
            Student(
                student_code="STU-1001",
                full_name="Aarav Sharma",
                email="aarav.sharma@university.edu",
                age=20,
                department="Computer Science",
                gpa=3.85,
                is_active=True,
                created_by_id=creator_id,
                enrollments=[
                    Enrollment(course_code="CS101", course_name="Algorithms", grade="A"),
                    Enrollment(course_code="CS204", course_name="Web APIs", grade="A"),
                ],
            ),
            Student(
                student_code="STU-1002",
                full_name="Maya Lin",
                email="maya.lin@university.edu",
                age=21,
                department="Data Science",
                gpa=3.92,
                is_active=True,
                created_by_id=creator_id,
                enrollments=[
                    Enrollment(course_code="DS201", course_name="Statistical Learning", grade="A"),
                ],
            ),
            Student(
                student_code="STU-1003",
                full_name="Liam O'Connor",
                email="liam.oconnor@university.edu",
                age=22,
                department="Mathematics",
                gpa=3.45,
                is_active=True,
                created_by_id=creator_id,
            ),
            Student(
                student_code="STU-1004",
                full_name="Sofia Alvarez",
                email="sofia.alvarez@university.edu",
                age=19,
                department="Computer Science",
                gpa=3.70,
                is_active=True,
                created_by_id=creator_id,
            ),
            Student(
                student_code="STU-1005",
                full_name="Noah Kim",
                email="noah.kim@university.edu",
                age=23,
                department="Physics",
                gpa=3.10,
                is_active=False,
                created_by_id=creator_id,
            ),
        ]
        db.add_all(sample_students)

    db.commit()
