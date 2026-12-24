# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The orders service is experiencing database connection pool timeouts, resulting in 503 errors on both /orders (29 errors) and /checkout (12 errors) paths. (evidence: E1; supported)
- Top errors indicate timed out waiting 3 seconds for an orders database connection. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T06:20:24.573856+00:00", "end": "2026-12-24T06:23:24.573856+00:00"}
{"lines": 1720, "by_level": {"INFO": 1679, "ERROR": 41}, "by_version": {"v1.0.0": 1720}, "requests_by_path_and_status": {"/orders 200": 1166, "/checkout 200": 472, "/orders 503": 29, "/checkout 503": 12}, "duration_ms_by_path": {"/orders": {"avg": 124.5, "max": 3137.44}, "/checkout": {"avg": 85.8, "max": 3021.1}}, "top_errors": {"database connection pool timeout: timed out waiting 3 seconds for an orders database connection": 29, "checkout database failure: timed out waiting 3 seconds for an orders database connection": 12}}
