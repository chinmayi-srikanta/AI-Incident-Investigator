# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Slow requests on the /orders path

Category: slow_query

- Requests to /orders take consistently over 2 seconds to complete. (evidence: E6; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T04:38:01.920686+00:00", "end": "2026-12-24T04:41:01.920686+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1077, last 1077

### E2 query_metrics {"promql": "db_pool_connections_in_use{job=\"orders\"}", "start": "2026-12-24T04:38:01.920686+00:00", "end": "2026-12-24T04:41:01.920686+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 2

### E3 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T04:38:01.920686+00:00", "end": "2026-12-24T04:41:01.920686+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 518, last 518
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1077, last 1077

### E4 query_metrics {"promql": "http_request_duration_seconds_bucket", "start": "2026-12-24T04:38:01.920686+00:00", "end": "2026-12-24T04:41:01.920686+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/checkout"}: min 0, max 518, last 518
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 0, max 1077, last 1077
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/checkout"}: min 0, max 494, last 494
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 0, max 273, last 273
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/checkout"}: min 0, max 508, last 508
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 0, max 912, last 912
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/checkout"}: min 0, max 510, last 510
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 0, max 1030, last 1030
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/checkout"}: min 0, max 513, last 513
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 0, max 1031, last 1031

### E5 search_logs {"start": "2026-12-24T04:38:01.920686+00:00", "end": "2026-12-24T04:41:01.920686+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E6 search_logs {"start": "2026-12-24T04:38:01.920686+00:00", "end": "2026-12-24T04:41:01.920686+00:00", "level": null, "text": null, "request_id": null}
1556 matches
- {"ts": "2026-12-24T04:41:00.034781+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "eb886709-a449-4214-aa0f-1f879450dcca", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 18.88, "error": null, "line": 249355}
- {"ts": "2026-12-24T04:41:00.098743+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "26dbbfe7-5cff-4d5e-a4b2-ccb1760faa97", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2089.18, "error": null, "line": 249356}
- {"ts": "2026-12-24T04:41:01.038023+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "42d16fc3-4820-4895-a4db-e29138dcf708", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2058.8, "error": null, "line": 249357}
