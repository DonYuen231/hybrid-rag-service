from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from hybrid_rag import api
from hybrid_rag.config import Settings, get_settings


@pytest.fixture
def client() -> Iterator[TestClient]:
    yield TestClient(api.app)
    api.app.dependency_overrides.clear()


def test_health_returns_ok(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ready_returns_503_when_dependencies_are_unreachable(client: TestClient) -> None:
    # Port 1 on localhost has nothing listening, so both connections are refused.
    api.app.dependency_overrides[get_settings] = lambda: Settings(
        database_url="postgresql://x:x@127.0.0.1:1/x",
        redis_url="redis://127.0.0.1:1/0",
        dependency_timeout=1,
    )
    response = client.get("/ready")
    assert response.status_code == 503
    assert response.json()["checks"] == {"postgres": False, "redis": False}


def test_ready_returns_200_when_dependencies_answer(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(api, "check_postgres", lambda settings: True)
    monkeypatch.setattr(api, "check_redis", lambda settings: True)
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json()["status"] == "ready"
