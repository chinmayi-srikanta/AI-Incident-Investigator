# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. HTTP 503 service unavailable errors on the orders service

Category: other

- The orders service experienced constant HTTP 503 errors for path /orders during the investigation time window. (evidence: E1; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T17:00:00Z", "end": "2026-12-23T17:05:00Z", "used_start": "2026-12-23T17:02:00.405019+00:00", "used_end": "2026-12-23T17:05:00+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 16508, max 18020, last 18020
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 76, max 76, last 76

### E2 search_logs {"start": "2026-12-23T17:00:00Z", "end": "2026-12-23T17:05:00Z", "level": "ERROR", "text": null, "request_id": null, "used_start": "2026-12-23T17:02:00.405019+00:00", "used_end": "2026-12-23T17:05:00+00:00"}
0 matches

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-23T17:00:00Z", "end": "2026-12-23T17:05:00Z", "used_start": "2026-12-23T17:02:00.405019+00:00", "used_end": "2026-12-23T17:05:00+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-23T17:00:00Z", "end": "2026-12-23T17:05:00Z", "used_start": "2026-12-23T17:02:00.405019+00:00", "used_end": "2026-12-23T17:05:00+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 2, max 5, last 5

### E5 query_metrics {"promql": "app_version_info", "start": "2026-12-23T17:00:00Z", "end": "2026-12-23T17:05:00Z", "used_start": "2026-12-23T17:02:00.405019+00:00", "used_end": "2026-12-23T17:05:00+00:00"}
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.0.0"}: min 1, max 1, last 1

### E6 query_metrics {"promql": "http_request_duration_seconds_sum{path=\"/orders\"}", "start": "2026-12-23T17:00:00Z", "end": "2026-12-23T17:05:00Z", "used_start": "2026-12-23T17:02:00.405019+00:00", "used_end": "2026-12-23T17:05:00+00:00"}
- {"__name__": "http_request_duration_seconds_sum", "instance": "target:8001", "job": "orders", "path": "/orders"}: min 1718.13, max 1780.1, last 1780.1

### E7 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-23T17:00:00Z", "end": "2026-12-23T17:05:00Z", "used_start": "2026-12-23T17:02:00.405019+00:00", "used_end": "2026-12-23T17:05:00+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0
