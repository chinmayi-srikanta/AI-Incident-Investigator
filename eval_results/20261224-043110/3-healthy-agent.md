# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T06:46:09Z", "end": "2026-12-24T06:49:09Z", "used_start": "2026-12-24T06:46:09.896386+00:00", "used_end": "2026-12-24T06:49:09+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1465, last 1465
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T06:46:09Z", "end": "2026-12-24T06:49:09Z", "used_start": "2026-12-24T06:46:09.896386+00:00", "used_end": "2026-12-24T06:49:09+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 1

### E3 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T06:46:09Z", "end": "2026-12-24T06:49:09Z", "used_start": "2026-12-24T06:46:09.896386+00:00", "used_end": "2026-12-24T06:49:09+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E4 query_metrics {"promql": "http_request_duration_seconds_sum", "start": "2026-12-24T06:46:09Z", "end": "2026-12-24T06:49:09Z", "used_start": "2026-12-24T06:46:09.896386+00:00", "used_end": "2026-12-24T06:49:09+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_sum", "instance": "target:8001", "job": "orders", "path": "/checkout"}: min 0, max 54.4788, last 54.4788
- {"__name__": "http_request_duration_seconds_sum", "instance": "target:8001", "job": "orders", "path": "/orders"}: min 0, max 39.7941, last 39.7941

### E5 query_metrics {"promql": "http_request_duration_seconds_count", "start": "2026-12-24T06:46:09Z", "end": "2026-12-24T06:49:09Z", "used_start": "2026-12-24T06:46:09.896386+00:00", "used_end": "2026-12-24T06:49:09+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_count", "instance": "target:8001", "job": "orders", "path": "/checkout"}: min 0, max 647, last 647
- {"__name__": "http_request_duration_seconds_count", "instance": "target:8001", "job": "orders", "path": "/orders"}: min 0, max 1465, last 1465

### E6 search_logs {"start": "2026-12-24T06:46:09.896386+00:00", "end": "2026-12-24T06:49:09.896386+00:00", "level": null, "text": "slow", "request_id": null}
0 matches

### E7 search_logs {"start": "2026-12-24T06:46:09.896386+00:00", "end": "2026-12-24T06:49:09.896386+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E8 search_logs {"start": "2026-12-24T06:46:09.896386+00:00", "end": "2026-12-24T06:49:09.896386+00:00", "level": null, "text": null, "request_id": null}
2156 matches
- {"ts": "2026-12-24T06:49:09.369510+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "a909ac75-a43b-426e-a152-de4b217a4f3f", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 19.25, "error": null, "line": 282409}
- {"ts": "2026-12-24T06:49:09.569296+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "1093b626-f3d8-453b-873d-e0ed8e54f3b5", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 44.41, "error": null, "line": 282410}
- {"ts": "2026-12-24T06:49:09.835186+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "fafb7aae-1837-47ef-b907-60a5aa6fbea2", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 311.78, "error": null, "line": 282411}
