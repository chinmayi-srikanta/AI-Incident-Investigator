from fastapi.testclient import TestClient

from target_service import db, faults, metrics
from target_service.main import app


def test_metrics_http_counter_and_version_without_database(tmp_path, monkeypatch):
    monkeypatch.setenv("LOG_DIR", str(tmp_path))
    faults.reset_state()
    monkeypatch.setattr(db, "initialize", lambda: None)
    monkeypatch.setattr(db, "close", lambda: None)

    with TestClient(app) as client:
        initial = client.get("/metrics")
        assert initial.status_code == 200
        assert "http_requests_total" in initial.text
        assert "http_request_duration_seconds" in initial.text
        assert "app_version_info{version=\"v1.0.0\"} 1.0" in initial.text
        assert "db_pool_connections_in_use" in initial.text

        before = metrics.http_requests_total.labels(path="/health", status="200")._value.get()
        assert client.get("/health").status_code == 200
        after = metrics.http_requests_total.labels(path="/health", status="200")._value.get()
        assert after == before + 1

        assert client.post("/admin/fault", json={"name": "bad_deploy", "active": True}).status_code == 200
        deployed = client.get("/metrics").text
        assert "app_version_info{version=\"v1.1.0\"} 1.0" in deployed
        assert "app_version_info{version=\"v1.0.0\"}" not in deployed

        assert client.post("/admin/fault", json={"name": "bad_deploy", "active": False}).status_code == 200
        rolled_back = client.get("/metrics").text
        assert "app_version_info{version=\"v1.0.0\"} 1.0" in rolled_back
        assert "app_version_info{version=\"v1.1.0\"}" not in rolled_back

        metrics_before = metrics.http_requests_total.labels(path="other", status="404")._value.get()
        assert client.get("/unknown").status_code == 404
        assert metrics.http_requests_total.labels(path="other", status="404")._value.get() == metrics_before + 1

        metric_count = sum(value._value.get() for (name, _), value in metrics.http_requests_total._metrics.items())
        client.get("/metrics")
        assert sum(value._value.get() for (name, _), value in metrics.http_requests_total._metrics.items()) == metric_count

    faults.reset_state()


def test_admin_calls_are_not_logged(tmp_path, monkeypatch):
    monkeypatch.setenv("LOG_DIR", str(tmp_path))
    monkeypatch.setattr(db, "initialize", lambda: None)
    monkeypatch.setattr(db, "close", lambda: None)
    logged = []
    monkeypatch.setattr("target_service.main.logger.info", lambda *a, **k: logged.append(k["extra"]["path"]))
    with TestClient(app) as client:
        client.get("/admin/faults")
        client.get("/health")
    assert logged == ["/health"]
