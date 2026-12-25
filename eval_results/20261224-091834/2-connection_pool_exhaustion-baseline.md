# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The orders service experienced 41 errors returning 503 status codes across /orders and /checkout endpoints due to database connection pool timeouts. (evidence: E1; supported)
- Top errors explicitly indicate timing out waiting 3 seconds for an orders database connection. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T10:23:10.293115+00:00", "end": "2026-12-24T10:26:10.293115+00:00"}
{"lines": 351, "by_level": {"INFO": 310, "ERROR": 41}, "by_version": {"v1.0.0": 351}, "requests_by_path_and_status": {"/orders 200": 189, "/checkout 200": 80, "/orders 503": 22, "/checkout 503": 19}, "duration_ms_by_path": {"/orders": {"avg": 396.2, "max": 3004.5}, "/checkout": {"avg": 748.9, "max": 5300.59}}, "top_errors": {"database connection pool timeout: timed out waiting 3 seconds for an orders database connection": 22, "checkout database failure: timed out waiting 3 seconds for an orders database connection": 19}}
