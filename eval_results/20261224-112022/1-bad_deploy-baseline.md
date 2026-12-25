# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Deployment error missing database column

Category: bad_deploy

- The checkout endpoint returned 200 error logs due to a missing database column 'inventory_reserved' following a deployment. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T11:22:08.502920+00:00", "end": "2026-12-24T11:25:08.502920+00:00"}
{"lines": 2398, "by_level": {"INFO": 2198, "ERROR": 200}, "by_version": {"v1.0.0": 1612, "v1.1.0": 786}, "requests_by_path_and_status": {"/orders 200": 1518, "/checkout 200": 480, "/checkout 500": 200}, "duration_ms_by_path": {"/checkout": {"avg": 31.9, "max": 166.65, "requests": 680, "over_1s": 0}, "/orders": {"avg": 44.9, "max": 184.84, "requests": 1518, "over_1s": 0}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 200}}
