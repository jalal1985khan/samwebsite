"""Upstash Redis connection — cache, sessions, rate limiting."""
import json
from typing import Any
import redis.asyncio as aioredis
from app.core.config import get_settings

settings = get_settings()

_redis: aioredis.Redis | None = None


def get_redis() -> aioredis.Redis:
    global _redis
    if _redis is None:
        _redis = aioredis.from_url(
            settings.REDIS_URL,
            encoding="utf-8",
            decode_responses=True,
        )
    return _redis


# ─── Cache helpers ────────────────────────────────────

async def cache_get(key: str) -> Any | None:
    r = get_redis()
    value = await r.get(key)
    if value:
        return json.loads(value)
    return None


async def cache_set(key: str, value: Any, ttl_seconds: int = 300) -> None:
    r = get_redis()
    await r.setex(key, ttl_seconds, json.dumps(value, default=str))


async def cache_delete(key: str) -> None:
    r = get_redis()
    await r.delete(key)


async def cache_delete_pattern(pattern: str) -> None:
    r = get_redis()
    keys = await r.keys(pattern)
    if keys:
        await r.delete(*keys)


# ─── TTL constants ────────────────────────────────────
CACHE_TTL = {
    "dashboard_stats": 300,      # 5 min
    "kpi_metrics": 600,          # 10 min
    "farmer_list": 120,          # 2 min
    "product_list": 3600,        # 1 hour
    "settings": 3600,            # 1 hour
    "ai_recommendation": 1800,   # 30 min
}
