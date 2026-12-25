# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database schema mismatch after deployment in v1.1.0

Category: bad_deploy

- The checkout endpoint experienced 136 HTTP 500 errors corresponding to a database error 'psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist' which failed after deployment. (evidence: E1; supported)

## Evidence

### E1 search_logs {"start": "2026-12-24T12:14:37.770786+00:00", "end": "2026-12-24T12:17:37.770786+00:00"}
{"lines": 1840, "by_level": {"INFO": 1704, "ERROR": 136}, "by_version": {"v1.0.0": 1235, "v1.1.0": 605}, "requests_by_path_and_status": {"/orders 200": 1202, "/checkout 200": 366, "/checkout 500": 136}, "duration_ms_by_path": {"/orders": {"avg": 117.4, "max": 324.61, "requests": 1202, "over_1s": 0}, "/checkout": {"avg": 83.6, "max": 303.71, "requests": 502, "over_1s": 0}}, "top_errors": {"checkout failed after deployment: psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist": 136}}
