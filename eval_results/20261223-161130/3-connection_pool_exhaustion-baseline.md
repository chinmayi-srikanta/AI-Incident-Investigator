# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The orders service experienced 40 errors due to database connection pool timeouts waiting 3 seconds for a connection. (evidence: E1; supported)
- Requests to /orders and /checkout resulted in 503 status codes due to the connection pool timeouts. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-23T17:17:38.139624+00:00", "end": "2026-12-23T17:20:38.139624+00:00"}
{"lines": 1746, "by_level": {"INFO": 1706, "ERROR": 40}, "by_version": {"v1.0.0": 1746}, "requests_by_path_and_status": {"/orders 200": 1158, "/checkout 200": 508, "/orders 503": 34, "/checkout 503": 6}, "duration_ms_by_path": {"/orders": {"avg": 130.1, "max": 3312.64}, "/checkout": {"avg": 49.9, "max": 3012.14}}, "top_errors": {"database connection pool timeout: timed out waiting 3 seconds for an orders database connection": 34, "checkout database failure: timed out waiting 3 seconds for an orders database connection": 6}}
