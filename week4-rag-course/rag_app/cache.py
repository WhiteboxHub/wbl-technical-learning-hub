"""Tenant-safe query cache with hit/miss tracking and invalidation."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field

from rag_app.models import QueryResponse


@dataclass
class RagCache:
    """In-memory response cache keyed by tenant, role, version, and retrieval settings."""

    store: dict[str, QueryResponse] = field(default_factory=dict)
    hits: int = 0
    misses: int = 0

    @staticmethod
    def make_key(
        question: str,
        tenant_id: str,
        user_role: str,
        track: str | None,
        mode: str,
        rerank: bool,
        model_tier: str,
        index_version: str,
        prompt_version: str,
    ) -> str:
        payload = json.dumps(
            {
                "q": question.strip().lower(),
                "tenant": tenant_id,
                "role": user_role,
                "track": track or "",
                "mode": mode,
                "rerank": rerank,
                "tier": model_tier,
                "idx": index_version,
                "prompt": prompt_version,
            },
            sort_keys=True,
        )
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:24]

    def get(self, key: str) -> QueryResponse | None:
        hit = self.store.get(key)
        if hit is not None:
            self.hits += 1
            return hit
        self.misses += 1
        return None

    def set(self, key: str, response: QueryResponse) -> None:
        self.store[key] = response

    def clear(self) -> int:
        count = len(self.store)
        self.store.clear()
        return count

    def stats(self) -> dict[str, object]:
        total = self.hits + self.misses
        return {
            "entries": len(self.store),
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate": round(self.hits / total, 4) if total else 0.0,
        }
