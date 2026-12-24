# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion in orders service

Category: connection_pool_exhaustion

- The available database connections dropped to zero while requests waiting on the connection pool increased, causing 503 errors. (evidence: E1, E3, E4; supported)
- Logs show multiple errors indicating timeouts waiting 3 seconds for an orders database connection. (evidence: E5; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T16:56:45.325305+00:00", "end": "2026-12-23T16:59:45.325305+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 14421, max 15576, last 15576
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 34, max 61, last 61

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-23T16:56:45.325305+00:00", "end": "2026-12-23T16:59:45.325305+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 5

### E3 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-23T16:56:45.325305+00:00", "end": "2026-12-23T16:59:45.325305+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 0, max 4, last 0

### E4 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-23T16:56:45.325305+00:00", "end": "2026-12-23T16:59:45.325305+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E5 search_logs {"start": "2026-12-23T16:56:45.325305+00:00", "end": "2026-12-23T16:59:45.325305+00:00", "level": "ERROR", "text": null, "request_id": null}
41 matches
- {"ts": "2026-12-23T16:59:42.127880+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "ee9fd051-badb-4247-a159-8a71bbbdd430", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 224386}
- {"ts": "2026-12-23T16:59:45.245000+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "b5074a14-c0fc-4e9e-a60a-f45b73b68c6a", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 224388}
- {"ts": "2026-12-23T16:59:45.253750+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "4d31c2b6-ffce-404d-8f40-f427a837728f", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 224390}
