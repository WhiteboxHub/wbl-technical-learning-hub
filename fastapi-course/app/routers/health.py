"""Root, health check, and diagnostics endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database.session import check_db_health, engine, get_db
from app.dependencies.auth import verify_api_key
from app.services.cache_service import cache_service
from app.services.notification_service import audit_events

router = APIRouter(tags=["Health"])


@router.get("/", summary="API root welcome")
def read_root() -> dict[str, str]:
    """Return basic API metadata and documentation links."""
    settings = get_settings()
    return {
        "message": f"Welcome to the {settings.app_name}",
        "version": settings.app_version,
        "docs": "/docs",
        "redoc": "/redoc",
        "health": "/health",
    }


@router.get("/health", summary="Liveness and readiness check")
def health_check(db: Session = Depends(get_db)) -> dict[str, str]:
    """Verify database and cache readiness."""
    if not check_db_health(db):
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection failed",
        )
    return {
        "status": "healthy",
        "database": "ok",
        "cache": cache_service.backend_name,
    }


@router.get(
    "/health/details",
    summary="Detailed diagnostics (API key protected)",
    dependencies=[Depends(verify_api_key)],
)
def health_details() -> dict[str, object]:
    """Expose runtime diagnostics when a valid X-API-Key header is provided."""
    settings = get_settings()
    return {
        "environment": settings.environment,
        "database_dialect": engine.dialect.name,
        "cache_backend": cache_service.backend_name,
        "cache_ping": cache_service.ping(),
        "recent_audit_events": audit_events[-10:],
    }
