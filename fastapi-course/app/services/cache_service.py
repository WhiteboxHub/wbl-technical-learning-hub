"""Cache-aside service backed by Redis with an in-memory TTL fallback."""

import json
import threading
import time
from typing import Any

from app.config import get_settings

try:
    import redis
except ImportError:  # pragma: no cover - optional when redis package is absent
    redis = None


class CacheService:
    """Provides JSON GET/SET/prefix-invalidation across Redis or memory."""

    def __init__(self, redis_url: str = "", default_ttl: int = 60) -> None:
        self._default_ttl = default_ttl
        self._lock = threading.Lock()
        self._memory_store: dict[str, tuple[str, float]] = {}
        self._client = None

        if redis_url and redis is not None:
            try:
                client = redis.Redis.from_url(
                    redis_url,
                    decode_responses=True,
                    socket_connect_timeout=1.0,
                    socket_timeout=1.0,
                )
                client.ping()
                self._client = client
            except Exception:
                self._client = None

    @property
    def backend_name(self) -> str:
        return "redis" if self._client is not None else "memory"

    @property
    def redis_client(self):
        return self._client

    def ping(self) -> bool:
        if self._client is not None:
            try:
                return bool(self._client.ping())
            except Exception:
                return False
        return True

    def get_json(self, key: str) -> Any | None:
        if self._client is not None:
            try:
                raw = self._client.get(key)
                return json.loads(raw) if raw is not None else None
            except Exception:
                return None

        with self._lock:
            entry = self._memory_store.get(key)
            if entry is None:
                return None
            raw, expires_at = entry
            if time.monotonic() >= expires_at:
                del self._memory_store[key]
                return None
            return json.loads(raw)

    def set_json(self, key: str, value: Any, ttl: int | None = None) -> None:
        ttl_seconds = ttl if ttl is not None else self._default_ttl
        payload = json.dumps(value, default=str)

        if self._client is not None:
            try:
                self._client.setex(key, ttl_seconds, payload)
                return
            except Exception:
                pass

        with self._lock:
            self._memory_store[key] = (payload, time.monotonic() + ttl_seconds)

    def delete_prefix(self, prefix: str) -> int:
        if self._client is not None:
            try:
                keys = list(self._client.scan_iter(match=f"{prefix}*"))
                if keys:
                    return int(self._client.delete(*keys))
                return 0
            except Exception:
                pass

        with self._lock:
            matching = [k for k in self._memory_store if k.startswith(prefix)]
            for key in matching:
                del self._memory_store[key]
            return len(matching)

    def clear_memory(self) -> None:
        with self._lock:
            self._memory_store.clear()


_settings = get_settings()
cache_service = CacheService(
    redis_url=_settings.redis_url,
    default_ttl=_settings.cache_ttl_seconds,
)
