# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 recent_deploys {"start": "2026-12-24T10:33:10.527048+00:00", "end": "2026-12-24T10:36:10.527048+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T10:33:10.527048+00:00", "end": "2026-12-24T10:36:10.527048+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 564, last 564
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1253, last 1253
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T10:33:10.527048+00:00", "end": "2026-12-24T10:36:10.527048+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T10:33:10.527048+00:00", "end": "2026-12-24T10:36:10.527048+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E5 search_logs {"start": "2026-12-24T10:33:10.527048+00:00", "end": "2026-12-24T10:36:10.527048+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E6 search_logs {"start": "2026-12-24T10:33:10.527048+00:00", "end": "2026-12-24T10:36:10.527048+00:00", "level": "WARNING", "text": null, "request_id": null}
0 matches

### E7 query_metrics {"promql": "http_request_duration_seconds_sum", "start": "2026-12-24T10:33:10.527048+00:00", "end": "2026-12-24T10:36:10.527048+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_sum", "instance": "target:8001", "job": "orders", "path": "/checkout"}: min 0, max 50.2064, last 50.2064
- {"__name__": "http_request_duration_seconds_sum", "instance": "target:8001", "job": "orders", "path": "/orders"}: min 0, max 112.074, last 112.074
