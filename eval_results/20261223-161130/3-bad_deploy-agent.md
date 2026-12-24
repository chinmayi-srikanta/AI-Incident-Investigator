# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Bad deployment causing database errors (UndefinedColumn)

Category: bad_deploy

- The orders service is experiencing failures due to a database error indicating that the column 'inventory_reserved' does not exist after a deployment. (evidence: E5; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T17:07:08.529602+00:00", "end": "2026-12-23T17:10:08.529602+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 19224, max 20838, last 20838
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 76, max 76, last 76

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-23T17:07:08.529602+00:00", "end": "2026-12-23T17:10:08.529602+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 2, last 0

### E3 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-23T17:07:08.529602+00:00", "end": "2026-12-23T17:10:08.529602+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 3, max 5, last 5

### E4 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-23T17:07:08.529602+00:00", "end": "2026-12-23T17:10:08.529602+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E5 search_logs {"start": "2026-12-23T17:07:08.529602+00:00", "end": "2026-12-23T17:10:08.529602+00:00", "level": "ERROR", "text": null, "request_id": null}
184 matches
- {"ts": "2026-12-23T17:10:07.825912+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "4cf72a2c-2b81-49dd-91d4-bd0a6a5ba5ab", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 232193}
- {"ts": "2026-12-23T17:10:08.108367+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "cea8b337-beca-4f00-a2bc-9cc202a8af0c", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 232198}
- {"ts": "2026-12-23T17:10:08.110986+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "e6c325ef-c2de-4532-abe2-6984797bdccf", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 232200}
