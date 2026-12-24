# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion in the orders service

Category: connection_pool_exhaustion

- The available database connections dropped to zero while requests waiting on the pool increased. (evidence: E3, E4; supported)
- Error logs show recurring database connection pool timeouts and 503 errors on the /orders path. (evidence: E1, E5; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T06:20:24.573856+00:00", "end": "2026-12-24T06:23:24.573856+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1187, last 1187
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 25, last 25

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T06:20:24.573856+00:00", "end": "2026-12-24T06:23:24.573856+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 5

### E3 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-24T06:20:24.573856+00:00", "end": "2026-12-24T06:23:24.573856+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 0, max 4, last 0

### E4 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T06:20:24.573856+00:00", "end": "2026-12-24T06:23:24.573856+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E5 search_logs {"start": "2026-12-24T06:20:24.573856+00:00", "end": "2026-12-24T06:23:24.573856+00:00", "level": "ERROR", "text": null, "request_id": null}
41 matches
- {"ts": "2026-12-24T06:23:21.360435+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "f09a4a25-3f86-4367-b468-8e2a01924b43", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 264906}
- {"ts": "2026-12-24T06:23:24.526830+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "28363e76-d4dc-4ecb-98eb-701f4f8b709e", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 264908}
- {"ts": "2026-12-24T06:23:24.566574+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "78172d5f-0324-4837-a2b7-9d6eedbacb81", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 264910}
