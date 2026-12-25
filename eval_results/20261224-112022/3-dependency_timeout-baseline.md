# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeouts during checkout

Category: dependency_timeout

- /checkout requests resulted in 41 HTTP 504 errors due to payment service call timeouts where payments did not respond within 2 seconds. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T12:29:53.680099+00:00", "end": "2026-12-24T12:32:53.680099+00:00"}
{"lines": 1384, "by_level": {"INFO": 1343, "ERROR": 41}, "by_version": {"v1.0.0": 1384}, "requests_by_path_and_status": {"/orders 200": 937, "/checkout 200": 365, "/checkout 504": 41}, "duration_ms_by_path": {"/orders": {"avg": 135.4, "max": 344.95, "requests": 937, "over_1s": 0}, "/checkout": {"avg": 319.0, "max": 2163.29, "requests": 406, "over_1s": 41}}, "top_errors": {"payment service call timed out: payments did not respond within 2 seconds": 41}}
