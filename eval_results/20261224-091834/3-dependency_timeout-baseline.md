# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeouts causing checkout errors

Category: dependency_timeout

- The orders service experienced 42 errors on the /checkout endpoint resulting in HTTP 504 status codes. (evidence: E1; supported)
- The top errors recorded were due to payment service calls timing out after not responding within 2 seconds. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T10:53:32.497712+00:00", "end": "2026-12-24T10:56:32.497712+00:00"}
{"lines": 1469, "by_level": {"INFO": 1427, "ERROR": 42}, "by_version": {"v1.0.0": 1469}, "requests_by_path_and_status": {"/orders 200": 1004, "/checkout 200": 381, "/checkout 504": 42}, "duration_ms_by_path": {"/orders": {"avg": 113.2, "max": 257.41}, "/checkout": {"avg": 299.9, "max": 2175.56}}, "top_errors": {"payment service call timed out: payments did not respond within 2 seconds": 42}}
