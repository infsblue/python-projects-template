"""Ping helpers for verifying connectivity to each stack service."""

import boto3
import httpx
import psycopg
import redis

from my_package.config import Settings


def ping_api(settings: Settings | None = None) -> str:
    """Ping the FastAPI HTTP service and return 'pong'."""
    cfg = settings or Settings.from_env()
    response = httpx.get(f"{cfg.api_base_url}/ping", timeout=5.0)
    response.raise_for_status()
    data: dict[str, str] = response.json()
    return data["status"]


def ping_postgres(settings: Settings | None = None) -> str:
    """Execute a round-trip SQL ping against PostgreSQL and return 'pong'."""
    cfg = settings or Settings.from_env()
    with psycopg.connect(cfg.postgres_dsn, connect_timeout=5) as conn, conn.cursor() as cur:
        cur.execute("SELECT 'pong';")
        row = cur.fetchone()
    if row is None:
        raise RuntimeError("No response from PostgreSQL")
    return str(row[0])


def ping_redis(settings: Settings | None = None) -> str:
    """Ping Redis and verify a write/read round-trip returning 'pong'."""
    cfg = settings or Settings.from_env()
    client = redis.Redis.from_url(cfg.redis_url, decode_responses=True, socket_timeout=5.0)
    if not client.ping():
        raise RuntimeError("Redis PING returned False")
    client.set("ping:check", "pong", ex=30)
    value = client.get("ping:check")
    return str(value)


def ping_minio(settings: Settings | None = None) -> str:
    """Verify S3 bucket and object round-trip against MinIO returning 'pong'."""
    cfg = settings or Settings.from_env()
    s3 = boto3.client(
        "s3",
        endpoint_url=cfg.minio_endpoint,
        aws_access_key_id=cfg.minio_access_key,
        aws_secret_access_key=cfg.minio_secret_key,
        region_name="us-east-1",
    )
    bucket = "ping-check"
    existing = {item["Name"] for item in s3.list_buckets().get("Buckets", [])}
    if bucket not in existing:
        s3.create_bucket(Bucket=bucket)
    s3.put_object(Bucket=bucket, Key="ping.txt", Body=b"pong")
    obj = s3.get_object(Bucket=bucket, Key="ping.txt")
    body_bytes: bytes = obj["Body"].read()
    return body_bytes.decode("utf-8")


def ping_worker(settings: Settings | None = None) -> str:
    """Verify the background worker has published a live 'pong' heartbeat in Redis."""
    cfg = settings or Settings.from_env()
    client = redis.Redis.from_url(cfg.redis_url, decode_responses=True, socket_timeout=5.0)
    value = client.get(cfg.worker_heartbeat_key)
    if value is None:
        raise RuntimeError("Worker heartbeat key not found in Redis")
    return str(value)
