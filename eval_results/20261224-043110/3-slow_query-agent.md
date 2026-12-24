# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Slow requests on the /orders endpoint

Category: slow_query

- Requests to the /orders path in the orders service take around 2 seconds to complete. (evidence: E5; supported)
- HTTP request duration metrics show that requests to /orders are taking longer than normal. (evidence: E3; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T06:35:49.912849+00:00", "end": "2026-12-24T06:38:49.912849+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1254, last 1254
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T06:35:49.912849+00:00", "end": "2026-12-24T06:38:49.912849+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E3 query_metrics {"promql": "http_request_duration_seconds_bucket", "start": "2026-12-24T06:35:49.912849+00:00", "end": "2026-12-24T06:38:49.912849+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/checkout"}: min 0, max 565, last 565
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 0, max 1254, last 1254
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/checkout"}: min 0, max 475, last 475
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 0, max 1008, last 1008
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/checkout"}: min 0, max 519, last 519
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 0, max 1201, last 1201
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/checkout"}: min 0, max 553, last 553
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 0, max 1201, last 1201
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/checkout"}: min 0, max 563, last 563
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 0, max 1201, last 1201

### E4 search_logs {"start": "2026-12-24T06:35:49.912849+00:00", "end": "2026-12-24T06:38:49.912849+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E5 search_logs {"start": "2026-12-24T06:35:49.912849+00:00", "end": "2026-12-24T06:38:49.912849+00:00", "level": null, "text": null, "request_id": null}
1770 matches
- {"ts": "2026-12-24T06:38:47.829014+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "e467448e-a181-4665-bb02-3759714adf9f", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2024.66, "error": null, "line": 276031}
- {"ts": "2026-12-24T06:38:48.897888+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "854bef0a-a25e-4678-b834-7dbf75e993b5", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2025.78, "error": null, "line": 276032}
- {"ts": "2026-12-24T06:38:49.605943+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "bee7a0d1-0d61-43de-be1b-1426a12148a1", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2021.48, "error": null, "line": 276033}

### E6 query_metrics {"promql": "http_request_duration_seconds_sum{path=\"/orders\"}", "start": "2026-12-24T06:35:49.912849+00:00", "end": "2026-12-24T06:38:49.912849+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_sum", "instance": "target:8001", "job": "orders", "path": "/orders"}: min 0, max 145.16, last 145.16

### E7 query_metrics {"promql": "http_request_duration_seconds_count{path=\"/orders\"}", "start": "2026-12-24T06:35:49.912849+00:00", "end": "2026-12-24T06:38:49.912849+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_count", "instance": "target:8001", "job": "orders", "path": "/orders"}: min 0, max 1254, last 1254

### E8 query_metrics {"promql": "app_version_info", "start": "2026-12-24T06:35:49.912849+00:00", "end": "2026-12-24T06:38:49.912849+00:00"}
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.0.0"}: min 1, max 1, last 1
