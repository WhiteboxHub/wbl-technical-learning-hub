"""Student CRUD, search, pagination, caching, async, and file upload routes."""

from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    File,
    Response,
    UploadFile,
    status,
)

from app.dependencies.auth import require_roles
from app.dependencies.common import StudentQueryParams, get_student_service
from app.dependencies.rate_limit import RateLimiter
from app.models.user import User
from app.schemas.student import (
    EnrollmentCreate,
    EnrollmentResponse,
    PaginatedStudentsResponse,
    StudentCreate,
    StudentPatch,
    StudentResponse,
    StudentUpdate,
)
from app.services.cache_service import cache_service
from app.services.notification_service import (
    fetch_external_academic_summary,
    record_student_audit_event,
)
from app.services.student_service import StudentService

router = APIRouter(prefix="/students", tags=["Students"])


# Declared before /{student_id} so 'async-summary' is not parsed as an integer ID
@router.get("/async-summary", summary="Fetch concurrent async academic summary")
async def get_async_summary(department: str | None = None) -> dict[str, object]:
    """Demonstrate async/await with concurrent I/O calls."""
    return await fetch_external_academic_summary(department=department)


@router.get(
    "",
    response_model=PaginatedStudentsResponse,
    summary="List students with filtering, search, sorting, pagination, and caching",
    dependencies=[Depends(RateLimiter())],
)
def list_students(
    response: Response,
    params: StudentQueryParams = Depends(),
    service: StudentService = Depends(get_student_service),
):
    """Return a paginated list of students using cache-aside."""
    cache_key = (
        f"students:list:{params.skip}:{params.limit}:{params.department}:"
        f"{params.min_gpa}:{params.is_active}:{params.q}:{params.sort_by}:{params.order}"
    )
    cached = cache_service.get_json(cache_key)
    if cached is not None:
        response.headers["X-Cache"] = "HIT"
        return cached

    items, total = service.list_students(
        skip=params.skip,
        limit=params.limit,
        department=params.department,
        min_gpa=params.min_gpa,
        is_active=params.is_active,
        q=params.q,
        sort_by=params.sort_by,
        order=params.order,
    )
    payload = PaginatedStudentsResponse(
        items=[StudentResponse.model_validate(item) for item in items],
        total=total,
        skip=params.skip,
        limit=params.limit,
    ).model_dump(mode="json")
    cache_service.set_json(cache_key, payload)
    response.headers["X-Cache"] = "MISS"
    return payload


@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Get a single student by ID",
    dependencies=[Depends(RateLimiter())],
)
def get_student(
    student_id: int,
    response: Response,
    service: StudentService = Depends(get_student_service),
):
    """Fetch a single student record with cache-aside."""
    cache_key = f"students:item:{student_id}"
    cached = cache_service.get_json(cache_key)
    if cached is not None:
        response.headers["X-Cache"] = "HIT"
        return cached

    student = service.get_student(student_id)
    payload = StudentResponse.model_validate(student).model_dump(mode="json")
    cache_service.set_json(cache_key, payload)
    response.headers["X-Cache"] = "MISS"
    return payload


@router.post(
    "",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new student (admin or instructor)",
)
def create_student(
    payload: StudentCreate,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(require_roles("admin", "instructor")),
    service: StudentService = Depends(get_student_service),
):
    """Create a student, invalidate cache, and enqueue a background welcome audit."""
    student = service.create_student(payload, created_by_id=current_user.id)
    cache_service.delete_prefix("students:")
    background_tasks.add_task(
        record_student_audit_event,
        "student.created",
        student.student_code,
        student.email,
    )
    return student


@router.put(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Replace an existing student record (admin or instructor)",
)
def update_student(
    student_id: int,
    payload: StudentUpdate,
    _: User = Depends(require_roles("admin", "instructor")),
    service: StudentService = Depends(get_student_service),
):
    """Fully update a student and invalidate cached student responses."""
    student = service.update_student(student_id, payload)
    cache_service.delete_prefix("students:")
    return student


@router.patch(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Partially update a student record (admin or instructor)",
)
def patch_student(
    student_id: int,
    payload: StudentPatch,
    _: User = Depends(require_roles("admin", "instructor")),
    service: StudentService = Depends(get_student_service),
):
    """Update one or more fields on a student and invalidate cached responses."""
    student = service.patch_student(student_id, payload)
    cache_service.delete_prefix("students:")
    return student


@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a student record (admin only)",
)
def delete_student(
    student_id: int,
    _: User = Depends(require_roles("admin")),
    service: StudentService = Depends(get_student_service),
) -> None:
    """Delete a student record (restricted to admin role) and invalidate cache."""
    service.delete_student(student_id)
    cache_service.delete_prefix("students:")


@router.post(
    "/{student_id}/enrollments",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Enroll a student in a course (admin or instructor)",
)
def add_enrollment(
    student_id: int,
    payload: EnrollmentCreate,
    _: User = Depends(require_roles("admin", "instructor")),
    service: StudentService = Depends(get_student_service),
):
    """Add a course enrollment to a student and invalidate cached records."""
    enrollment = service.add_enrollment(student_id, payload)
    cache_service.delete_prefix("students:")
    return enrollment


@router.post(
    "/{student_id}/avatar",
    response_model=StudentResponse,
    summary="Upload a student avatar image (admin or instructor)",
)
async def upload_avatar(
    student_id: int,
    file: UploadFile = File(...),
    _: User = Depends(require_roles("admin", "instructor")),
    service: StudentService = Depends(get_student_service),
):
    """Upload and validate an avatar image for a student."""
    student = await service.save_avatar(student_id, file)
    cache_service.delete_prefix("students:")
    return student
