# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Bad deploy of orders service version v1.1.0 referencing a non-existent database column

Category: bad_deploy

- A new version v1.1.0 of the orders service was deployed at 2026-12-24T09:49:35.533746+00:00. (evidence: E1; supported)
- Logs show multiple errors immediately following the deployment indicating psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist. (evidence: E4; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T09:47:20.535148+00:00", "end": "2026-12-24T09:50:20.535148+00:00"}
{"version_at_start": "v1.0.0", "deploys": [{"ts": "2026-12-24T09:49:35.533746+00:00", "version": "v1.1.0", "action": "deploy"}]}

### E2 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T09:47:20.535148+00:00", "end": "2026-12-24T09:50:20.535148+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1250, last 1250
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T09:47:20.535148+00:00", "end": "2026-12-24T09:50:20.535148+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 2

### E4 search_logs {"start": "2026-12-24T09:47:20.535148+00:00", "end": "2026-12-24T09:50:20.535148+00:00", "level": "ERROR", "text": null, "request_id": null}
128 matches
- {"ts": "2026-12-24T09:50:19.665612+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "c255045b-d1b7-4820-9cab-736a0095568f", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 303524}
- {"ts": "2026-12-24T09:50:20.283697+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "6de76db6-710b-4abd-9666-92ccfa04e5b4", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 303532}
- {"ts": "2026-12-24T09:50:20.448927+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "196b399d-e93e-4d87-881c-cc6704f2850c", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 303535}
