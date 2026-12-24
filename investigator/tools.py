"""Read-only investigation tools. Every call is saved as evidence."""
from __future__ import annotations

import json
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

import httpx

import config

from .evidence import EvidenceStore

MAX_RANGE = timedelta(hours=1)
STEP_SECONDS = 5  # same as the scrape interval in prometheus.yml
MAX_POINTS = 20
MAX_SERIES = 10
MAX_LINES = 50
TIMEOUT_SECONDS = 5.0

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
)
SEARCH_LOGS_DESCRIPTION = (
    "Search the orders service log by time window (ISO 8601 with a timezone), "
    "level, text or request ID. Returns the newest 50 matches."
)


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


def _summarise(series: dict) -> dict:
    samples = []
    for ts, raw in series["values"]:
        value = float(raw)
        samples.append((ts, value if math.isfinite(value) else None))
    finite = [value for _, value in samples if value is not None]

    if len(samples) <= MAX_POINTS:
        points = samples
    else:
        # Evenly spaced, always keeping the first and last sample.
        step = (len(samples) - 1) / (MAX_POINTS - 1)
        points = [samples[round(i * step)] for i in range(MAX_POINTS)]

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
        self._transport = transport
        self.window: tuple[datetime, datetime] | None = None  # queries cannot leave it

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
            with httpx.Client(timeout=TIMEOUT_SECONDS, transport=self._transport) as client:
                response = client.get(f"{self.prometheus_url}/api/v1/query_range", params={
                    "query": promql, "start": begin.timestamp(), "end": finish.timestamp(),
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
            summary = [_summarise(item) for item in series[:MAX_SERIES]]
        except Exception as exc:
            return self._failed("query_metrics", input, f"{type(exc).__name__}: {exc}", raw)
        return {
            "evidence_id": self.store.add("query_metrics", input, raw),
            "series": summary,
            "total_series": len(series),
            "series_cut": len(series) > MAX_SERIES,
        }

    def search_logs(self, start, end, level: str | None = None, text: str | None = None,
                    request_id: str | None = None) -> dict:
        input = {"start": _text(start), "end": _text(end), "level": level, "text": text,
                 "request_id": request_id}
        try:
            begin, finish = self._limit(*_parse_window(start, end), input)
            matches, skipped = [], 0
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
        return {
            "evidence_id": self.store.add("search_logs", input, raw),
            "lines": matches[-MAX_LINES:],
            "total_matches": len(matches),
            "skipped_lines": skipped,
        }
