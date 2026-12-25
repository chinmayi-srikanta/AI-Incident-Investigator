# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The orders service experienced 42 errors related to database connection pool timeouts, with requests timing out waiting 3 seconds for an orders database connection. (evidence: E1; supported)
- Both /orders and /checkout endpoints returned 503 errors and had requests exceeding 1 second due to database connection timeouts. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T11:32:23.493125+00:00", "end": "2026-12-24T11:35:23.493125+00:00"}
{"lines": 1680, "by_level": {"INFO": 1638, "ERROR": 42}, "by_version": {"v1.0.0": 1680}, "requests_by_path_and_status": {"/orders 200": 1124, "/checkout 200": 472, "/orders 503": 28, "/checkout 503": 14}, "duration_ms_by_path": {"/orders": {"avg": 119.9, "max": 3018.59, "requests": 1152, "over_1s": 28}, "/checkout": {"avg": 133.8, "max": 3051.38, "requests": 486, "over_1s": 14}}, "top_errors": {"database connection pool timeout: timed out waiting 3 seconds for an orders database connection": 28, "checkout database failure: timed out waiting 3 seconds for an orders database connection": 14}}
