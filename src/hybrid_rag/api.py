"""FastAPI app. Milestone 1 only has health and readiness endpoints."""

from typing import Annotated

import psycopg
import redis
from fastapi import Depends, FastAPI, Response, status

from hybrid_rag.config import Settings, get_settings

app = FastAPI(title="hybrid-rag-service")


def check_postgres(settings: Settings) -> bool:
    try:
        with psycopg.connect(
            settings.database_url, connect_timeout=int(settings.dependency_timeout)
        ) as conn:
            conn.execute("SELECT 1")
        return True
    except psycopg.Error:
        return False


def check_redis(settings: Settings) -> bool:
    client = redis.Redis.from_url(
        settings.redis_url,
        socket_connect_timeout=settings.dependency_timeout,
        socket_timeout=settings.dependency_timeout,
    )
    try:
        return bool(client.ping())
    except redis.RedisError:
        return False
    finally:
        client.close()


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness: the process is up. Never touches dependencies."""
    return {"status": "ok"}


@app.get("/ready")
def ready(
    response: Response, settings: Annotated[Settings, Depends(get_settings)]
) -> dict[str, object]:
    """Readiness: Postgres and Redis both answer. Returns 503 if either is down."""
    checks = {"postgres": check_postgres(settings), "redis": check_redis(settings)}
    is_ready = all(checks.values())
    if not is_ready:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return {"status": "ready" if is_ready else "not ready", "checks": checks}
