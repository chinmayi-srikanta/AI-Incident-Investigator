# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Deployment error causing checkout failures due to a missing database column

Category: bad_deploy

- There are 153 errors on the /checkout endpoint returning 500 status codes corresponding to the v1.1.0 version deployment. (evidence: E1; supported)
- The error message explicitly indicates that checkout failed after deployment because the column 'inventory_reserved' does not exist in the database (psycopg.errors.UndefinedColumn). (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T04:32:56.210861+00:00", "end": "2026-12-24T04:35:56.210861+00:00"}
{"lines": 2191, "by_level": {"INFO": 2038, "ERROR": 153}, "by_version": {"v1.0.0": 1511, "v1.1.0": 680}, "requests_by_path_and_status": {"/orders 200": 1439, "/checkout 200": 446, "/checkout 500": 153}, "duration_ms_by_path": {"/checkout": {"avg": 27.3, "max": 187.79}, "/orders": {"avg": 67.9, "max": 206.19}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 153}}
