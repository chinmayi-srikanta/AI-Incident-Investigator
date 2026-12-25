import json

import httpx
import pytest

from investigator import incidents, run
from investigator.agent import Investigation
from investigator.report import Report


def report(status="completed", claim_status="supported", text="checkout fails"):
    causes = [{"rank": 1, "category": "bad_deploy", "title": "Bad deploy",
               "claims": [{"text": text, "evidence_ids": ["E1"], "status": claim_status}]}]
    return Report(alert="Checkout  errors", status=status, causes=causes)


class FakePlatform:
    """Behaves like the real routes: same key returns the same incident."""

    def __init__(self):
        self.incidents, self.notes, self.fail_notes = {}, [], False

    def __call__(self, request):
        path = request.url.path
        body = json.loads(request.content) if request.content else {}
        if path == "/api/auth/login":
            return httpx.Response(200, json={"token": "t"})
        assert request.headers["authorization"] == "Bearer t"
        if path == "/api/incidents":
            key = request.headers["idempotency-key"]
            if key not in self.incidents:
                self.incidents[key] = body
                return httpx.Response(201, json={"id": 1})
            if self.incidents[key] != body:
                return httpx.Response(409, json={"message": "Idempotency-Key has already been used"})
            return httpx.Response(200, json={"id": 1})
        if path.endswith("/notes"):
            if self.fail_notes:
                return httpx.Response(500, json={"error": {"message": "boom"}})
            self.notes.append(body["note"])
            return httpx.Response(201, json={})
        return httpx.Response(200, json={"timeline": [{"action": "NOTE", "details": n} for n in self.notes]})


@pytest.fixture(autouse=True)
def settings(monkeypatch):
    monkeypatch.setattr(incidents.config, "ORM_EMAIL", "bot@example.com")
    monkeypatch.setattr(incidents.config, "ORM_PASSWORD", "secret-password")


def create(platform, alert_id="A-1", severity="HIGH"):
    return incidents.create_incident(report(), alert_id, severity, httpx.MockTransport(platform))


def test_same_alert_gives_one_incident_and_one_note():
    platform = FakePlatform()
    assert create(platform) == {"id": 1, "created": True, "note_added": True}
    assert create(platform) == {"id": 1, "created": False, "note_added": False}
    assert len(platform.notes) == 1 and platform.notes[0].startswith(incidents.marker("A-1"))
    body = platform.incidents["alert:A-1"]
    assert body == {"title": "[AI-generated, needs human review] Checkout errors", "severity": "HIGH"}
    with pytest.raises(incidents.PlatformError, match="409"):
        create(platform, severity="LOW")


def test_missing_note_is_added_on_the_next_run():
    platform = FakePlatform()
    platform.fail_notes = True
    with pytest.raises(incidents.PlatformError, match="500: boom"):
        create(platform)
    platform.fail_notes = False
    assert create(platform) == {"id": 1, "created": False, "note_added": True}


def test_errors_never_show_the_password():
    def down(request):
        raise httpx.ConnectError("secret-password", request=request)

    for platform in (down, lambda request: httpx.Response(401, json={"message": "Invalid credentials"})):
        with pytest.raises(incidents.PlatformError) as exc:
            create(platform)
        assert "secret-password" not in str(exc.value)


def test_note_and_title_fit_the_platform():
    long = report(text="\U0001F600" * 3000)
    assert len(incidents.note_for(long, "A-1").encode("utf-16-le")) <= 4000
    assert len(incidents.title_for("x" * 500)) == 200


def test_which_reports_become_incidents():
    assert incidents.skip_reason(report()) is None
    assert "did not complete" in incidents.skip_reason(Report(alert="a", status="failed"))
    assert "no cause" in incidents.skip_reason(Report(alert="a", status="completed"))
    assert "verifier" in incidents.skip_reason(report(claim_status="rejected"))


def test_run_saves_first_even_when_platform_is_down(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def fake_investigate(alert, tools, minutes):
        tools.store.add("search_logs", {}, {"matches": [{"line": 1}]})
        return Investigation(report(claim_status=None))

    def down(*args, **kwargs):
        assert list(tmp_path.glob("reports/*/evidence.json"))
        raise incidents.PlatformError("cannot reach the incident platform")

    monkeypatch.setattr(run, "investigate", fake_investigate)
    monkeypatch.setattr(incidents, "create_incident", down)
    with pytest.raises(SystemExit, match="same --alert-id"):
        run.main(["a", "--create-incident", "--alert-id", "A-1"])
    assert "Saved to reports/" in capsys.readouterr().out


def test_run_needs_an_alert_id():
    with pytest.raises(SystemExit):
        run.main(["a", "--create-incident"])
