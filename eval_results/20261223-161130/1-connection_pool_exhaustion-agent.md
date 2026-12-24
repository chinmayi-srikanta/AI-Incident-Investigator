# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion in orders service

Category: connection_pool_exhaustion

- Available database connections dropped to zero while multiple requests were waiting. (evidence: E4, E5; supported)
- Application logs show multiple errors timing out while waiting for a database connection. (evidence: E6; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path==\"/orders\"}", "start": "2026-12-23T16:35:43.432416+00:00", "end": "2026-12-23T16:38:43.432416+00:00"}
error: ValueError: Prometheus error: invalid parameter "query": 1:26: parse error: unexpected "=" in label matching, expected string

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-23T16:35:43.432416+00:00", "end": "2026-12-23T16:38:43.432416+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 2487, max 2487, last 2487
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 238, max 238, last 238
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 9, max 11, last 11
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 6355, max 6355, last 6355
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 12, max 22, last 22

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-23T16:35:43.432416+00:00", "end": "2026-12-23T16:38:43.432416+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 5, max 5, last 5

### E4 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-23T16:35:43.432416+00:00", "end": "2026-12-23T16:38:43.432416+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E5 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-23T16:35:43.432416+00:00", "end": "2026-12-23T16:38:43.432416+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 3, max 3, last 3

### E6 search_logs {"start": "2026-12-23T16:35:43.432416+00:00", "end": "2026-12-23T16:38:43.432416+00:00", "level": "ERROR", "text": null, "request_id": null}
21 matches
- {"ts": "2026-12-23T16:38:41.486243+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "2731cc0c-d6ea-4372-8e97-93e2d54145f8", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 210832}
- {"ts": "2026-12-23T16:38:41.502002+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "b67a673e-d5cf-400b-8d43-4c9b16a14991", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 210834}
- {"ts": "2026-12-23T16:38:41.579257+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "2d6980a5-847e-4760-8038-7e5545d0157d", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 210836}
