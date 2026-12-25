# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The orders service experienced 42 errors due to database connection pool timeouts, specifically timing out waiting 3 seconds for an orders database connection. (evidence: E1; supported)
- Requests to both /orders and /checkout resulted in 503 errors and request durations exceeding 1 second due to database connection pool exhaustion. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T11:59:23.867789+00:00", "end": "2026-12-24T12:02:23.867789+00:00"}
{"lines": 1650, "by_level": {"INFO": 1608, "ERROR": 42}, "by_version": {"v1.0.0": 1650}, "requests_by_path_and_status": {"/orders 200": 1081, "/checkout 200": 485, "/orders 503": 29, "/checkout 503": 13}, "duration_ms_by_path": {"/orders": {"avg": 131.8, "max": 3069.51, "requests": 1110, "over_1s": 29}, "/checkout": {"avg": 128.7, "max": 3058.8, "requests": 498, "over_1s": 13}}, "top_errors": {"database connection pool timeout: timed out waiting 3 seconds for an orders database connection": 29, "checkout database failure: timed out waiting 3 seconds for an orders database connection": 13}}
