"""Unit tests run on the host without external container services."""

import pytest
from fastapi.testclient import TestClient

from my_package.api import app
from my_package.config import Settings
from my_package.main import greet


@pytest.mark.unit
def test_greet_default() -> None:
    assert greet() == "Hello, world!"


@pytest.mark.unit
def test_greet_custom_name() -> None:
    assert greet("InfsBlue") == "Hello, InfsBlue!"


@pytest.mark.unit
def test_settings_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("API_BASE_URL", raising=False)
    settings = Settings.from_env()
    assert settings.api_base_url == "http://api:8000"
    assert settings.worker_heartbeat_key == "worker:heartbeat"


@pytest.mark.unit
def test_api_endpoints_in_memory() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/ping").json() == {"status": "pong"}
