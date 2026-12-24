# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Slow requests to the /orders path

Category: slow_query

- Requests to the /orders path are taking over 2 seconds to complete as seen in the logs and duration metrics bucket. (evidence: E6, E7; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T17:12:21.181259+00:00", "end": "2026-12-23T17:15:21.181259+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 22043, max 23320, last 23320
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 76, max 76, last 76

### E2 query_metrics {"promql": "app_version_info", "start": "2026-12-23T17:12:21.181259+00:00", "end": "2026-12-23T17:15:21.181259+00:00"}
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.0.0"}: min 1, max 1, last 1

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-23T17:12:21.181259+00:00", "end": "2026-12-23T17:15:21.181259+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E4 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-23T17:12:21.181259+00:00", "end": "2026-12-23T17:15:21.181259+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E5 search_logs {"start": "2026-12-23T17:12:21.181259+00:00", "end": "2026-12-23T17:15:21.181259+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E6 search_logs {"start": "2026-12-23T17:12:21.181259+00:00", "end": "2026-12-23T17:15:21.181259+00:00", "level": null, "text": null, "request_id": null}
1799 matches
- {"ts": "2026-12-23T17:15:20.155387+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "2e71c076-4f19-4a95-a789-d19c989c1d9c", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2061.24, "error": null, "line": 235780}
- {"ts": "2026-12-23T17:15:20.677315+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "5927a27a-2edc-446a-893f-001bd9e5aacd", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2022.23, "error": null, "line": 235781}
- {"ts": "2026-12-23T17:15:20.884195+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "0e0c42d4-6bab-474b-8f20-2676c5579583", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 4.15, "error": null, "line": 235782}

### E7 query_metrics {"promql": "http_request_duration_seconds_bucket{path=\"/orders\"}", "start": "2026-12-23T17:12:21.181259+00:00", "end": "2026-12-23T17:15:21.181259+00:00"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 22119, max 23396, last 23396
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 10108, max 10991, last 10991
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 20134, max 21356, last 21356
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 21778, max 23000, last 23000
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 21793, max 23015, last 23015
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "1.0", "path": "/orders"}: min 21803, max 23025, last 23025
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "10.0", "path": "/orders"}: min 22119, max 23396, last 23396
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "2.0", "path": "/orders"}: min 21806, max 23028, last 23028
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "3.0", "path": "/orders"}: min 22039, max 23316, last 23316
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "5.0", "path": "/orders"}: min 22119, max 23396, last 23396
