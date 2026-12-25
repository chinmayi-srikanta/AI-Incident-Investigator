"""Read-only investigation tools. Every call is saved as evidence."""
from __future__ import annotations

import json
import math
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

import httpx

import config

from .evidence import EvidenceStore

MAX_RANGE = timedelta(hours=1)
STEP_SECONDS = 5  # same as the scrape interval in prometheus.yml
MAX_POINTS = 20
MAX_SERIES = 10
# Histograms need every bucket: more series, but fewer points each.
MAX_BUCKET_SERIES = 40
BUCKET_POINTS = 5
MAX_LINES = 50
SLOW_REQUEST_MS = 1000
TIMEOUT_SECONDS = 5.0
MAX_LOOKBACK_SECONDS = 60  # longest [..] range allowed in a query
# How far before the window to read a counter's starting value (never shown).
BASELINE_LOOKBACK = timedelta(minutes=5)

COUNTER_NAMES = (
    "http_requests_total",
    "http_request_duration_seconds_bucket",
    "http_request_duration_seconds_sum",
    "http_request_duration_seconds_count",
)

METRIC_NAMES = (
    "http_requests_total",
    "http_request_duration_seconds_bucket",
    "http_request_duration_seconds_sum",
    "http_request_duration_seconds_count",
    "app_version_info",
    "db_pool_connections_in_use",
    "db_pool_connections_available",
    "db_pool_requests_waiting",
    "up",
)

QUERY_METRICS_DESCRIPTION = (
    "Run a PromQL range query over at most 1 hour. Times are ISO 8601 with a timezone. "
    "Available metrics: " + ", ".join(METRIC_NAMES) + "."
    " Labels: http_requests_total has path and status; the duration histogram has path "
    "(buckets also le); app_version_info has version. path values look like /checkout "
    "and /orders. There is no handler label."
    " Counters (names ending _total, _bucket, _sum, _count): query the plain selector, for"
    " example http_requests_total{path=\"/orders\"}, to get the increase since the window"
    " start, or use rate(), increase() or irate(). Ranges may be at most 1m."
    " offset, @ and subqueries are not allowed."
)
SEARCH_LOGS_DESCRIPTION = (
    "Search the orders service log by time window (ISO 8601 with a timezone), "
    "level, text or request ID. Returns the newest 50 matches. It also returns "
    "latency_by_path: requests, requests over 1 second and the slowest one for each path, "
    "over every line in the window whatever the filters. Cite its own evidence_id for those numbers."
)


SERVICE_DEPENDENCIES = (
    {"service": "orders", "depends_on": "orders-db", "type": "PostgreSQL database",
     "used_by": ["GET /orders", "POST /checkout"]},
    {"service": "orders", "depends_on": "payments", "type": "HTTP service",
     "used_by": ["POST /checkout"], "timeout_seconds": 2},
)
RECENT_DEPLOYS_DESCRIPTION = (
    "Show the orders version running at the start of a time window and every deploy or "
    "rollback inside it (ISO 8601 with a timezone)."
)
SERVICE_DEPS_DESCRIPTION = "List what the orders service depends on. It does not report their health."


def _parse_time(value: datetime | str, name: str) -> datetime:
    if isinstance(value, str):
        value = datetime.fromisoformat(value)
    if not isinstance(value, datetime) or value.utcoffset() is None:
        raise ValueError(f"{name} must be a time with a timezone")
    return value


def _parse_window(start, end) -> tuple[datetime, datetime]:
    start, end = _parse_time(start, "start"), _parse_time(end, "end")
    if end <= start:
        raise ValueError("end must be after start")
    return start, end


def _text(value) -> str:
    return value.isoformat() if isinstance(value, datetime) else value


def _iso(timestamp: float) -> str:
    return datetime.fromtimestamp(timestamp, timezone.utc).isoformat()


