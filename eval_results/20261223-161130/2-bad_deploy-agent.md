# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Bad deployment of orders service (v1.1.0) referencing a missing database column

Category: bad_deploy

- The orders service was deployed to version v1.1.0 around 2026-12-23T16:48:48Z. (evidence: E5; supported)
- Following the deployment, orders service logs report frequent errors stating 'psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist' during checkout operations. (evidence: E4; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T16:30:00Z", "end": "2026-12-23T16:49:28Z", "used_start": "2026-12-23T16:46:28.101401+00:00", "used_end": "2026-12-23T16:49:28+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 10077, max 11457, last 11457
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 34, max 34, last 34

### E2 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-23T16:30:00Z", "end": "2026-12-23T16:49:28Z", "used_start": "2026-12-23T16:46:28.101401+00:00", "used_end": "2026-12-23T16:49:28+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 2, max 5, last 5

### E3 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-23T16:30:00Z", "end": "2026-12-23T16:49:28Z", "used_start": "2026-12-23T16:46:28.101401+00:00", "used_end": "2026-12-23T16:49:28+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E4 search_logs {"start": "2026-12-23T16:30:00Z", "end": "2026-12-23T16:49:28Z", "level": "ERROR", "text": null, "request_id": null, "used_start": "2026-12-23T16:46:28.101401+00:00", "used_end": "2026-12-23T16:49:28+00:00"}
155 matches
- {"ts": "2026-12-23T16:49:26.769120+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "a27bdc96-97d5-41e4-99a7-4f9ad644ca7d", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 218380}
- {"ts": "2026-12-23T16:49:27.271537+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "7448056d-99b8-43cd-a3a4-32238b2b533b", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 218385}
- {"ts": "2026-12-23T16:49:27.764421+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "72de9a87-0942-4f9a-be71-18183f9cdfca", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 218392}

### E5 query_metrics {"promql": "app_version_info", "start": "2026-12-23T16:30:00Z", "end": "2026-12-23T16:49:28Z", "used_start": "2026-12-23T16:46:28.101401+00:00", "used_end": "2026-12-23T16:49:28+00:00"}
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.0.0"}: min 1, max 1, last 1
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.1.0"}: min 1, max 1, last 1
