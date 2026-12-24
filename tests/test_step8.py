import json
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from unittest.mock import Mock

import httpx
from fastapi.testclient import TestClient

from evaluation import run_eval
from investigator.agent import TOOL_DECLARATIONS, investigate
from investigator.report import Report
from investigator.tools import InvestigationTools
from investigator.verifier import verify
from target_service import db, faults, payments, payments_client
from target_service.main import app

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc)
START = NOW - timedelta(minutes=3)


def deploy(seconds_ago, version, action):
    ts = (NOW - timedelta(seconds=seconds_ago)).isoformat()
    return json.dumps({"ts": ts, "service": "orders", "version": version, "action": action})


def test_deploys_before_the_window_give_only_the_version(tmp_path):
    (tmp_path / "deploys.jsonl").write_text("\n".join([
        deploy(600, "v1.1.0", "deploy"), deploy(500, "v1.0.0", "rollback"), "broken",
        deploy(45, "v1.1.0", "deploy"), deploy(-60, "v1.0.0", "rollback"),
    ]) + "\n", encoding="utf-8")
    tools = InvestigationTools(log_dir=str(tmp_path))
    tools.window = (START, NOW)
    result = tools.recent_deploys(NOW - timedelta(hours=1), NOW + timedelta(hours=1))
    assert result["version_at_start"] == "v1.0.0"
    assert [(d["version"], d["action"]) for d in result["deploys"]] == [("v1.1.0", "deploy")]


def test_new_evidence_is_verified_and_shown(tmp_path):
    tools = InvestigationTools(log_dir=str(tmp_path))
    assert "not found" in tools.recent_deploys(START, NOW)["error"]
    assert {d["depends_on"] for d in tools.service_deps()["dependencies"]} == {"orders-db", "payments"}
    report = Report(alert="a", status="completed", causes=[{
        "rank": 1, "category": "dependency_timeout", "title": "t",
        "claims": [{"text": "x", "evidence_ids": ["E2"]}, {"text": "y", "evidence_ids": ["E1"]}]}])
    assert [c.status.value for c in verify(report, tools.store).causes[0].claims] == ["supported", "rejected"]
    assert "orders-db" in run_eval.describe_evidence(tools.store)


def test_agent_can_call_the_new_tools(tmp_path):
    (tmp_path / "deploys.jsonl").write_text(deploy(45, "v1.0.0", "deploy") + "\n", encoding="utf-8")
    tools = InvestigationTools(log_dir=str(tmp_path))
    calls = {"role": "model", "parts": [
        {"functionCall": {"name": "service_deps"}},
        {"functionCall": {"name": "recent_deploys", "args": {"start": START.isoformat(), "end": NOW.isoformat()}}},
    ]}
    turns = [calls, {"parts": [{"text": '{"causes": []}'}]}]
    result = investigate("a", tools, 3, generate=lambda *args: turns.pop(0), now=NOW)
    assert result.failure_reason is None
    assert [r.tool for r in tools.store.all()] == ["service_deps", "recent_deploys"]
    assert not any(r.error for r in tools.store.all())
    assert [t["name"] for t in TOOL_DECLARATIONS][-2:] == ["recent_deploys", "service_deps"]


def test_every_histogram_bucket_is_shown_in_order():
    les = ["+Inf", "0.05", "0.1", "0.25", "0.5", "1.0", "10.0", "2.0", "3.0", "5.0"]
    series = [{"metric": {"path": path, "le": le}, "values": [[START.timestamp() + i * 5, "1"] for i in range(30)]}
              for path in ("/orders", "/checkout") for le in les]

    def respond(request):
        return httpx.Response(200, json={"status": "success", "data": {"result": series}})

    tools = InvestigationTools(prometheus_url="http://prom", transport=httpx.MockTransport(respond))
    result = tools.query_metrics("http_request_duration_seconds_bucket", START, NOW)
    assert len(result["series"]) == 20 and not result["series_cut"]
    assert [s["labels"]["le"] for s in result["series"][:10]] == [
        "0.05", "0.1", "0.25", "0.5", "1.0", "2.0", "3.0", "5.0", "10.0", "+Inf"]
    assert all(len(s["points"]) == 5 for s in result["series"])


def test_slow_payments_make_checkout_time_out(tmp_path, monkeypatch):
    monkeypatch.setenv("LOG_DIR", str(tmp_path))
    faults.reset_state()
    conn = Mock()
    conn.execute.return_value.fetchone.return_value = (1, "tea", 1, "now")

    @contextmanager
    def fake_connection():
        yield conn

    def charge(delay=0):
        if delay > payments_client.TIMEOUT_SECONDS:
            raise httpx.ReadTimeout("slow")

    monkeypatch.setattr(db, "connection", fake_connection)
    monkeypatch.setattr(db, "initialize", lambda: None)
    monkeypatch.setattr(db, "close", lambda: None)
    monkeypatch.setattr(db, "pool", None)
    monkeypatch.setattr(payments_client, "charge", charge)
    order = {"item": "tea", "quantity": 1}
    with TestClient(app) as client:
        assert client.post("/checkout", json=order).status_code == 200
        client.post("/admin/fault", json={"name": "dependency_timeout", "active": True})
        conn.reset_mock()
        assert client.post("/checkout", json=order).status_code == 504
        assert not conn.execute.called
    faults.reset_state()


def test_payments_service_answers():
    with TestClient(payments.app) as client:
        assert client.post("/pay", json={}).json() == {"status": "paid"}
