# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database schema mismatch after deployment

Category: bad_deploy

- There are 165 errors on the /checkout endpoint returning status 500 due to a missing column 'inventory_reserved' (psycopg.errors.UndefinedColumn) after deployment. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-23T16:13:16.278482+00:00", "end": "2026-12-23T16:16:16.278482+00:00"}
{"lines": 2294, "by_level": {"INFO": 2129, "ERROR": 165}, "by_version": {"v1.0.0": 1591, "v1.1.0": 703}, "requests_by_path_and_status": {"/orders 200": 1476, "/checkout 200": 488, "/checkout 500": 165}, "duration_ms_by_path": {"/checkout": {"avg": 13.8, "max": 122.72}, "/orders": {"avg": 58.2, "max": 195.52}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 165}}
