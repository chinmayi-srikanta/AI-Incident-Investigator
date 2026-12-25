# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool timeout

Category: connection_pool_exhaustion

- The orders service experienced 40 errors due to database connection pool timeouts waiting 3 seconds for an orders database connection. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T12:24:52.210826+00:00", "end": "2026-12-24T12:27:52.210826+00:00"}
{"lines": 1277, "by_level": {"INFO": 1237, "ERROR": 40}, "by_version": {"v1.0.0": 1277}, "requests_by_path_and_status": {"/orders 200": 838, "/checkout 200": 359, "/orders 503": 27, "/checkout 503": 13}, "duration_ms_by_path": {"/orders": {"avg": 221.2, "max": 3123.68, "requests": 865, "over_1s": 27}, "/checkout": {"avg": 229.4, "max": 3186.53, "requests": 372, "over_1s": 13}}, "top_errors": {"database connection pool timeout: timed out waiting 3 seconds for an orders database connection": 27, "checkout database failure: timed out waiting 3 seconds for an orders database connection": 13}}
