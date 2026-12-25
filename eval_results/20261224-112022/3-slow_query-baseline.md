# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Slow database queries or processing in orders endpoint

Category: slow_query

- The /orders path experienced requests taking over 1 second, with a maximum duration of 2214.69 ms across 54 requests. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T12:19:37.589159+00:00", "end": "2026-12-24T12:22:37.589159+00:00"}
{"lines": 1280, "by_level": {"INFO": 1280}, "by_version": {"v1.0.0": 1280}, "requests_by_path_and_status": {"/orders 200": 893, "/checkout 200": 387}, "duration_ms_by_path": {"/orders": {"avg": 249.8, "max": 2214.69, "requests": 893, "over_1s": 54}, "/checkout": {"avg": 120.3, "max": 294.07, "requests": 387, "over_1s": 0}}, "top_errors": {}}
