# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion in the orders service

Category: connection_pool_exhaustion

- Database pool available connections dropped to zero and requests waiting for connections increased significantly, coinciding with HTTP 503 errors. (evidence: E1, E3, E4; supported)
- Error logs show repeated timeouts waiting for an orders database connection. (evidence: E5; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T17:10:38Z", "end": "2026-12-23T17:20:38Z", "used_start": "2026-12-23T17:17:38.139624+00:00", "used_end": "2026-12-23T17:20:38+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 24260, max 25443, last 25443
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 76, max 103, last 103

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-23T17:10:38Z", "end": "2026-12-23T17:20:38Z", "used_start": "2026-12-23T17:17:38.139624+00:00", "used_end": "2026-12-23T17:20:38+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 5

### E3 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-23T17:10:38Z", "end": "2026-12-23T17:20:38Z", "used_start": "2026-12-23T17:17:38.139624+00:00", "used_end": "2026-12-23T17:20:38+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 0, max 4, last 0

### E4 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-23T17:10:38Z", "end": "2026-12-23T17:20:38Z", "used_start": "2026-12-23T17:17:38.139624+00:00", "used_end": "2026-12-23T17:20:38+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E5 search_logs {"start": "2026-12-23T17:17:38Z", "end": "2026-12-23T17:20:38Z", "level": "ERROR", "text": null, "request_id": null, "used_start": "2026-12-23T17:17:38.139624+00:00", "used_end": "2026-12-23T17:20:38+00:00"}
40 matches
- {"ts": "2026-12-23T17:20:34.936878+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "dccab4b8-8690-492a-aee5-0a31700a4532", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 238916}
- {"ts": "2026-12-23T17:20:35.074314+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "9b2945e2-7738-428d-a75d-069eccf0797a", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 238918}
- {"ts": "2026-12-23T17:20:37.746203+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "b25d048f-2771-487d-9ab9-e46909f136ec", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 238920}
