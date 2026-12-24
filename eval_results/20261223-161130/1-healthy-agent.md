# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T16:41:14.018770+00:00", "end": "2026-12-23T16:44:14.018770+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 7510, max 9029, last 9029
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 34, max 34, last 34

### E2 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-23T16:41:14.018770+00:00", "end": "2026-12-23T16:44:14.018770+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 1

### E3 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-23T16:41:14.018770+00:00", "end": "2026-12-23T16:44:14.018770+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E4 search_logs {"start": "2026-12-23T16:41:14.018770+00:00", "end": "2026-12-23T16:44:14.018770+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E5 search_logs {"start": "2026-12-23T16:41:14.018770+00:00", "end": "2026-12-23T16:44:14.018770+00:00", "level": null, "text": null, "request_id": null}
2105 matches
- {"ts": "2026-12-23T16:44:13.855958+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "2f644470-fbee-4751-bfc1-83c4937d2a8c", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 21.94, "error": null, "line": 214660}
- {"ts": "2026-12-23T16:44:13.869710+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "fdd66df1-aafa-4efd-bab9-031cc2467bdf", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 85.88, "error": null, "line": 214661}
- {"ts": "2026-12-23T16:44:13.889351+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "452ac778-844d-4164-9c2d-bdfe099aa2a5", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 53.31, "error": null, "line": 214662}

### E6 query_metrics {"promql": "app_version_info", "start": "2026-12-23T16:41:14.018770+00:00", "end": "2026-12-23T16:44:14.018770+00:00"}
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.0.0"}: min 1, max 1, last 1
