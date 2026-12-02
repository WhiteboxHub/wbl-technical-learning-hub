"""
Friday: The Restaurant, Fully Staffed - Health & Readiness Probes
Kubernetes liveness and readiness probe endpoints.
"""
import time
from datetime import datetime, timezone
from fastapi import APIRouter, Response, status
from app.config import settings
from app.services.cache import cache_service
from app.services.storage import storage_service

router = APIRouter(tags=["Health & Telemetry"])

START_TIME = time.time()


@router.get("/healthz/live", status_code=status.HTTP_200_OK)
def liveness_probe():
    """
    K8s Liveness Probe: Verifies the web server process is alive.
    If this fails, Kubernetes terminates and restarts the pod.
    """
    return {
        "status": "alive",
        "story_anchor": "The Chef is Breathing",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@router.get("/healthz/ready")
def readiness_probe(response: Response):
    """
    K8s Readiness Probe: Verifies dependencies (cache, storage, disk) are ready.
    If this fails, K8s temporarily removes the pod from the Service load balancer.
    """
    cache_health = cache_service.health_check()
    storage_health = storage_service.health_check()
    
    is_ready = cache_health["connected"] and storage_health["ready"]
    
    if not is_ready:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {
            "status": "not_ready",
            "dependencies": {
                "cache": cache_health,
                "storage": storage_health
            }
        }
        
    return {
        "status": "ready",
        "story_anchor": "The Kitchen is Prepped",
        "dependencies": {
            "cache": cache_health,
            "storage": storage_health
        },
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@router.get("/healthz")
def full_health_diagnostic():
    """General health overview for monitors and CI/CD smoke tests."""
    uptime = time.time() - START_TIME
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
        "uptime_seconds": round(uptime, 2),
        "story_anchor": settings.STORY_ANCHOR,
        "cache": cache_service.health_check(),
        "storage": storage_service.health_check(),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
