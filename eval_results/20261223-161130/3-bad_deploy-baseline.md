# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database schema mismatch causing checkout failures after deployment

Category: bad_deploy

- There are 184 instances of 500 errors on the /checkout endpoint. (evidence: E1; supported)
- The errors are caused by a missing database column 'inventory_reserved' following a deployment of version v1.1.0. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-23T17:07:08.529602+00:00", "end": "2026-12-23T17:10:08.529602+00:00"}
{"lines": 2508, "by_level": {"INFO": 2324, "ERROR": 184}, "by_version": {"v1.0.0": 1743, "v1.1.0": 765}, "requests_by_path_and_status": {"/orders 200": 1604, "/checkout 200": 536, "/checkout 500": 184}, "duration_ms_by_path": {"/orders": {"avg": 34.6, "max": 108.4}, "/checkout": {"avg": 10.5, "max": 177.17}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 184}}
