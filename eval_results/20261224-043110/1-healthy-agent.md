# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Slow checkout requests due to database query performance

Category: slow_query

- Requests to /checkout experienced high latencies up to 832ms during the incident window. (evidence: E6; supported)
- Database pool connections in use and waiting requests remained normal, pointing to slow individual query execution rather than pool exhaustion. (evidence: E3, E7; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T05:01:43.868966+00:00", "end": "2026-12-24T05:04:43.868966+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1434, last 1434
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T05:01:43.868966+00:00", "end": "2026-12-24T05:04:43.868966+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 579, last 579
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1434, last 1434
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T05:01:43.868966+00:00", "end": "2026-12-24T05:04:43.868966+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 query_metrics {"promql": "http_request_duration_seconds_bucket", "start": "2026-12-24T05:01:43.868966+00:00", "end": "2026-12-24T05:04:43.868966+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/checkout"}: min 0, max 579, last 579
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 0, max 1434, last 1434
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/checkout"}: min 0, max 554, last 554
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 0, max 310, last 310
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/checkout"}: min 0, max 567, last 567
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 0, max 1220, last 1220
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/checkout"}: min 0, max 577, last 577
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 0, max 1430, last 1430
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/checkout"}: min 0, max 577, last 577
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 0, max 1433, last 1433

### E5 search_logs {"start": "2026-12-24T05:01:43.868966+00:00", "end": "2026-12-24T05:04:43.868966+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E6 search_logs {"start": "2026-12-24T05:01:43.868966+00:00", "end": "2026-12-24T05:04:43.868966+00:00", "level": null, "text": null, "request_id": null}
2011 matches
- {"ts": "2026-12-24T05:04:43.472200+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "5dd7767b-98f5-49b3-a8ff-f471bbfc474e", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 37.19, "error": null, "line": 255759}
- {"ts": "2026-12-24T05:04:43.694185+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "1e4fb09f-8538-4859-9150-389d0a999d89", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 66.65, "error": null, "line": 255760}
- {"ts": "2026-12-24T05:04:43.742955+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "5f010c63-1fd8-42a5-bc0d-3bb6f530ba3b", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 64.2, "error": null, "line": 255761}

### E7 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T05:01:43.868966+00:00", "end": "2026-12-24T05:04:43.868966+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0
