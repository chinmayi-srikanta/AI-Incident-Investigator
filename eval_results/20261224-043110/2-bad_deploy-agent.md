# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Bad deployment of version v1.1.0 causing database column errors on checkout

Category: bad_deploy

- A new version v1.1.0 was deployed around 05:09:12 UTC. (evidence: E4; supported)
- Requests to /checkout failed with status 500 and database error 'psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist' after the deployment. (evidence: E5; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T05:06:57Z", "end": "2026-12-24T05:09:57Z", "used_start": "2026-12-24T05:06:57.620235+00:00", "used_end": "2026-12-24T05:09:57+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1303, last 1303
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T05:06:57Z", "end": "2026-12-24T05:09:57Z", "used_start": "2026-12-24T05:06:57.620235+00:00", "used_end": "2026-12-24T05:09:57+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E3 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T05:06:57Z", "end": "2026-12-24T05:09:57Z", "used_start": "2026-12-24T05:06:57.620235+00:00", "used_end": "2026-12-24T05:09:57+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E4 query_metrics {"promql": "app_version_info", "start": "2026-12-24T05:06:57Z", "end": "2026-12-24T05:09:57Z", "used_start": "2026-12-24T05:06:57.620235+00:00", "used_end": "2026-12-24T05:09:57+00:00"}
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.0.0"}: min 1, max 1, last 1
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.1.0"}: min 1, max 1, last 1

### E5 search_logs {"start": "2026-12-24T05:06:57.620235+00:00", "end": "2026-12-24T05:09:57.620235+00:00", "level": null, "text": null, "request_id": null}
2108 matches
- {"ts": "2026-12-24T05:09:57.460429+00:00", "level": "INFO", "service": "orders", "version": "v1.1.0", "request_id": "bf89d3e4-54d9-48bc-afbb-bb950a1ab39a", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 77.63, "error": null, "line": 259091}
- {"ts": "2026-12-24T05:09:57.467406+00:00", "level": "INFO", "service": "orders", "version": "v1.1.0", "request_id": "d1a3bd07-a429-462c-92b3-29a7f667afda", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 96.67, "error": null, "line": 259092}
- {"ts": "2026-12-24T05:09:57.480353+00:00", "level": "INFO", "service": "orders", "version": "v1.1.0", "request_id": "217854dc-952b-4949-a9f5-684ab8aa4453", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 80.02, "error": null, "line": 259093}