# Strings and comments, matched together so a quote inside a comment is not a string.
_QUOTED = re.compile(r""""(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`[^`]*`|#[^\n]*""")
_RANGE = re.compile(r"\[([^\[\]]*)\]")
_DURATION_PART = re.compile(r"(\d+)(ms|s|m|h|d|w|y)")
_UNIT_SECONDS = {"ms": 0.001, "s": 1, "m": 60, "h": 3600, "d": 86400, "w": 604800, "y": 31536000}
_COUNTER = re.compile(r"\b(?:" + "|".join(COUNTER_NAMES) + r")\b")


def _check_promql(promql: str) -> bool:
    """Refuse queries that reach outside the window or show running totals.

    Returns True for a plain counter selector, whose values must become increases.
    """
    code = _QUOTED.sub(lambda m: " " if m.group().startswith("#") else '""', promql)
    if "@" in code or re.search(r"\boffset\b", code, re.IGNORECASE):
        raise ValueError("offset and @ are not allowed")

    for content in _RANGE.findall(code):
        content = content.strip()
        if not re.fullmatch(f"(?:{_DURATION_PART.pattern})+", content):
            raise ValueError("ranges must be a simple duration such as [1m]; subqueries are not allowed")
        seconds = sum(int(n) * _UNIT_SECONDS[unit] for n, unit in _DURATION_PART.findall(content))
        if seconds > MAX_LOOKBACK_SECONDS:
            raise ValueError("ranges longer than 1m are not allowed")
    if code.count("[") != len(_RANGE.findall(code)):
        raise ValueError("ranges must be a simple duration such as [1m]")

    # A selector without a known name, like {__name__="..."}, could hide a counter.
    for brace in re.finditer(r"\{", code):
        name = re.search(r"([A-Za-z_:][A-Za-z0-9_:]*)\s*$", code[:brace.start()])
        if not name or name.group(1) not in METRIC_NAMES:
            raise ValueError("put one of the available metric names before {")

    if re.fullmatch(rf"\s*(?:{_COUNTER.pattern})\s*(?:\{{[^{{}}]*\}})?\s*", code):
        return True
    for match in _COUNTER.finditer(code):
        wrapped = (re.search(r"\b(?:rate|increase|irate)\s*\(\s*$", code[:match.start()])
                   and re.match(r"\s*(?:\{[^{}]*\})?\s*\[", code[match.end():]))
        if not wrapped:
            raise ValueError(
                f"{match.group()} is a counter: query the plain selector for its increase, "
                "or use rate(), increase() or irate() with [1m]")
    return False


def _to_increase(series: list, begin: float) -> list:
    """Turn counter totals into the increase since the window start.

    Samples up to the window start only give the starting value. A series with no
    earlier sample is new, so it counts from zero. A drop means a restart.
    """
    converted = []
    for item in series:
        previous, total, values = 0.0, 0.0, []
        for ts, raw in item["values"]:
            value = float(raw)
            if not math.isfinite(value):
                continue
            if ts <= begin + 0.5:
                previous = value
                if ts >= begin - 0.5:
                    values.append([ts, "0"])
                continue
            total += value - previous if value >= previous else value
            previous = value
            values.append([ts, str(round(total, 6))])
        if values:
            converted.append({**item, "values": values})
    return converted


def latency_by_path(entries) -> dict:
    """Count all and slow requests per path, from (path, duration_ms) pairs."""
    paths: dict = {}
    for path, duration in entries:
        item = paths.setdefault(path, {"requests": 0, "over_1s": 0, "max_ms": 0})
        item["requests"] += 1
        item["over_1s"] += duration > SLOW_REQUEST_MS
        item["max_ms"] = max(item["max_ms"], duration)
    return paths


def _bucket_order(item: dict) -> tuple:
    labels = item["metric"]
    return sorted((k, v) for k, v in labels.items() if k != "le"), float(labels["le"])


