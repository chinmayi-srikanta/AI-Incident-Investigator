# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeouts causing checkout errors

Category: dependency_timeout

- There are 44 requests to /checkout resulting in 504 errors due to payment service calls timing out after 2 seconds. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T12:04:27.426619+00:00", "end": "2026-12-24T12:07:27.426619+00:00"}
{"lines": 1792, "by_level": {"INFO": 1748, "ERROR": 44}, "by_version": {"v1.0.0": 1792}, "requests_by_path_and_status": {"/orders 200": 1253, "/checkout 200": 451, "/checkout 504": 44}, "duration_ms_by_path": {"/checkout": {"avg": 224.6, "max": 2084.7, "requests": 495, "over_1s": 44}, "/orders": {"avg": 54.3, "max": 114.38, "requests": 1253, "over_1s": 0}}, "top_errors": {"payment service call timed out: payments did not respond within 2 seconds": 44}}
