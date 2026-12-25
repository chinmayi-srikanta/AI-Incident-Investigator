# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion

Category: connection_pool_exhaustion

- The orders service experienced database connection pool timeouts, resulting in 503 errors and error logs indicating timed out waiting for an orders database connection. (evidence: E2, E4; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T12:24:52.210826+00:00", "end": "2026-12-24T12:27:52.210826+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T12:24:52.210826+00:00", "end": "2026-12-24T12:27:52.210826+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 368, last 368
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 13, last 13
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 851, last 851
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 26, last 26

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T12:24:52.210826+00:00", "end": "2026-12-24T12:27:52.210826+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 5

### E4 search_logs {"start": "2026-12-24T12:24:52.210826+00:00", "end": "2026-12-24T12:27:52.210826+00:00", "level": "ERROR", "text": null, "request_id": null}
40 matches
- {"ts": "2026-12-24T12:27:49.005444+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "06d21d1d-bf2a-4da5-86a9-71309cd16fdb", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 369574}
- {"ts": "2026-12-24T12:27:49.132907+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "798b9228-ec5b-4182-ad39-abc76fea817b", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 369576}
- {"ts": "2026-12-24T12:27:52.174434+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "02ab6e2d-c3bf-41e2-bd6f-fd6d49a203c4", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 369578}

### E5 latency_summary {"start": "2026-12-24T12:24:52.210826+00:00", "end": "2026-12-24T12:27:52.210826+00:00"}
{"latency_by_path": {"/orders": {"requests": 865, "over_1s": 27, "max_ms": 3123.68}, "/checkout": {"requests": 372, "over_1s": 13, "max_ms": 3186.53}}}
