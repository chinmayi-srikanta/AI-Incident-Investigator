# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T06:25:44.964765+00:00", "end": "2026-12-24T06:28:44.964765+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1587, last 1587
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T06:25:44.964765+00:00", "end": "2026-12-24T06:28:44.964765+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 2, last 0

### E3 query_metrics {"promql": "http_request_duration_seconds_bucket{path=\"/orders\"}", "start": "2026-12-24T06:25:44.964765+00:00", "end": "2026-12-24T06:28:44.964765+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 0, max 1587, last 1587
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 0, max 992, last 992
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 0, max 1534, last 1534
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 0, max 1586, last 1586
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 0, max 1587, last 1587
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "1.0", "path": "/orders"}: min 0, max 1587, last 1587
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "10.0", "path": "/orders"}: min 0, max 1587, last 1587
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "2.0", "path": "/orders"}: min 0, max 1587, last 1587
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "3.0", "path": "/orders"}: min 0, max 1587, last 1587
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "5.0", "path": "/orders"}: min 0, max 1587, last 1587

### E4 search_logs {"start": "2026-12-24T06:25:44.964765+00:00", "end": "2026-12-24T06:28:44.964765+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E5 search_logs {"start": "2026-12-24T06:25:44.964765+00:00", "end": "2026-12-24T06:28:44.964765+00:00", "level": null, "text": null, "request_id": null}
2211 matches
- {"ts": "2026-12-24T06:28:44.780229+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "870b09da-c8af-4fa6-905d-623cf9ec1d2b", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 39.85, "error": null, "line": 268518}
- {"ts": "2026-12-24T06:28:44.782409+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "4770cf1d-2bc1-4f9b-bded-1b8dfd974064", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 20.23, "error": null, "line": 268519}
- {"ts": "2026-12-24T06:28:44.785662+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "517f2dd9-61b8-4692-995f-93376248f606", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 27.36, "error": null, "line": 268520}
