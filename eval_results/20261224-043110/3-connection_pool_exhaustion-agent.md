# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion in the orders service

Category: connection_pool_exhaustion

- The orders service experienced 503 errors due to requests timing out while waiting for a database connection. (evidence: E1, E5; supported)
- Available database connections dropped to 0 while connections in use maxed out and requests waiting increased. (evidence: E2, E3, E4; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T06:41:08Z", "end": "2026-12-24T06:44:08Z", "used_start": "2026-12-24T06:41:08.298695+00:00", "used_end": "2026-12-24T06:44:08+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1120, last 1120
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 18, last 18

### E2 query_metrics {"promql": "db_pool_connections_in_use{job=\"orders\"}", "start": "2026-12-24T06:41:08Z", "end": "2026-12-24T06:44:08Z", "used_start": "2026-12-24T06:41:08.298695+00:00", "used_end": "2026-12-24T06:44:08+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 5

### E3 query_metrics {"promql": "db_pool_connections_available{job=\"orders\"}", "start": "2026-12-24T06:41:08Z", "end": "2026-12-24T06:44:08Z", "used_start": "2026-12-24T06:41:08.298695+00:00", "used_end": "2026-12-24T06:44:08+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 0

### E4 query_metrics {"promql": "db_pool_requests_waiting{job=\"orders\"}", "start": "2026-12-24T06:41:08Z", "end": "2026-12-24T06:44:08Z", "used_start": "2026-12-24T06:41:08.298695+00:00", "used_end": "2026-12-24T06:44:08+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E5 search_logs {"start": "2026-12-24T06:41:08Z", "end": "2026-12-24T06:44:08Z", "level": "ERROR", "text": null, "request_id": null, "used_start": "2026-12-24T06:41:08.298695+00:00", "used_end": "2026-12-24T06:44:08+00:00"}
39 matches
- {"ts": "2026-12-24T06:44:04.839998+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "4b3721f8-3d8e-4eb5-95fe-c2547e1806ec", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 278951}
- {"ts": "2026-12-24T06:44:04.953705+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "a6ebc847-5deb-41bd-8184-2cdd05fcfe6a", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 278953}
- {"ts": "2026-12-24T06:44:05.021312+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "b30c3ba5-27f7-4f02-8f1a-42edc47e995f", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 278955}
