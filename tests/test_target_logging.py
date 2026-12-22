import json
import logging

from target_service import faults
from target_service.logging_setup import JsonFormatter, request_id_var


def test_json_log_format_uses_current_version_and_request_id():
    faults.reset_state()
    record = logging.LogRecord("orders", logging.INFO, "", 1, "request completed", (), None)
    record.path = "/orders"
    record.status = 200
    record.duration_ms = 2.5
    token = request_id_var.set("req-123")
    try:
        data = json.loads(JsonFormatter().format(record))
    finally:
        request_id_var.reset(token)
    assert data["level"] == "INFO"
    assert data["service"] == "orders"
    assert data["version"] == "v1.0.0"
    assert data["request_id"] == "req-123"
    assert data["message"] == "request completed"
    assert data["path"] == "/orders"
    assert data["status"] == 200
    assert data["duration_ms"] == 2.5
    assert "ts" in data
