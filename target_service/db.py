"""Small psycopg 3 connection-pool wrapper for the orders service."""
from __future__ import annotations

import os
from contextlib import contextmanager

pool = None


def create_pool():
    from psycopg_pool import ConnectionPool
    return ConnectionPool(
        conninfo=(f"host={os.environ['ORDERS_DB_HOST']} user={os.environ['ORDERS_DB_USER']} "
                  f"password={os.environ['ORDERS_DB_PASSWORD']} dbname={os.environ['ORDERS_DB_NAME']}"),
        min_size=0,
        max_size=max(1, int(os.getenv("POOL_SIZE", "5"))),
        timeout=3,
        open=True,
    )


def initialize() -> None:
    global pool
    pool = create_pool()
    from .metrics import register_pool
    register_pool(pool)
    with connection() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS orders (id serial primary key, item text, quantity int, created_at timestamptz default now())")
        conn.commit()


@contextmanager
def connection():
    if pool is None:
        raise RuntimeError("database connection pool has not been initialized")
    try:
        conn = pool.getconn(timeout=3)
    except Exception as exc:
        if type(exc).__name__ != "PoolTimeout":
            raise
        raise RuntimeError("timed out waiting 3 seconds for an orders database connection") from exc
    try:
        yield conn
    finally:
        pool.putconn(conn)


def close() -> None:
    global pool
    if pool is not None:
        pool.close()
        pool = None
    from .metrics import register_pool
    register_pool(None)
