# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** failed

No causes listed.

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path==\"/orders\"}", "start": "2026-12-23T16:51:30.950442+00:00", "end": "2026-12-23T16:54:30.950442+00:00"}
error: ValueError: Prometheus error: invalid parameter "query": 1:26: parse error: unexpected "=" in label matching, expected string

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-23T16:51:30.950442+00:00", "end": "2026-12-23T16:54:30.950442+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E3 query_metrics {"promql": "app_version_info", "start": "2026-12-23T16:51:30.950442+00:00", "end": "2026-12-23T16:54:30.950442+00:00"}
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.0.0"}: min 1, max 1, last 1

### E4 search_logs {"start": "2026-12-23T16:51:30.950442+00:00", "end": "2026-12-23T16:54:30.950442+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E5 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T16:51:30.950442+00:00", "end": "2026-12-23T16:54:30.950442+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 12514, max 13634, last 13634
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 34, max 34, last 34

### E6 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-23T16:51:30.950442+00:00", "end": "2026-12-23T16:54:30.950442+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E7 search_logs {"start": "2026-12-23T16:51:30.950442+00:00", "end": "2026-12-23T16:54:30.950442+00:00", "level": null, "text": null, "request_id": null}
1644 matches
- {"ts": "2026-12-23T16:54:29.010285+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "826c8405-586f-4f72-bbd9-060d3c4ab913", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2043.14, "error": null, "line": 221518}
- {"ts": "2026-12-23T16:54:29.691392+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "efd172b5-1b1d-4fb1-aec6-5ae2a498415e", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2057.21, "error": null, "line": 221519}
- {"ts": "2026-12-23T16:54:30.047035+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "5c5dbb2e-ce10-4d9b-8a1e-c3f3a94c008a", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2076.67, "error": null, "line": 221520}
