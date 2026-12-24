# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database schema mismatch causing checkout failures in version v1.1.0

Category: bad_deploy

- There are 155 errors specifically on the /checkout path returning status 500. (evidence: E1; supported)
- The top error message indicates that the checkout failed after deployment due to a missing database column 'inventory_reserved' (psycopg.errors.UndefinedColumn). (evidence: E1; supported)
- Traffic is currently split between two versions (v1.0.0 and v1.1.0), and the errors coincide with the introduction of version v1.1.0. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T06:30:53.314173+00:00", "end": "2026-12-24T06:33:53.314173+00:00"}
{"lines": 2577, "by_level": {"INFO": 2422, "ERROR": 155}, "by_version": {"v1.0.0": 1804, "v1.1.0": 773}, "requests_by_path_and_status": {"/orders 200": 1698, "/checkout 200": 569, "/checkout 500": 155}, "duration_ms_by_path": {"/checkout": {"avg": 6.4, "max": 74.78}, "/orders": {"avg": 25.4, "max": 123.33}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 155}}
