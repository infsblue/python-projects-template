"""Runtime configuration loaded from environment variables."""

import os
from dataclasses import dataclass
from typing import Self


@dataclass(frozen=True)
class Settings:
    """Service connection settings."""

    api_base_url: str
    postgres_dsn: str
    redis_url: str
    minio_endpoint: str
    minio_access_key: str
    minio_secret_key: str
    worker_heartbeat_key: str

    @classmethod
    def from_env(cls) -> Self:
        """Load settings from environment variables with Docker Compose defaults."""
        return cls(
            api_base_url=os.getenv("API_BASE_URL", "http://api:8000"),
            postgres_dsn=os.getenv(
                "POSTGRES_DSN",
                "postgresql://app:app_password@postgres:5432/app_db",
            ),
            redis_url=os.getenv("REDIS_URL", "redis://redis:6379/0"),
            minio_endpoint=os.getenv("MINIO_ENDPOINT", "http://minio:9000"),
            minio_access_key=os.getenv("MINIO_ACCESS_KEY", "minioadmin"),
            minio_secret_key=os.getenv("MINIO_SECRET_KEY", "minioadmin"),
            worker_heartbeat_key=os.getenv("WORKER_HEARTBEAT_KEY", "worker:heartbeat"),
        )
