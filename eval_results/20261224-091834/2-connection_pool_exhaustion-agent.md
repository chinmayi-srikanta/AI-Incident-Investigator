# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion in the orders service

Category: connection_pool_exhaustion

- Database pool connections waiting spiked and requests timed out waiting for an orders database connection. (evidence: E4, E5; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T10:23:10.293115+00:00", "end": "2026-12-24T10:26:10.293115+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T10:23:10.293115+00:00", "end": "2026-12-24T10:26:10.293115+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 6709, max 6789, last 6789
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 380, max 380, last 380
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 17, max 33, last 33
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 142, max 142, last 142
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 17215, max 17401, last 17401
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 37, max 57, last 57

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T10:23:10.293115+00:00", "end": "2026-12-24T10:26:10.293115+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 5

### E4 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T10:23:10.293115+00:00", "end": "2026-12-24T10:26:10.293115+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E5 search_logs {"start": "2026-12-24T10:23:10.293115+00:00", "end": "2026-12-24T10:26:10.293115+00:00", "level": "ERROR", "text": null, "request_id": null}
41 matches
- {"ts": "2026-12-24T10:26:07.003809+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "35d5cbed-2e99-4122-8d06-3ed9681446a8", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 308270}
- {"ts": "2026-12-24T10:26:10.067367+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "a8ef9a41-0feb-46e0-90e9-466a50f48558", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 308272}
- {"ts": "2026-12-24T10:26:10.169780+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "a5a37b4c-0eec-4b00-9077-fa7f8953c20a", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 308274}
