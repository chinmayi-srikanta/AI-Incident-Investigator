# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion in the orders service

Category: connection_pool_exhaustion

- The orders service experienced database connection pool timeouts, returning 503 status codes for requests. (evidence: E2, E6; supported)
- All available database pool connections were in use and requests were waiting for a connection. (evidence: E3, E4, E5; supported)

## Evidence

### E1 query_metrics {"promql": "up{job=\"orders\"}", "start": "2026-12-24T04:43:18.851854+00:00", "end": "2026-12-24T04:46:18.851854+00:00"}
- {"__name__": "up", "instance": "target:8001", "job": "orders"}: min 1, max 1, last 1

### E2 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T04:43:18.851854+00:00", "end": "2026-12-24T04:46:18.851854+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 805, last 805
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 2, max 24, last 24

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T04:43:18.851854+00:00", "end": "2026-12-24T04:46:18.851854+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 5

### E4 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-24T04:43:18.851854+00:00", "end": "2026-12-24T04:46:18.851854+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E5 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T04:43:18.851854+00:00", "end": "2026-12-24T04:46:18.851854+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E6 search_logs {"start": "2026-12-24T04:43:18.851854+00:00", "end": "2026-12-24T04:46:18.851854+00:00", "level": "ERROR", "text": null, "request_id": null}
38 matches
- {"ts": "2026-12-24T04:46:16.772212+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "efe6aa85-6fe4-431e-956e-6adb3bb0eaf5", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 251812}
- {"ts": "2026-12-24T04:46:16.987858+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "4d8c6178-2d3f-4aee-81b7-0ebf7b362a1d", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 251814}
- {"ts": "2026-12-24T04:46:18.734613+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "de6caa5e-0189-40ae-b2b7-9b4a628105c4", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 251816}
