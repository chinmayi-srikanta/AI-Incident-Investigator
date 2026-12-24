# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The service experienced 41 errors due to database connection pool timeouts waiting for an orders database connection. (evidence: E1; supported)
- Requests to /orders and /checkout resulted in 503 status codes because of database connection timeouts. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-23T16:56:45.325305+00:00", "end": "2026-12-23T16:59:45.325305+00:00"}
{"lines": 1656, "by_level": {"INFO": 1615, "ERROR": 41}, "by_version": {"v1.0.0": 1656}, "requests_by_path_and_status": {"/orders 200": 1121, "/checkout 200": 453, "/orders 503": 31, "/checkout 503": 10}, "duration_ms_by_path": {"/orders": {"avg": 141.1, "max": 3019.0}, "/checkout": {"avg": 79.9, "max": 3014.69}}, "top_errors": {"database connection pool timeout: timed out waiting 3 seconds for an orders database connection": 31, "checkout database failure: timed out waiting 3 seconds for an orders database connection": 10}}
