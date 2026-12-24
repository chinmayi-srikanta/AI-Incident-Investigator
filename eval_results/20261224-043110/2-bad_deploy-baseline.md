# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Deployment error causing checkout failures due to missing database column

Category: bad_deploy

- Version v1.1.0 is active alongside v1.0.0, and 162 errors occurred on the /checkout endpoint resulting in HTTP 500 status codes. (evidence: E1; supported)
- The top error explicitly states 'checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist'. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T05:06:57.620235+00:00", "end": "2026-12-24T05:09:57.620235+00:00"}
{"lines": 2108, "by_level": {"INFO": 1946, "ERROR": 162}, "by_version": {"v1.0.0": 1406, "v1.1.0": 702}, "requests_by_path_and_status": {"/orders 200": 1348, "/checkout 200": 436, "/checkout 500": 162}, "duration_ms_by_path": {"/orders": {"avg": 74.0, "max": 3831.06}, "/checkout": {"avg": 17.0, "max": 1572.23}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 162}}
