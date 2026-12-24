"""Call the payments service with a short timeout."""
from __future__ import annotations

import os

import httpx

TIMEOUT_SECONDS = 2.0


def charge(delay_seconds: float = 0) -> None:
    url = os.getenv("PAYMENTS_URL", "http://payments:8002")
    response = httpx.post(f"{url}/pay", json={"delay_seconds": delay_seconds}, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()
