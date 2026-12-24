# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T17:23:04.261340+00:00", "end": "2026-12-23T17:26:04.261340+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 26457, max 27842, last 27842
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 121, max 121, last 121

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-23T17:23:04.261340+00:00", "end": "2026-12-23T17:26:04.261340+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 1

### E3 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-23T17:23:04.261340+00:00", "end": "2026-12-23T17:26:04.261340+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 2, max 5, last 4

### E4 search_logs {"start": "2026-12-23T17:23:04.261340+00:00", "end": "2026-12-23T17:26:04.261340+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E5 search_logs {"start": "2026-12-23T17:23:04.261340+00:00", "end": "2026-12-23T17:26:04.261340+00:00", "level": "WARNING", "text": null, "request_id": null}
0 matches

### E6 search_logs {"start": "2026-12-23T17:23:04.261340+00:00", "end": "2026-12-23T17:26:04.261340+00:00", "level": null, "text": "503", "request_id": null}
12 matches
- {"ts": "2026-12-23T17:25:09.885651+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "46335033-6c96-49ef-be6d-405481d1ad71", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 39.43, "error": null, "line": 241818}
- {"ts": "2026-12-23T17:25:24.158503+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "a20faf87-6a8b-4f8b-86fb-ad4a006d5090", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 75.11, "error": null, "line": 241979}
- {"ts": "2026-12-23T17:25:42.503884+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "74f0ed7f-33d9-4cee-b24a-cb60dd7b58d7", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 11.14, "error": null, "line": 242178}

### E7 query_metrics {"promql": "http_request_duration_seconds_bucket", "start": "2026-12-23T17:23:04.261340+00:00", "end": "2026-12-23T17:26:04.261340+00:00"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/checkout"}: min 11456, max 12052, last 12052
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 26578, max 27963, last 27963
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/checkout"}: min 11124, max 11648, last 11648
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 12593, max 12926, last 12926
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/checkout"}: min 11338, max 11913, last 11913
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 24244, max 25482, last 25482
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/checkout"}: min 11381, max 11974, last 11974
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 26090, max 27472, last 27472
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/checkout"}: min 11389, max 11982, last 11982
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 26106, max 27488, last 27488
