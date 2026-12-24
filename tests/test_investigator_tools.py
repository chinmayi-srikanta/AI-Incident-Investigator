import json
from datetime import datetime, timedelta, timezone

import httpx
import pytest

from investigator.tools import InvestigationTools

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc)
START = NOW - timedelta(minutes=10)


def prometheus(series=None, handler=None):
    def respond(request):
        return httpx.Response(200, json={"status": "success", "data": {"resultType": "matrix", "result": series}})
    return InvestigationTools(prometheus_url="http://prom", transport=httpx.MockTransport(handler or respond))


def write_log(tmp_path, lines):
    (tmp_path / "service.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return InvestigationTools(log_dir=str(tmp_path))


def entry(seconds_ago=60, level="INFO", request_id="r1", **extra):
    ts = (NOW - timedelta(seconds=seconds_ago)).isoformat()
    return json.dumps({"ts": ts, "level": level, "request_id": request_id, "message": "m", **extra})


def test_ids_are_sequential_and_empty_results_are_saved():
    tools = prometheus(series=[])
    first = tools.query_metrics("up", START, NOW)
    second = tools.query_metrics("up", START.isoformat(), NOW.isoformat())
    assert [first["evidence_id"], second["evidence_id"]] == ["E1", "E2"]
    assert first["series"] == []
    assert tools.store.get("E1").input["promql"] == "up"
    assert tools.store.get("E1").error is None


def test_recorded_evidence_cannot_be_changed_by_caller():
    tools = prometheus(series=[])
    tools.query_metrics("up", START, NOW)
    tools.store.get("E1").result["status"] = "changed"
    assert tools.store.get("E1").result["status"] == "success"


@pytest.mark.parametrize("start,end", [
    (NOW - timedelta(minutes=61), NOW),
    (NOW, NOW),
    (datetime(2026, 1, 1, 11, 0), NOW),
    ("yesterday", NOW),
])
def test_bad_time_ranges_are_errors_with_ids(start, end):
    tools = prometheus(series=[])
    result = tools.query_metrics("up", start, end)
    assert result["evidence_id"] == "E1"
    assert tools.store.get("E1").error == result["error"]


def test_downsampling_keeps_spike_in_max():
    values = [[i, "1"] for i in range(121)]
    values[7] = [7, "99"]
    result = prometheus(series=[{"metric": {"a": "b"}, "values": values}]).query_metrics("x", START, NOW)
    series = result["series"][0]
    assert len(series["points"]) == 20
    assert series["points"][0][0] == 0 and series["points"][-1][0] == 120
    assert series["max"] == 99


def test_series_cap_and_non_finite_values():
    series = [{"metric": {"n": str(i)}, "values": [[1, "NaN"], [2, "+Inf"]]} for i in range(12)]
    result = prometheus(series=series).query_metrics("x", START, NOW)
    assert len(result["series"]) == 10 and result["total_series"] == 12 and result["series_cut"]
    assert result["series"][0]["max"] is None
    json.dumps(result, allow_nan=False)


def test_timeout_and_prometheus_errors_are_recorded():
    def timeout(request):
        raise httpx.ReadTimeout("too slow", request=request)

    def bad_query(request):
        return httpx.Response(400, json={"status": "error", "error": "parse error"})

    assert "ReadTimeout" in prometheus(handler=timeout).query_metrics("x", START, NOW)["error"]
    tools = prometheus(handler=bad_query)
    assert "parse error" in tools.query_metrics("x{", START, NOW)["error"]
    assert tools.store.get("E1").result["error"] == "parse error"


def test_log_filters_and_line_numbers(tmp_path):
    tools = write_log(tmp_path, [
        entry(level="INFO", request_id="a"),
        entry(level="ERROR", request_id="b", error="column 'inventory_reserved' does not exist"),
        entry(seconds_ago=3600, level="ERROR", request_id="c"),
    ])
    assert [x["line"] for x in tools.search_logs(START, NOW, level="error")["lines"]] == [2]
    assert [x["line"] for x in tools.search_logs(START, NOW, text="INVENTORY")["lines"]] == [2]
    assert [x["line"] for x in tools.search_logs(START, NOW, request_id="a")["lines"]] == [1]


def test_log_cap_returns_newest_and_record_keeps_all(tmp_path):
    tools = write_log(tmp_path, [entry(seconds_ago=200 - i) for i in range(60)])
    result = tools.search_logs(START, NOW)
    assert result["total_matches"] == 60
    assert [x["line"] for x in result["lines"]] == list(range(11, 61))
    assert len(tools.store.get("E1").result["matches"]) == 60


def test_malformed_lines_are_counted(tmp_path):
    tools = write_log(tmp_path, ["not json", "[1]", '{"level":"INFO"}', entry(), '{"ts":"2026-'])
    result = tools.search_logs(START, NOW)
    assert result["total_matches"] == 1 and result["skipped_lines"] == 4


def test_missing_log_file_is_an_error(tmp_path):
    tools = InvestigationTools(log_dir=str(tmp_path))
    result = tools.search_logs(START, NOW)
    assert "not found" in result["error"]
    assert tools.store.get(result["evidence_id"]).error == result["error"]


def test_first_and_last_seen_are_utc_times():
    series = [{"metric": {}, "values": [[0, "NaN"], [5, "1"]]}, {"metric": {}, "values": []}]
    result = prometheus(series=series).query_metrics("x", START, NOW)["series"]
    assert result[0]["first_seen"] == "1970-01-01T00:00:00+00:00"
    assert result[0]["last_seen"] == "1970-01-01T00:00:05+00:00"
    assert result[1]["first_seen"] is None and result[1]["last_seen"] is None


def test_queries_are_cut_to_the_window(tmp_path):
    tools = write_log(tmp_path, [entry(seconds_ago=500), entry(seconds_ago=60)])
    tools.window = (NOW - timedelta(minutes=3), NOW)
    result = tools.search_logs(START, NOW)
    assert [x["line"] for x in result["lines"]] == [2]
    assert tools.store.get("E1").input["used_start"] == tools.window[0].isoformat()
    outside = tools.search_logs(START, NOW - timedelta(minutes=5))
    assert "outside the investigation window" in outside["error"]
