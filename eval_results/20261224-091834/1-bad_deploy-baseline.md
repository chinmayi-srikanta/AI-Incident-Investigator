# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database schema mismatch after deployment in v1.1.0

Category: bad_deploy

- There are 152 errors on the /checkout endpoint resulting in 500 status codes. (evidence: E1; supported)
- Top errors indicate 'checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist' which points to a missing database column in version v1.1.0 (present in requests alongside v1.0.0). (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T09:20:19.619641+00:00", "end": "2026-12-24T09:23:19.619641+00:00"}
{"lines": 2021, "by_level": {"INFO": 1869, "ERROR": 152}, "by_version": {"v1.0.0": 1361, "v1.1.0": 660}, "requests_by_path_and_status": {"/orders 200": 1311, "/checkout 200": 407, "/checkout 500": 151}, "duration_ms_by_path": {"/orders": {"avg": 82.8, "max": 207.88}, "/checkout": {"avg": 75.2, "max": 317.88}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 152}}
