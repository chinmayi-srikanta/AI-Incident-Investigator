# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeout

Category: dependency_timeout

- Checkout requests resulted in 45 504 errors due to payment service calls timing out after 2 seconds. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T10:28:05.278910+00:00", "end": "2026-12-24T10:31:05.278910+00:00"}
{"lines": 1485, "by_level": {"INFO": 1440, "ERROR": 45}, "by_version": {"v1.0.0": 1485}, "requests_by_path_and_status": {"/orders 200": 1041, "/checkout 200": 354, "/checkout 504": 45}, "duration_ms_by_path": {"/orders": {"avg": 103.2, "max": 345.47}, "/checkout": {"avg": 327.7, "max": 2132.52}}, "top_errors": {"payment service call timed out: payments did not respond within 2 seconds": 45}}
