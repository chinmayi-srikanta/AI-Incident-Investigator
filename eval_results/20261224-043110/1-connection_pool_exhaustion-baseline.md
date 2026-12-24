# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The service experienced 38 errors related to database connection pool timeouts, specifically timing out waiting 3 seconds for an orders database connection across both /orders and /checkout endpoints. (evidence: E1; supported)
- Requests to /orders and /checkout resulted in 503 Service Unavailable status codes (25 and 13 respectively) due to database connection failures. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T04:43:18.851854+00:00", "end": "2026-12-24T04:46:18.851854+00:00"}
{"lines": 1243, "by_level": {"INFO": 1205, "ERROR": 38}, "by_version": {"v1.0.0": 1243}, "requests_by_path_and_status": {"/orders 200": 795, "/checkout 200": 372, "/orders 503": 25, "/checkout 503": 13}, "duration_ms_by_path": {"/orders": {"avg": 193.0, "max": 4728.21}, "/checkout": {"avg": 215.7, "max": 4898.98}}, "top_errors": {"database connection pool timeout: timed out waiting 3 seconds for an orders database connection": 25, "checkout database failure: timed out waiting 3 seconds for an orders database connection": 13}}
