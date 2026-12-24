"""In-memory fault switches and append-only incident records."""
from __future__ import annotations

import json
import os
import threading
from datetime import datetime, timezone
from pathlib import Path

FAULT_NAMES = {"bad_deploy", "slow_query", "connection_pool_exhaustion", "dependency_timeout"}
_active = {name: False for name in FAULT_NAMES}
_version = "v1.0.0"
_lock = threading.RLock()
_held_connections = []
_release_timer: threading.Timer | None = None
_release_callback = None


def _log_dir() -> Path:
    return Path(os.getenv("LOG_DIR", "./logs"))


def _append_jsonl(filename: str, record: dict) -> None:
    directory = _log_dir()
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / filename).open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, separators=(",", ":")) + "\n")


def record_initial_deploy() -> None:
    global _version
    with _lock:
        _version = "v1.0.0"
        from .metrics import set_app_version
        set_app_version(_version)
        _append_jsonl("deploys.jsonl", {"ts": _now(), "service": "orders", "version": _version, "action": "deploy"})


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def get_current_version() -> str:
    with _lock:
        return _version


def is_active(name: str) -> bool:
    with _lock:
        return _active.get(name, False)


def active_faults() -> dict[str, bool]:
    with _lock:
        return dict(_active)


def _release_held() -> None:
    global _held_connections, _release_timer, _release_callback
    with _lock:
        held, callback = _held_connections, _release_callback
        _held_connections = []
        _release_timer = None
        _release_callback = None
    for conn in held:
        try:
            callback(conn)
        except Exception:
            # Pool shutdown may already have returned/closed a connection.
            pass


def _expire_pool_fault() -> None:
    # The automatic 60-second release also clears the switch and its truth record.
    set_fault("connection_pool_exhaustion", False)


def configure_pool_holding(pool, *, duration: float = 60.0) -> None:
    """Check out every pool connection and release them after duration."""
    global _held_connections, _release_timer, _release_callback
    _release_held()
    acquired = []
    try:
        for _ in range(pool.max_size):
            acquired.append(pool.getconn(timeout=3))
    except Exception:
        for conn in acquired:
            pool.putconn(conn)
        raise
    with _lock:
        _held_connections = acquired
        _release_callback = pool.putconn
        _release_timer = threading.Timer(duration, _expire_pool_fault)
        _release_timer.daemon = True
        _release_timer.start()


def set_fault(name: str, active: bool, *, pool=None) -> bool:
    """Set a fault; return whether the state changed."""
    global _version
    if name not in FAULT_NAMES:
        raise ValueError(f"unknown fault: {name}")
    active = bool(active)
    with _lock:
        if _active[name] == active:
            return False
    if name == "connection_pool_exhaustion" and active:
        if pool is None:
            raise RuntimeError("database connection pool is not available")
        configure_pool_holding(pool)
    elif name == "connection_pool_exhaustion" and not active:
        _release_held()
    with _lock:
        if _active[name] == active:
            return False
        _active[name] = active
        action = "injected" if active else "cleared"
        _append_jsonl("ground_truth.jsonl", {"ts": _now(), "fault": name, "action": action})
        if name == "bad_deploy":
            _version = "v1.1.0" if active else "v1.0.0"
            from .metrics import set_app_version
            set_app_version(_version)
            deploy_action = "deploy" if active else "rollback"
            _append_jsonl("deploys.jsonl", {"ts": _now(), "service": "orders", "version": _version, "action": deploy_action})
    return True


def reset_state() -> None:
    """Reset process state for tests."""
    global _version
    _release_held()
    with _lock:
        for name in FAULT_NAMES:
            _active[name] = False
        _version = "v1.0.0"
