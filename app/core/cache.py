import json
from typing import Any

from redis.asyncio import Redis

from app.core.config import settings


class RedisCache:
    def __init__(self) -> None:
        self._client: Redis | None = None

    async def connect(self) -> None:
        self._client = Redis.from_url(settings.redis_url, decode_responses=True)

    async def disconnect(self) -> None:
        if self._client:
            await self._client.aclose()
            self._client = None

    async def get_json(self, key: str) -> Any:
        if not self._client:
            return None
        value = await self._client.get(key)
        return json.loads(value) if value else None

    async def set_json(self, key: str, payload: Any, ttl_seconds: int = 120) -> None:
        if not self._client:
            return
        await self._client.setex(key, ttl_seconds, json.dumps(payload))


cache = RedisCache()
