# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Checkout failure due to missing database column after deployment

Category: bad_deploy

- Version v1.1.0 is deployed alongside v1.0.0, and 128 requests to /checkout resulted in HTTP 500 errors due to an undefined column 'inventory_reserved' in PostgreSQL. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T09:47:20.535148+00:00", "end": "2026-12-24T09:50:20.535148+00:00"}
{"lines": 1883, "by_level": {"INFO": 1755, "ERROR": 128}, "by_version": {"v1.0.0": 1304, "v1.1.0": 579}, "requests_by_path_and_status": {"/orders 200": 1249, "/checkout 200": 378, "/checkout 500": 128}, "duration_ms_by_path": {"/checkout": {"avg": 73.2, "max": 1403.28}, "/orders": {"avg": 98.3, "max": 455.04}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 128}}
