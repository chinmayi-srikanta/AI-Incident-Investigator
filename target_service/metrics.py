"""Prometheus metrics for the orders service."""
from __future__ import annotations

from prometheus_client import CollectorRegistry, Counter, Gauge, Histogram, generate_latest

registry = CollectorRegistry(auto_describe=True)
http_requests_total = Counter(
    "http_requests_total", "HTTP requests handled", ("path", "status"), registry=registry
)
http_request_duration_seconds = Histogram(
    "http_request_duration_seconds",
    "HTTP request duration in seconds",
    ("path",),
    buckets=(0.05, 0.1, 0.25, 0.5, 1, 2, 3, 5, 10),
    registry=registry,
)
app_version_info = Gauge("app_version_info", "Current orders service version", ("version",), registry=registry)

_pool = None


def set_app_version(version: str) -> None:
    """Expose one version label at a time."""
    app_version_info.clear()
    app_version_info.labels(version=version).set(1)


def register_pool(pool) -> None:
    global _pool
    _pool = pool


def _pool_stat(key: str) -> float:
    pool = _pool
    if pool is None:
        return 0
    try:
        return float(pool.get_stats().get(key, 0))
    except Exception:
        return 0


db_pool_connections_in_use = Gauge(
    "db_pool_connections_in_use", "Database pool connections currently checked out", registry=registry
)
db_pool_connections_available = Gauge(
    "db_pool_connections_available", "Database pool connections available", registry=registry
)
db_pool_requests_waiting = Gauge(
    "db_pool_requests_waiting", "Requests currently waiting for a database connection", registry=registry
)
db_pool_connections_in_use.set_function(lambda: max(0, _pool_stat("pool_size") - _pool_stat("pool_available")))
db_pool_connections_available.set_function(lambda: _pool_stat("pool_available"))
db_pool_requests_waiting.set_function(lambda: _pool_stat("requests_waiting"))


def render_metrics() -> bytes:
    return generate_latest(registry)
