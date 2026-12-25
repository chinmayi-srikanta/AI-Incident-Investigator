# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database schema mismatch after deployment causing checkout failures

Category: bad_deploy

- There are 128 occurrences of status 500 errors on the /checkout path [E1]. (evidence: E1; supported)
- The errors are caused by a missing database column 'inventory_reserved' (psycopg.errors.UndefinedColumn) after deployment [E1]. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T10:38:13.901212+00:00", "end": "2026-12-24T10:41:13.901212+00:00"}
{"lines": 1985, "by_level": {"INFO": 1857, "ERROR": 128}, "by_version": {"v1.0.0": 1361, "v1.1.0": 624}, "requests_by_path_and_status": {"/orders 200": 1352, "/checkout 200": 377, "/checkout 500": 128}, "duration_ms_by_path": {"/orders": {"avg": 87.9, "max": 261.73}, "/checkout": {"avg": 67.8, "max": 272.05}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 128}}
