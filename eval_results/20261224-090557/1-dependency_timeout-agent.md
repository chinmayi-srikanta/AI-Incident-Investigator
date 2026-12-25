# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeouts

Category: dependency_timeout

- Calls to the payment dependency timed out after 2 seconds, causing 504 errors on checkout requests. (evidence: E4, E5, E6; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T09:07:45.005941+00:00", "end": "2026-12-24T09:10:45.005941+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T09:07:45.005941+00:00", "end": "2026-12-24T09:10:45.005941+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T09:07:45.005941+00:00", "end": "2026-12-24T09:10:45.005941+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T09:07:45.005941+00:00", "end": "2026-12-24T09:10:45.005941+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 404, last 404
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 3, max 44, last 44
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1066, last 1066

### E5 search_logs {"start": "2026-12-24T09:07:45.005941+00:00", "end": "2026-12-24T09:10:45.005941+00:00", "level": "ERROR", "text": null, "request_id": null}
44 matches
- {"ts": "2026-12-24T09:10:42.042931+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "9b84bf42-c9e4-4d6b-ba28-65de66a5553d", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 285449}
- {"ts": "2026-12-24T09:10:43.606838+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "f80809d1-37d7-418a-918c-3ef56d4eca59", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 285456}
- {"ts": "2026-12-24T09:10:43.863864+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "56b0c45e-fe4f-4a74-8272-850125d1cad4", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 285460}

### E6 service_deps {}
{"dependencies": [{"service": "orders", "depends_on": "orders-db", "type": "PostgreSQL database", "used_by": ["GET /orders", "POST /checkout"]}, {"service": "orders", "depends_on": "payments", "type": "HTTP service", "used_by": ["POST /checkout"], "timeout_seconds": 2}]}
