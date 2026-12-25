# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion

Category: connection_pool_exhaustion

- Database connection pool available connections dropped to zero, connections in use reached maximum capacity, and requests began waiting for connections, resulting in connection pool timeouts and 503 errors. (evidence: E4, E5, E6, E7, E8; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T11:32:23.493125+00:00", "end": "2026-12-24T11:35:23.493125+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 search_logs {"start": "2026-12-24T11:32:23.493125+00:00", "end": "2026-12-24T11:35:23.493125+00:00", "level": "ERROR", "text": null, "request_id": null}
42 matches
- {"ts": "2026-12-24T11:35:23.295780+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "612de647-2784-4173-9ffe-71ba6ee14a3a", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 337545}
- {"ts": "2026-12-24T11:35:23.307504+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "5da40127-df4c-4339-be2c-c92a10877276", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 337547}
- {"ts": "2026-12-24T11:35:23.415724+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "2825922f-5695-440a-82de-1f786dc91293", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 337549}

### E3 latency_summary {"start": "2026-12-24T11:32:23.493125+00:00", "end": "2026-12-24T11:35:23.493125+00:00"}
{"latency_by_path": {"/orders": {"requests": 1152, "over_1s": 28, "max_ms": 3018.59}, "/checkout": {"requests": 486, "over_1s": 14, "max_ms": 3051.38}}}

### E4 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T11:32:23.493125+00:00", "end": "2026-12-24T11:35:23.493125+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 5, last 5

### E5 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-24T11:32:23.493125+00:00", "end": "2026-12-24T11:35:23.493125+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E6 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T11:32:23.493125+00:00", "end": "2026-12-24T11:35:23.493125+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 2

### E7 search_logs {"start": "2026-12-24T11:32:23.493125+00:00", "end": "2026-12-24T11:35:23.493125+00:00", "level": null, "text": "timeout", "request_id": null}
28 matches
- {"ts": "2026-12-24T11:35:20.071116+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "604e128a-b657-4d6b-964b-392963b16a9c", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 337539}
- {"ts": "2026-12-24T11:35:20.081548+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "33bab935-1e6b-40b2-85b7-e6a3ec271789", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 337541}
- {"ts": "2026-12-24T11:35:23.295780+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "612de647-2784-4173-9ffe-71ba6ee14a3a", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 337545}

### E8 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T11:32:23.493125+00:00", "end": "2026-12-24T11:35:23.493125+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 485, last 485
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 4, max 12, last 12
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1147, last 1147
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 2, max 27, last 27
