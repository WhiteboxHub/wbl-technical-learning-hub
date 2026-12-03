"""FastAPI application entrypoint for the Student Management API."""

from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI

from app.config import get_settings
from app.database.session import SessionLocal, init_db, seed_initial_data
from app.middleware import register_middleware
from app.routers import auth, health, students

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database tables and optional starter records on startup."""
    settings = get_settings()
    init_db()
    if settings.auto_seed:
        db = SessionLocal()
        try:
            seed_initial_data(db)
        finally:
            db.close()
    yield


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    settings = get_settings()
    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description=(
            "Progressive FastAPI Student Management API covering routing, Pydantic v2 validation, "
            "SQLAlchemy 2.x CRUD, DI, async background tasks, Redis caching, JWT auth, and rate limiting."
        ),
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        lifespan=lifespan,
    )
    register_middleware(application, settings)
    application.include_router(health.router)
    application.include_router(auth.router)
    application.include_router(students.router)
    return application


app = create_app()
