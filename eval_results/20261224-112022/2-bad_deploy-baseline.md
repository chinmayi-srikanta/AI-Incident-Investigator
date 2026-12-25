# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Checkout failure due to missing database column after deployment

Category: bad_deploy

- 179 requests to /checkout failed with 500 errors due to a missing database column 'inventory_reserved' (psycopg.errors.UndefinedColumn) following a deployment of version v1.1.0. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T11:47:47.582733+00:00", "end": "2026-12-24T11:50:47.582733+00:00"}
{"lines": 2330, "by_level": {"INFO": 2151, "ERROR": 179}, "by_version": {"v1.0.0": 1591, "v1.1.0": 739}, "requests_by_path_and_status": {"/orders 200": 1484, "/checkout 200": 488, "/checkout 500": 179}, "duration_ms_by_path": {"/checkout": {"avg": 33.9, "max": 176.25, "requests": 667, "over_1s": 0}, "/orders": {"avg": 50.9, "max": 176.32, "requests": 1484, "over_1s": 0}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 179}}
