# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service call timeout

Category: dependency_timeout

- The payment service call timed out causing 43 requests to /checkout to fail with 504 errors. (evidence: E1; supported)
- Top errors indicate payments did not respond within 2 seconds for 43 requests. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T11:37:26.353223+00:00", "end": "2026-12-24T11:40:26.353223+00:00"}
{"lines": 1859, "by_level": {"INFO": 1816, "ERROR": 43}, "by_version": {"v1.0.0": 1859}, "requests_by_path_and_status": {"/orders 200": 1315, "/checkout 200": 458, "/checkout 504": 43}, "duration_ms_by_path": {"/orders": {"avg": 46.4, "max": 195.53, "requests": 1315, "over_1s": 0}, "/checkout": {"avg": 209.8, "max": 2069.32, "requests": 501, "over_1s": 43}}, "top_errors": {"payment service call timed out: payments did not respond within 2 seconds": 43}}
