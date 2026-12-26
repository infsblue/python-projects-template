"""Minimal FastAPI service exposing health and ping endpoints."""

from fastapi import FastAPI

app = FastAPI(title="my-package API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    """Container healthcheck endpoint."""
    return {"status": "ok"}


@app.get("/ping")
def ping() -> dict[str, str]:
    """Service ping endpoint for integration tests."""
    return {"status": "pong"}
