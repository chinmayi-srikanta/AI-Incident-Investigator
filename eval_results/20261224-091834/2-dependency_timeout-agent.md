# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeout

Category: dependency_timeout

- The orders service experienced numerous timeouts calling the payment service during checkout operations. (evidence: E4; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T10:28:05.278910+00:00", "end": "2026-12-24T10:31:05.278910+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T10:28:05.278910+00:00", "end": "2026-12-24T10:31:05.278910+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 364, last 364
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 40, last 40
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1061, last 1061
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T10:28:05.278910+00:00", "end": "2026-12-24T10:31:05.278910+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 search_logs {"start": "2026-12-24T10:28:05.278910+00:00", "end": "2026-12-24T10:31:05.278910+00:00", "level": "ERROR", "text": null, "request_id": null}
45 matches
- {"ts": "2026-12-24T10:31:03.801222+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "30f74f9a-4b53-4576-9df8-04e9ba56b183", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 310680}
- {"ts": "2026-12-24T10:31:04.127355+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "be6e14c0-0c51-426b-9025-2e9c67212bb4", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 310683}
- {"ts": "2026-12-24T10:31:05.093090+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "9817315c-0322-4863-8132-14fad35976d3", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 310687}
