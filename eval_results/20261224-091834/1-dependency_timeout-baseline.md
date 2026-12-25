# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeout

Category: dependency_timeout

- The /checkout endpoint experienced 41 gateway timeout (504) errors due to the payment service call timing out after not responding within 2 seconds. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T09:37:14.002772+00:00", "end": "2026-12-24T09:40:14.002772+00:00"}
{"lines": 1468, "by_level": {"INFO": 1427, "ERROR": 41}, "by_version": {"v1.0.0": 1468}, "requests_by_path_and_status": {"/orders 200": 985, "/checkout 200": 401, "/checkout 504": 41}, "duration_ms_by_path": {"/orders": {"avg": 111.0, "max": 245.87}, "/checkout": {"avg": 293.3, "max": 2156.04}}, "top_errors": {"payment service call timed out: payments did not respond within 2 seconds": 41}}
