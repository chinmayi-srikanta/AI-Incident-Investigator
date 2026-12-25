# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion

Category: connection_pool_exhaustion

- The database connection pool reached its capacity of 5 connections in use, resulting in timeouts waiting for an orders database connection. (evidence: E3, E4; supported)
- Requests failed with 503 Service Unavailable due to database connection pool timeouts. (evidence: E2, E4; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T11:59:23.867789+00:00", "end": "2026-12-24T12:02:23.867789+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T11:59:23.867789+00:00", "end": "2026-12-24T12:02:23.867789+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 500, last 500
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 13, last 13
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1108, last 1108
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 23, last 23

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T11:59:23.867789+00:00", "end": "2026-12-24T12:02:23.867789+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 5

### E4 search_logs {"start": "2026-12-24T11:59:23.867789+00:00", "end": "2026-12-24T12:02:23.867789+00:00", "level": "ERROR", "text": null, "request_id": null}
42 matches
- {"ts": "2026-12-24T12:02:23.602832+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "b6375b91-5684-48a7-a820-b13fe5c665ee", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 355617}
- {"ts": "2026-12-24T12:02:23.715084+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "f244e700-d9ee-49c8-b88f-33bff743dd60", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 355619}
- {"ts": "2026-12-24T12:02:23.731704+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "fb14eb7b-c0d9-4d40-a649-f80366033bea", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 355621}

### E5 latency_summary {"start": "2026-12-24T11:59:23.867789+00:00", "end": "2026-12-24T12:02:23.867789+00:00"}
{"latency_by_path": {"/orders": {"requests": 1110, "over_1s": 29, "max_ms": 3069.51}, "/checkout": {"requests": 498, "over_1s": 13, "max_ms": 3058.8}}}