def _summarise(series: dict, max_points: int = MAX_POINTS) -> dict:
    samples = []
    for ts, raw in series["values"]:
        value = float(raw)
        samples.append((ts, value if math.isfinite(value) else None))
    finite = [value for _, value in samples if value is not None]

    if len(samples) <= max_points:
        points = samples
    else:
        # Evenly spaced, always keeping the first and last sample.
        step = (len(samples) - 1) / (max_points - 1)
        points = [samples[round(i * step)] for i in range(max_points)]

    return {
        "labels": series["metric"],
        "samples": len(samples),
        "non_finite_samples": len(samples) - len(finite),
        "first_seen": _iso(samples[0][0]) if samples else None,
        "last_seen": _iso(samples[-1][0]) if samples else None,
        "first": finite[0] if finite else None,
        "last": finite[-1] if finite else None,
        "min": min(finite) if finite else None,
        "max": max(finite) if finite else None,
        "avg": sum(finite) / len(finite) if finite else None,
        "points": [list(point) for point in points],
    }


class InvestigationTools:
    def __init__(self, store: EvidenceStore | None = None, *, prometheus_url: str | None = None,
                 log_dir: str | None = None, transport: httpx.BaseTransport | None = None) -> None:
        self.store = store if store is not None else EvidenceStore()
        self.prometheus_url = (prometheus_url or config.PROMETHEUS_URL).rstrip("/")
        self.log_path = Path(log_dir or config.LOG_DIR) / "service.log"
        self.deploys_path = self.log_path.with_name("deploys.jsonl")
        self._transport = transport
        self.window: tuple[datetime, datetime] | None = None  # queries cannot leave it
        self._latency_ids: dict = {}  # one summary record per time window

    def _failed(self, tool: str, input: dict, error: str, raw=None) -> dict:
        return {"evidence_id": self.store.add(tool, input, raw, error), "error": error}

    def _limit(self, begin: datetime, finish: datetime, input: dict) -> tuple[datetime, datetime]:
        """Cut a requested range down to the investigation window."""
        if self.window is None:
            return begin, finish
        low, high = max(begin, self.window[0]), min(finish, self.window[1])
        if high <= low:
            raise ValueError("time range is outside the investigation window")
        if (low, high) != (begin, finish):
            input.update(used_start=low.isoformat(), used_end=high.isoformat())
        return low, high

    def query_metrics(self, promql: str, start, end) -> dict:
        input = {"promql": promql, "start": _text(start), "end": _text(end)}
        raw = None
        try:
            begin, finish = self._limit(*_parse_window(start, end), input)
            if finish - begin > MAX_RANGE:
                raise ValueError("time range is longer than 1 hour")
            counter = _check_promql(promql)
            fetch_from = begin - BASELINE_LOOKBACK if counter else begin
            with httpx.Client(timeout=TIMEOUT_SECONDS, transport=self._transport) as client:
                response = client.get(f"{self.prometheus_url}/api/v1/query_range", params={
                    "query": promql, "start": fetch_from.timestamp(), "end": finish.timestamp(),
                    "step": STEP_SECONDS,
                })
            try:
                raw = response.json()
            except ValueError:
                raw = response.text
                raise ValueError(f"Prometheus returned HTTP {response.status_code}, not JSON")
            if response.status_code != 200 or raw.get("status") != "success":
                raise ValueError(f"Prometheus error: {raw.get('error', response.status_code)}")
            series = raw["data"]["result"]
            if counter:
                # Save what the model sees, so reports never show the running totals.
                series = raw["data"]["result"] = _to_increase(series, begin.timestamp())
                input["value_is"] = "increase since the window start"
            limit, points = MAX_SERIES, MAX_POINTS
            if series and all("le" in item["metric"] for item in series):
                limit, points = MAX_BUCKET_SERIES, BUCKET_POINTS
                series.sort(key=_bucket_order)
            summary = [_summarise(item, points) for item in series[:limit]]
        except Exception as exc:
            return self._failed("query_metrics", input, f"{type(exc).__name__}: {exc}", raw)
        return {
            "evidence_id": self.store.add("query_metrics", input, raw),
            "series": summary,
            "total_series": len(series),
            "series_cut": len(series) > limit,
            **({"value_is": input["value_is"]} if counter else {}),
        }

    def search_logs(self, start, end, level: str | None = None, text: str | None = None,
                    request_id: str | None = None) -> dict:
        input = {"start": _text(start), "end": _text(end), "level": level, "text": text,
                 "request_id": request_id}
        try:
            begin, finish = self._limit(*_parse_window(start, end), input)
            matches, skipped, durations = [], 0, []
            with self.log_path.open(encoding="utf-8", errors="replace") as stream:
                for number, line in enumerate(stream, start=1):
                    try:
                        entry = json.loads(line)
                        ts = _parse_time(entry["ts"], "ts")
                    except (ValueError, KeyError, TypeError):
                        skipped += 1
                        continue
                    if not begin <= ts <= finish:
                        continue
                    # Counted before the filters, so an ERROR search still shows slowness.
                    if isinstance(entry.get("duration_ms"), (int, float)):
                        durations.append((str(entry.get("path")), entry["duration_ms"]))
                    if level and str(entry.get("level", "")).upper() != level.upper():
                        continue
                    if text and text.lower() not in line.lower():
                        continue
                    if request_id and entry.get("request_id") != request_id:
                        continue
                    matches.append({**entry, "line": number})
        except FileNotFoundError:
            return self._failed("search_logs", input, "log file not found: service.log")
        except Exception as exc:
            return self._failed("search_logs", input, f"{type(exc).__name__}: {exc}")
        raw = {"matches": matches, "skipped_lines": skipped}
        result = {
            "evidence_id": self.store.add("search_logs", input, raw),
            "lines": matches[-MAX_LINES:],
            "total_matches": len(matches),
            "skipped_lines": skipped,
        }
        if durations:
            result["latency_by_path"] = self._latency_record(begin, finish, durations)
        return result

    def _latency_record(self, begin: datetime, finish: datetime, durations: list) -> dict:
        """Saved apart from the search, so an empty search stays empty evidence."""
        window = {"start": begin.isoformat(), "end": finish.isoformat()}
        paths = latency_by_path(durations)
        key = (begin, finish, json.dumps(paths, sort_keys=True))
        if key not in self._latency_ids:
            self._latency_ids[key] = self.store.add("latency_summary", window, {"latency_by_path": paths})
        return {"evidence_id": self._latency_ids[key], "paths": paths}

    def recent_deploys(self, start, end) -> dict:
        input = {"start": _text(start), "end": _text(end)}
        try:
            begin, finish = self._limit(*_parse_window(start, end), input)
            earlier, inside = [], []
            with self.deploys_path.open(encoding="utf-8", errors="replace") as stream:
                for line in stream:
                    try:
                        entry = json.loads(line)
                        ts = _parse_time(entry["ts"], "ts")
                        record = {key: entry[key] for key in ("ts", "version", "action")}
                    except (ValueError, KeyError, TypeError):
                        continue
                    if ts <= begin:
                        earlier.append((ts, record["version"]))
                    elif ts <= finish:
                        inside.append(record)
        except FileNotFoundError:
            return self._failed("recent_deploys", input, "deploy file not found: deploys.jsonl")
        except Exception as exc:
            return self._failed("recent_deploys", input, f"{type(exc).__name__}: {exc}")
        # Only the version is kept from before the window, not what led to it.
        raw = {"version_at_start": max(earlier)[1] if earlier else None, "deploys": inside[-MAX_LINES:]}
        return {"evidence_id": self.store.add("recent_deploys", input, raw), **raw}

    def service_deps(self) -> dict:
        raw = {"dependencies": [dict(item) for item in SERVICE_DEPENDENCIES]}
        return {"evidence_id": self.store.add("service_deps", {}, raw), **raw}
