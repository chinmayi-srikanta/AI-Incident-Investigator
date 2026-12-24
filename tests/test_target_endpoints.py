from contextlib import contextmanager
from unittest.mock import Mock

from fastapi.testclient import TestClient

from target_service import db, faults, payments_client
from target_service.main import app


class FakeConnection:
    def __init__(self):
        self.sql = []

    def execute(self, query, params=()):
        self.sql.append((query, params))
        result = Mock()
        result.fetchall.return_value = [(1, "tea", 2, "2026-01-01T00:00:00Z")]
        result.fetchone.return_value = (2, "coffee", 1, "2026-01-02T00:00:00Z")
        return result

    def commit(self):
        pass


def test_endpoint_behavior_with_mocked_database(tmp_path, monkeypatch):
    monkeypatch.setenv("LOG_DIR", str(tmp_path))
    faults.reset_state()
    conn = FakeConnection()

    @contextmanager
    def fake_connection():
        yield conn

    monkeypatch.setattr(db, "connection", fake_connection)
    monkeypatch.setattr(payments_client, "charge", lambda delay=0: None)
    monkeypatch.setattr(db, "initialize", lambda: None)
    monkeypatch.setattr(db, "close", lambda: None)
    monkeypatch.setattr(db, "pool", None)
    with TestClient(app) as client:
        assert client.get("/health").json() == {"status": "ok"}
        orders = client.get("/orders")
        assert orders.status_code == 200
        assert orders.json()[0]["item"] == "tea"
        checkout = client.post("/checkout", json={"item": "coffee", "quantity": 1})
        assert checkout.status_code == 200
        assert checkout.json()["item"] == "coffee"

        bad = client.post("/admin/fault", json={"name": "bad_deploy", "active": True})
        assert bad.status_code == 200
        assert bad.json()["version"] == "v1.1.0"
        failed = client.post("/checkout", json={"item": "coffee", "quantity": 1})
        assert failed.status_code == 500
        assert client.get("/admin/faults").json()["faults"]["bad_deploy"] is True
        assert client.post("/admin/fault", json={"name": "bad_deploy", "active": False}).json()["version"] == "v1.0.0"

    assert any("pg_sleep" in query for query, _ in conn.sql)
    faults.reset_state()
