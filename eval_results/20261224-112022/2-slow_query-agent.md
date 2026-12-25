# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Slow database queries for GET /orders

Category: slow_query

- Requests to the /orders path experienced elevated latencies up to 2.16 seconds, with multiple requests taking over 1 second. (evidence: E3; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T11:54:22.630399+00:00", "end": "2026-12-24T11:57:22.630399+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 search_logs {"start": "2026-12-24T11:54:22.630399+00:00", "end": "2026-12-24T11:57:22.630399+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E3 latency_summary {"start": "2026-12-24T11:54:22.630399+00:00", "end": "2026-12-24T11:57:22.630399+00:00"}
{"latency_by_path": {"/checkout": {"requests": 494, "over_1s": 0, "max_ms": 190.59}, "/orders": {"requests": 1147, "over_1s": 57, "max_ms": 2160.65}}}

### E4 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T11:54:22.630399+00:00", "end": "2026-12-24T11:57:22.630399+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 499, last 499
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1164, last 1164
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E5 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T11:54:22.630399+00:00", "end": "2026-12-24T11:57:22.630399+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E6 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T11:54:22.630399+00:00", "end": "2026-12-24T11:57:22.630399+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E7 search_logs {"start": "2026-12-24T11:54:22.630399+00:00", "end": "2026-12-24T11:57:22.630399+00:00", "level": null, "text": null, "request_id": null}
1641 matches
- {"ts": "2026-12-24T11:57:22.068317+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "72a9963f-2a60-41cc-a39b-3e92744d7592", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2046.03, "error": null, "line": 352752}
- {"ts": "2026-12-24T11:57:22.152364+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "069d16a2-bcf3-49f4-b017-51c6145f8f3d", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 43.65, "error": null, "line": 352753}
- {"ts": "2026-12-24T11:57:22.371338+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "7593d997-27cc-4af5-818a-cfd9affabd3e", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 15.94, "error": null, "line": 352754}

### E8 service_deps {}
{"dependencies": [{"service": "orders", "depends_on": "orders-db", "type": "PostgreSQL database", "used_by": ["GET /orders", "POST /checkout"]}, {"service": "orders", "depends_on": "payments", "type": "HTTP service", "used_by": ["POST /checkout"], "timeout_seconds": 2}]}

### E9 query_metrics {"promql": "http_request_duration_seconds_bucket{path=\"/orders\"}", "start": "2026-12-24T11:54:22.630399+00:00", "end": "2026-12-24T11:57:22.630399+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 0, max 481, last 481
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 0, max 1105, last 1105
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 0, max 1110, last 1110
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 0, max 1110, last 1110
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "1.0", "path": "/orders"}: min 0, max 1110, last 1110
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "2.0", "path": "/orders"}: min 0, max 1110, last 1110
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "3.0", "path": "/orders"}: min 0, max 1164, last 1164
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "5.0", "path": "/orders"}: min 0, max 1164, last 1164
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "10.0", "path": "/orders"}: min 0, max 1164, last 1164
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 0, max 1164, last 1164
