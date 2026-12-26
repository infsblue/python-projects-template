"""Ping-style integration tests verifying every service in docker-compose.yml."""

import pytest

from my_package.services import (
    ping_api,
    ping_minio,
    ping_postgres,
    ping_redis,
    ping_worker,
)


@pytest.mark.integration
def test_ping_api() -> None:
    assert ping_api() == "pong"


@pytest.mark.integration
def test_ping_postgres() -> None:
    assert ping_postgres() == "pong"


@pytest.mark.integration
def test_ping_redis() -> None:
    assert ping_redis() == "pong"


@pytest.mark.integration
def test_ping_minio() -> None:
    assert ping_minio() == "pong"


@pytest.mark.integration
def test_ping_worker() -> None:
    assert ping_worker() == "pong"
