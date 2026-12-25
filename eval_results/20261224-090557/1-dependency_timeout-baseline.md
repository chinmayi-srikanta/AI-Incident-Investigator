# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeouts causing checkout errors

Category: dependency_timeout

- There are 44 HTTP 504 errors on the /checkout path corresponding to payment service calls timing out after 2 seconds. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T09:07:45.005941+00:00", "end": "2026-12-24T09:10:45.005941+00:00"}
{"lines": 1556, "by_level": {"INFO": 1512, "ERROR": 44}, "by_version": {"v1.0.0": 1556}, "requests_by_path_and_status": {"/orders 200": 1066, "/checkout 200": 402, "/checkout 504": 44}, "duration_ms_by_path": {"/checkout": {"avg": 287.1, "max": 2139.45}, "/orders": {"avg": 90.1, "max": 208.08}}, "top_errors": {"payment service call timed out: payments did not respond within 2 seconds": 44}}
