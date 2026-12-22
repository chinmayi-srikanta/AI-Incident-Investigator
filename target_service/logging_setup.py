"""Structured JSON logging to stdout and LOG_DIR/service.log."""
from __future__ import annotations

import json
import logging
import os
import sys
import threading
from datetime import datetime, timezone
from pathlib import Path
from contextvars import ContextVar

request_id_var: ContextVar[str | None] = ContextVar("request_id", default=None)


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        from .faults import get_current_version
        data = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "service": "orders",
            "version": get_current_version(),
            "request_id": request_id_var.get(),
            "message": record.getMessage(),
        }
        for key in ("path", "status", "duration_ms", "error"):
            if hasattr(record, key):
                data[key] = getattr(record, key)
        return json.dumps(data, separators=(",", ":"), default=str)


class _LockedFileHandler(logging.Handler):
    def __init__(self, path: Path):
        super().__init__()
        path.parent.mkdir(parents=True, exist_ok=True)
        self.stream = path.open("a", encoding="utf-8")
        self.lock = threading.RLock()

    def emit(self, record: logging.LogRecord) -> None:
        with self.lock:
            self.stream.write(self.format(record) + "\n")
            self.stream.flush()


def configure_logging() -> logging.Logger:
    logger = logging.getLogger("orders")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    if not getattr(logger, "_orders_configured", False):
        formatter = JsonFormatter()
        stdout = logging.StreamHandler(sys.stdout)
        stdout.setFormatter(formatter)
        file_handler = _LockedFileHandler(Path(os.getenv("LOG_DIR", "./logs")) / "service.log")
        file_handler.setFormatter(formatter)
        logger.addHandler(stdout)
        logger.addHandler(file_handler)
        logger._orders_configured = True
    return logger


def get_logger() -> logging.Logger:
    return configure_logging()
