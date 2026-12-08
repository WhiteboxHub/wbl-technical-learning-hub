"""
Tuesday: The Growing City - Caching Layer
High-throughput cache implementation with transparent fallback to in-memory store.
"""
import json
import logging
from typing import Optional, Any
from app.config import settings

logger = logging.getLogger("bistro.cache")

class CacheService:
    def __init__(self):
        self._redis_client = None
        self._in_memory_store = {}
        self._is_redis_connected = False
        self._init_redis()

    def _init_redis(self):
        try:
            import redis
            client = redis.Redis(
                host=settings.REDIS_HOST,
                port=settings.REDIS_PORT,
                decode_responses=True,
                socket_connect_timeout=1.0,
                socket_timeout=1.0
            )
            client.ping()
            self._redis_client = client
            self._is_redis_connected = True
            logger.info(f"Connected to Redis at {settings.REDIS_HOST}:{settings.REDIS_PORT}")
        except Exception as e:
            self._is_redis_connected = False
            self._redis_client = None
            logger.warning(f"Redis unavailable ({e}). Falling back to local in-memory cache.")

    def get(self, key: str) -> Optional[Any]:
        if self._is_redis_connected and self._redis_client:
            try:
                data = self._redis_client.get(key)
                if data:
                    return json.loads(data)
                return None
            except Exception as e:
                logger.warning(f"Redis read error: {e}, falling back to memory.")
        return self._in_memory_store.get(key)

    def set(self, key: str, value: Any, ttl_seconds: Optional[int] = None) -> bool:
        ttl = ttl_seconds or settings.CACHE_TTL_SECONDS
        if self._is_redis_connected and self._redis_client:
            try:
                self._redis_client.setex(key, ttl, json.dumps(value))
                return True
            except Exception as e:
                logger.warning(f"Redis write error: {e}, falling back to memory.")
        self._in_memory_store[key] = value
        return True

    def delete(self, key: str) -> bool:
        if self._is_redis_connected and self._redis_client:
            try:
                self._redis_client.delete(key)
            except Exception:
                pass
        self._in_memory_store.pop(key, None)
        return True

    def health_check(self) -> dict:
        return {
            "type": "redis" if self._is_redis_connected else "in_memory_fallback",
            "connected": True,
            "redis_active": self._is_redis_connected
        }


cache_service = CacheService()
