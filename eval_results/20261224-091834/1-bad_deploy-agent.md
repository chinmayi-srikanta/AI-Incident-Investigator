# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Bad deployment of orders service version v1.1.0 causing database schema mismatch errors

Category: bad_deploy

- Version v1.1.0 of the orders service was deployed at 2026-12-24T09:22:34.627849+00:00. (evidence: E1; supported)
- Following the deployment, checkout requests started failing with 500 status codes. (evidence: E2; supported)
- Error logs show database errors indicating that the column 'inventory_reserved' does not exist. (evidence: E5; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T09:20:19.619641+00:00", "end": "2026-12-24T09:23:19.619641+00:00"}
{"version_at_start": "v1.0.0", "deploys": [{"ts": "2026-12-24T09:22:34.627849+00:00", "version": "v1.1.0", "action": "deploy"}]}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T09:20:19.619641+00:00", "end": "2026-12-24T09:23:19.619641+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 409, last 409
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 11, max 150, last 150
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1310, last 1310

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T09:20:19.619641+00:00", "end": "2026-12-24T09:23:19.619641+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T09:20:19.619641+00:00", "end": "2026-12-24T09:23:19.619641+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E5 search_logs {"start": "2026-12-24T09:20:19.619641+00:00", "end": "2026-12-24T09:23:19.619641+00:00", "level": "ERROR", "text": null, "request_id": null}
152 matches
- {"ts": "2026-12-24T09:23:18.903458+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "5431a715-9310-4027-9f03-bec3aae7a002", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 288718}
- {"ts": "2026-12-24T09:23:19.227226+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "0a15ebe8-7408-4dd9-b8d9-02677917905a", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 288723}
- {"ts": "2026-12-24T09:23:19.614008+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "302ca411-f9b8-40ec-9677-6e92fbd1b700", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 288728}
