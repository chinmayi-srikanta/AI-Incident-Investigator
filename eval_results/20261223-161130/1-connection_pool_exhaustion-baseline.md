# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The orders service experienced 21 errors due to database connection pool timeouts waiting 3 seconds for a connection across /orders and /checkout endpoints. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-23T16:35:43.432416+00:00", "end": "2026-12-23T16:38:43.432416+00:00"}
{"lines": 42, "by_level": {"ERROR": 21, "INFO": 21}, "by_version": {"v1.0.0": 42}, "requests_by_path_and_status": {"/orders 503": 15, "/checkout 503": 6}, "duration_ms_by_path": {"/checkout": {"avg": 3018.8, "max": 3064.16}, "/orders": {"avg": 3010.0, "max": 3064.96}}, "top_errors": {"database connection pool timeout: timed out waiting 3 seconds for an orders database connection": 15, "checkout database failure: timed out waiting 3 seconds for an orders database connection": 6}}
