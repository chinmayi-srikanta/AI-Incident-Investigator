# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion

Category: connection_pool_exhaustion

- The orders service logs show multiple database connection pool timeouts waiting for an orders database connection. (evidence: E4; supported)
- Database pool connections in use metric reaches the maximum capacity (5 connections). (evidence: E3; supported)
- HTTP 503 errors start appearing due to database connection pool timeouts. (evidence: E2, E4; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T09:30:25.916148+00:00", "end": "2026-12-24T09:33:25.916148+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T09:30:25.916148+00:00", "end": "2026-12-24T09:33:25.916148+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 426, last 426
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 2, max 13, last 13
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 955, last 955
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 1, max 26, last 26

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T09:30:25.916148+00:00", "end": "2026-12-24T09:33:25.916148+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 5

### E4 search_logs {"start": "2026-12-24T09:30:25.916148+00:00", "end": "2026-12-24T09:33:25.916148+00:00", "level": "ERROR", "text": null, "request_id": null}
39 matches
- {"ts": "2026-12-24T09:33:22.739060+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "6b86ce06-0b45-4743-aac9-e497913722c7", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 294015}
- {"ts": "2026-12-24T09:33:22.817793+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "6ec094f1-baaa-4491-a363-61f90f90edb7", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 294017}
- {"ts": "2026-12-24T09:33:22.836520+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "5ac22472-728d-4d7a-ad8a-cee9779041a6", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 294019}
