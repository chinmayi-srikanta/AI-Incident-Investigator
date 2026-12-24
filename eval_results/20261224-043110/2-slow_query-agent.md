# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T05:12:12.970005+00:00", "end": "2026-12-24T05:15:12.970005+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1100, last 1100
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T05:12:12.970005+00:00", "end": "2026-12-24T05:15:12.970005+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 498, last 498
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1100, last 1100
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 search_logs {"start": "2026-12-24T05:12:12.970005+00:00", "end": "2026-12-24T05:15:12.970005+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E4 search_logs {"start": "2026-12-24T05:12:12.970005+00:00", "end": "2026-12-24T05:15:12.970005+00:00", "level": null, "text": null, "request_id": null}
1565 matches
- {"ts": "2026-12-24T05:15:12.504827+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "6d9b0a1e-dc36-47c6-8991-3254dd77d658", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2038.02, "error": null, "line": 262132}
- {"ts": "2026-12-24T05:15:12.716217+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "3ce41e48-1c73-4fa9-9c4b-190f5459e7a4", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 6.66, "error": null, "line": 262133}
- {"ts": "2026-12-24T05:15:12.723803+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "6af20fe2-24a1-4133-96df-96ec09b61a6d", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2052.32, "error": null, "line": 262134}

### E5 query_metrics {"promql": "http_request_duration_seconds_bucket", "start": "2026-12-24T05:12:12.970005+00:00", "end": "2026-12-24T05:15:12.970005+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/checkout"}: min 0, max 498, last 498
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 0, max 1100, last 1100
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/checkout"}: min 0, max 477, last 477
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 0, max 384, last 384
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/checkout"}: min 0, max 485, last 485
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 0, max 940, last 940
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/checkout"}: min 0, max 487, last 487
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 0, max 1046, last 1046
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/checkout"}: min 0, max 488, last 488
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 0, max 1049, last 1049

### E6 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T05:12:12.970005+00:00", "end": "2026-12-24T05:15:12.970005+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3
