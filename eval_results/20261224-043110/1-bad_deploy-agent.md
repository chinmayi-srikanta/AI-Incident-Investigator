# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Bad deployment of orders service (v1.1.0) referencing a non-existent database column

Category: bad_deploy

- The orders service deployed version v1.1.0 at 2026-12-24T04:35:11.211Z. (evidence: E2; supported)
- Following the deployment, error logs show repeated database errors stating psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist. (evidence: E4; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T04:32:56.210861+00:00", "end": "2026-12-24T04:35:56.210861+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1438, last 1438

### E2 query_metrics {"promql": "app_version_info", "start": "2026-12-24T04:32:56.210861+00:00", "end": "2026-12-24T04:35:56.210861+00:00"}
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.0.0"}: min 1, max 1, last 1
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.1.0"}: min 1, max 1, last 1

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T04:32:56.210861+00:00", "end": "2026-12-24T04:35:56.210861+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 search_logs {"start": "2026-12-24T04:32:56.210861+00:00", "end": "2026-12-24T04:35:56.210861+00:00", "level": "ERROR", "text": null, "request_id": null}
153 matches
- {"ts": "2026-12-24T04:35:55.205779+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "9be83171-743c-4085-8276-380c4696aee8", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 246407}
- {"ts": "2026-12-24T04:35:55.704309+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "5aa743c8-191c-4f36-b793-3f231d5eb720", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 246414}
- {"ts": "2026-12-24T04:35:55.922583+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "8a71736c-67ee-4e22-985d-a252bd260a03", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 246418}
