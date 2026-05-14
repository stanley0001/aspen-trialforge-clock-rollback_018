from __future__ import annotations

from typing import Callable, Dict

import pytest
from fastapi.testclient import TestClient

from trialforge import auth, clock, models
from trialforge.main import app


@pytest.fixture(autouse=True)
def _reset_state():
    models.store.reset()
    models.seed(models.store)
    auth._clear_tokens()
    clock.clear_override()
    yield
    clock.clear_override()


@pytest.fixture()
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture()
def admin_token(client: TestClient) -> str:
    r = client.post("/auth/login", json={"username": "admin", "password": "admin123"})
    assert r.status_code == 200, r.text
    return r.json()["token"]


@pytest.fixture()
def alice_token(client: TestClient) -> str:
    """alice has an expired free trial."""
    r = client.post("/auth/login", json={"username": "alice", "password": "alice123"})
    assert r.status_code == 200, r.text
    return r.json()["token"]


@pytest.fixture()
def bob_token(client: TestClient) -> str:
    """bob has an active free trial (expires 2025-01-11)."""
    r = client.post("/auth/login", json={"username": "bob", "password": "bob123"})
    assert r.status_code == 200, r.text
    return r.json()["token"]


@pytest.fixture()
def carol_token(client: TestClient) -> str:
    """carol has a paid subscription."""
    r = client.post("/auth/login", json={"username": "carol", "password": "carol123"})
    assert r.status_code == 200, r.text
    return r.json()["token"]


@pytest.fixture()
def auth_header() -> Callable[[str], Dict[str, str]]:
    def _make(token: str) -> Dict[str, str]:
        return {"Authorization": f"Bearer {token}"}

    return _make
