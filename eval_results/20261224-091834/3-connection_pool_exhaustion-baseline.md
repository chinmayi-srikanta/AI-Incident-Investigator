# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The service logged 40 errors total, consisting of database connection pool timeouts and checkout database failures due to timing out waiting 3 seconds for an orders database connection. (evidence: E1; supported)
- Requests to /orders and /checkout resulted in 40 total 503 errors. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T10:48:25.319366+00:00", "end": "2026-12-24T10:51:25.319366+00:00"}
{"lines": 1427, "by_level": {"INFO": 1387, "ERROR": 40}, "by_version": {"v1.0.0": 1427}, "requests_by_path_and_status": {"/orders 200": 971, "/checkout 200": 376, "/orders 503": 30, "/checkout 503": 10}, "duration_ms_by_path": {"/checkout": {"avg": 165.4, "max": 3243.27}, "/orders": {"avg": 181.0, "max": 3013.08}}, "top_errors": {"database connection pool timeout: timed out waiting 3 seconds for an orders database connection": 30, "checkout database failure: timed out waiting 3 seconds for an orders database connection": 10}}
