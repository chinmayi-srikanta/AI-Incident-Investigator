# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. A bad deployment of version v1.1.0 introduced database errors on the /checkout path due to a missing column ('inventory_reserved').

Category: bad_deploy

- Version v1.1.0 was deployed at 2026-12-24T10:40:28.902907+00:00. (evidence: E1; supported)
- HTTP 500 errors on the /checkout path started appearing immediately after the deployment of v1.1.0. (evidence: E2; supported)
- Error logs show psycopg.errors.UndefinedColumn indicating that the column 'inventory_reserved' does not exist. (evidence: E5; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T10:38:13.901212+00:00", "end": "2026-12-24T10:41:13.901212+00:00"}
{"version_at_start": "v1.0.0", "deploys": [{"ts": "2026-12-24T10:40:28.902907+00:00", "version": "v1.1.0", "action": "deploy"}]}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T10:38:13.901212+00:00", "end": "2026-12-24T10:41:13.901212+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 384, last 384
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 117, last 117
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1352, last 1352
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T10:38:13.901212+00:00", "end": "2026-12-24T10:41:13.901212+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T10:38:13.901212+00:00", "end": "2026-12-24T10:41:13.901212+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E5 search_logs {"start": "2026-12-24T10:38:13.901212+00:00", "end": "2026-12-24T10:41:13.901212+00:00", "level": "ERROR", "text": null, "request_id": null}
128 matches
- {"ts": "2026-12-24T10:41:13.181416+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "ba7e1b41-4018-4811-8d7a-ab0be81a194c", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 316893}
- {"ts": "2026-12-24T10:41:13.393892+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "0a5b35a4-c518-46a8-bc27-4a4835114ef6", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 316896}
- {"ts": "2026-12-24T10:41:13.608309+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "c019fd13-8b63-4e0c-a64e-a54c89869edd", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 316900}
