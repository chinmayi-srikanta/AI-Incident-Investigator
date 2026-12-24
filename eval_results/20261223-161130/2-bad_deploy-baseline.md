# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database schema mismatch causing checkout failures in version v1.1.0

Category: bad_deploy

- There are 155 errors specifically on the /checkout path returning status 500. (evidence: E1; supported)
- The errors are caused by a missing database column 'inventory_reserved' (psycopg.errors.UndefinedColumn) after deployment. (evidence: E1; supported)
- Traffic is currently split between versions v1.0.0 and v1.1.0, with v1.1.0 likely introducing the failing checkout code without the required database column. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-23T16:46:28.101401+00:00", "end": "2026-12-23T16:49:28.101401+00:00"}
{"lines": 2201, "by_level": {"INFO": 2046, "ERROR": 155}, "by_version": {"v1.0.0": 1528, "v1.1.0": 673}, "requests_by_path_and_status": {"/orders 200": 1424, "/checkout 200": 467, "/checkout 500": 155}, "duration_ms_by_path": {"/checkout": {"avg": 17.6, "max": 171.71}, "/orders": {"avg": 71.1, "max": 199.36}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 155}}
