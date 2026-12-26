"""Minimal background worker publishing a live heartbeat to Redis."""

import signal
import time
from types import FrameType

import redis

from my_package.config import Settings

_running = True


def _handle_stop(signum: int, frame: FrameType | None) -> None:
    """Stop the worker loop cleanly on SIGTERM/SIGINT."""
    del signum, frame
    global _running
    _running = False


def run_worker() -> None:
    """Publish a periodic heartbeat key in Redis until stopped."""
    signal.signal(signal.SIGTERM, _handle_stop)
    signal.signal(signal.SIGINT, _handle_stop)

    settings = Settings.from_env()
    client = redis.Redis.from_url(settings.redis_url, decode_responses=True)

    while _running:
        client.set(settings.worker_heartbeat_key, "pong", ex=30)
        time.sleep(1.0)


if __name__ == "__main__":
    run_worker()
