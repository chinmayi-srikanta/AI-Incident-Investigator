import json
from datetime import datetime, timedelta, timezone

import pytest

from evaluation import run_eval
from evaluation.baseline import run_baseline, summarise_logs
from investigator.agent import Investigation
from investigator.evidence import EvidenceStore
from investigator.report import Report
from investigator.tools import InvestigationTools

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc)


def investigation(*categories, status="completed"):
    causes = [{"rank": i, "category": c, "title": "t", "claims": [{"text": "x"}]}
              for i, c in enumerate(categories, start=1)]
    return Investigation(Report(alert="a", status=status, causes=causes))


@pytest.mark.parametrize("scenario,result,top,anywhere", [
    ("slow_query", investigation("slow_query"), True, True),
    ("slow_query", investigation("other", "slow_query"), False, True),
    ("slow_query", investigation(), False, False),
    ("healthy", investigation(), True, True),
    ("healthy", investigation("other"), False, False),
    ("healthy", investigation(status="failed"), False, False),
])
def test_score(scenario, result, top, anywhere):
    row = run_eval.score(scenario, result, EvidenceStore())
    assert (row["top_correct"], row["any_correct"]) == (top, anywhere)
    assert row["rejected"] == row["claims"]


def test_log_summary():
    summary = summarise_logs([
        {"level": "ERROR", "version": "v1", "message": "m", "error": "boom"},
        {"level": "INFO", "version": "v1", "path": "/orders", "status": 200, "duration_ms": 10},
    ])
    assert summary["top_errors"] == {"m: boom": 1}
    assert summary["requests_by_path_and_status"] == {"/orders 200": 1}
    assert summary["duration_ms_by_path"]["/orders"] == {"avg": 10.0, "max": 10, "requests": 1, "over_1s": 0}


def test_baseline_uses_no_tools_and_cites_the_summary(tmp_path):
    line = {"ts": NOW.isoformat(), "level": "ERROR", "message": "m", "error": "boom"}
    (tmp_path / "service.log").write_text(json.dumps(line) + "\n", encoding="utf-8")
    tools = InvestigationTools(log_dir=str(tmp_path))
    answer = {"causes": [{"rank": 1, "category": "other", "title": "t",
                          "claims": [{"text": "x", "evidence_ids": ["E1"]}]}]}
    seen = []

    def fake(system, contents, declarations, allow_tools):
        seen.append((declarations, allow_tools, contents[0]["parts"][0]["text"]))
        return {"parts": [{"text": json.dumps(answer)}]}

    result = run_baseline("a", tools, NOW - timedelta(minutes=3), NOW, generate=fake)
    assert seen[0][0] == [] and seen[0][1] is False and "boom" in seen[0][2]
    assert run_eval.score("bad_deploy", result, tools.store)["rejected"] == 0


def test_scenario_injects_and_always_clears(monkeypatch):
    switched = []
    monkeypatch.setattr(run_eval, "set_fault", lambda name, active: switched.append((name, active)))
    monkeypatch.setattr(run_eval.time, "sleep", lambda seconds: None)

    def boom(*args, **kwargs):
        raise RuntimeError("stop")

    monkeypatch.setattr(run_eval, "investigate", boom)
    with pytest.raises(RuntimeError):
        run_eval.run_scenario("bad_deploy")
    assert ("bad_deploy", True) in switched
    assert switched[-len(run_eval.FAULTS):] == [(name, False) for name in run_eval.FAULTS]


def test_summary_table():
    row = {"investigator": "agent", "top_correct": True, "any_correct": True,
           "rejected": 1, "claims": 2, "status": "completed"}
    assert "| agent | 1 | 1 | 1 | 1 of 2 | 0 |" in run_eval.summarise([row])


def test_report_includes_what_was_looked_at():
    store = EvidenceStore()
    store.add("query_metrics", {"promql": "up"}, {"data": {"result": [{"metric": {}, "values": [[1, "2"]]}]}})
    store.add("search_logs", {}, {"matches": [{"line": 7}]})
    store.add("query_metrics", {}, None, "ReadTimeout: slow")
    text = run_eval.score("healthy", investigation(), store)["report"]
    assert "min 2, max 2, last 2" in text and '"line": 7' in text and "ReadTimeout" in text
