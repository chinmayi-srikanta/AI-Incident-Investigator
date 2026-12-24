from __future__ import annotations

import logging
import os
import time
import uuid
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from prometheus_client import CONTENT_TYPE_LATEST
from starlette.responses import Response

from . import db, faults, metrics
from .logging_setup import get_logger, request_id_var

logger = logging.getLogger("orders")


@asynccontextmanager
async def lifespan(app: FastAPI):
    get_logger()
    faults.record_initial_deploy()
    db.initialize()
    try:
        yield
    finally:
        faults.reset_state()
        db.close()


app = FastAPI(title="orders", lifespan=lifespan)


@app.middleware("http")
async def log_requests(request, call_next):
    request_id = request.headers.get("x-request-id") or str(uuid.uuid4())
    token = request_id_var.set(request_id)
    started = time.perf_counter()
    status = 500
    error = None
    # Scrapes and fault switching are not traffic; logging them would leak test clues.
    is_internal = request.url.path == "/metrics" or request.url.path.startswith("/admin/")
    try:
        response = await call_next(request)
        status = response.status_code
        response.headers["x-request-id"] = request_id
        return response
    except Exception as exc:
        error = str(exc)
        raise
    finally:
        duration = time.perf_counter() - started
        route = request.scope.get("route")
        candidate = getattr(route, "path", request.url.path)
        allowed_paths = {"/health", "/orders", "/checkout", "/admin/fault", "/admin/faults"}
        metric_path = candidate if candidate in allowed_paths else "other"
        if not is_internal:
            metrics.http_requests_total.labels(path=metric_path, status=str(status)).inc()
            metrics.http_request_duration_seconds.labels(path=metric_path).observe(duration)
            logger.info("request completed", extra={"path": request.url.path, "status": status,
                                                    "duration_ms": round(duration * 1000, 2),
                                                    "error": error, "request_id": request_id})
        request_id_var.reset(token)


class Checkout(BaseModel):
    item: str
    quantity: int = Field(gt=0)


class FaultSwitch(BaseModel):
    name: str
    active: bool


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/metrics", include_in_schema=False)
def prometheus_metrics():
    return Response(content=metrics.render_metrics(), media_type=CONTENT_TYPE_LATEST)


@app.get("/orders")
def list_orders():
    try:
        with db.connection() as conn:
            delay = max(0.0, float(os.getenv("SLOW_QUERY_SECONDS", "2"))) if faults.is_active("slow_query") else 0.0
            rows = conn.execute("WITH delay AS (SELECT pg_sleep(%s)) SELECT id, item, quantity, created_at FROM orders, delay ORDER BY created_at DESC LIMIT 20", (delay,)).fetchall()
        return [dict(row) if not isinstance(row, tuple) else {"id": row[0], "item": row[1], "quantity": row[2], "created_at": row[3]} for row in rows]
    except RuntimeError as exc:
        if "timed out" in str(exc):
            logger.error("database connection pool timeout", extra={"error": str(exc)})
            raise HTTPException(status_code=503, detail=str(exc)) from exc
        raise HTTPException(status_code=503, detail=str(exc)) from exc


@app.post("/checkout")
def checkout(payload: Checkout):
    if faults.is_active("bad_deploy"):
        error = "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist"
        logger.error("checkout failed after deployment", extra={"error": error})
        raise HTTPException(status_code=500, detail="checkout failed")
    try:
        with db.connection() as conn:
            row = conn.execute("INSERT INTO orders (item, quantity) VALUES (%s, %s) RETURNING id, item, quantity, created_at",
                               (payload.item, payload.quantity)).fetchone()
            conn.commit()
        return dict(row) if not isinstance(row, tuple) else {"id": row[0], "item": row[1], "quantity": row[2], "created_at": row[3]}
    except RuntimeError as exc:
        logger.error("checkout database failure", extra={"error": str(exc)})
        raise HTTPException(status_code=503, detail=str(exc)) from exc


# These admin endpoints are unauthenticated and for local testing only.
@app.post("/admin/fault")
def switch_fault(payload: FaultSwitch):
    try:
        faults.set_fault(payload.name, payload.active, pool=db.pool)
        return {"name": payload.name, "active": faults.is_active(payload.name), "version": faults.get_current_version()}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        logger.error("fault activation failed", extra={"error": str(exc)})
        raise HTTPException(status_code=503, detail=str(exc)) from exc


@app.get("/admin/faults")
def get_faults():
    return {"faults": faults.active_faults(), "version": faults.get_current_version()}
