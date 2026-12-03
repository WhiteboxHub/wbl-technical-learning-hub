"""Fixed-window rate limiting dependency backed by Redis or in-memory counters."""

import threading
import time

from fastapi import HTTPException, Request, Response, status

from app.config import get_settings
from app.services.cache_service import cache_service

_memory_lock = threading.Lock()
_memory_counters: dict[str, tuple[int, float]] = {}


def reset_rate_limiter() -> None:
    """Reset in-memory rate limit counters (useful in automated tests)."""
    with _memory_lock:
        _memory_counters.clear()


class RateLimiter:
    """Configurable FastAPI dependency that enforces per-client request quotas."""

    def __init__(self, max_requests: int | None = None, window_seconds: int | None = None) -> None:
        self._max_requests = max_requests
        self._window_seconds = window_seconds

    def _limits(self) -> tuple[int, int]:
        settings = get_settings()
        return (
            self._max_requests if self._max_requests is not None else settings.rate_limit_requests,
            self._window_seconds
            if self._window_seconds is not None
            else settings.rate_limit_window_seconds,
        )

    async def __call__(self, request: Request, response: Response) -> None:
        max_requests, window_seconds = self._limits()
        client_host = request.client.host if request.client else "unknown"
        bucket_key = f"ratelimit:{client_host}:{request.url.path}"

        count, retry_after = self._increment(bucket_key, window_seconds)
        remaining = max(0, max_requests - count)

        response.headers["X-RateLimit-Limit"] = str(max_requests)
        response.headers["X-RateLimit-Remaining"] = str(remaining)

        if count > max_requests:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded. Please retry later.",
                headers={
                    "Retry-After": str(retry_after),
                    "X-RateLimit-Limit": str(max_requests),
                    "X-RateLimit-Remaining": "0",
                },
            )

    def _increment(self, key: str, window_seconds: int) -> tuple[int, int]:
        redis_client = cache_service.redis_client
        if redis_client is not None:
            try:
                count = int(redis_client.incr(key))
                if count == 1:
                    redis_client.expire(key, window_seconds)
                ttl = int(redis_client.ttl(key))
                return count, max(1, ttl)
            except Exception:
                pass

        now = time.monotonic()
        with _memory_lock:
            entry = _memory_counters.get(key)
            if entry is None or now >= entry[1]:
                expires_at = now + window_seconds
                _memory_counters[key] = (1, expires_at)
                return 1, window_seconds
            count, expires_at = entry
            count += 1
            _memory_counters[key] = (count, expires_at)
            retry_after = max(1, int(expires_at - now))
            return count, retry_after
