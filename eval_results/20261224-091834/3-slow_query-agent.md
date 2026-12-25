# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 recent_deploys {"start": "2026-12-24T10:43:12.807820+00:00", "end": "2026-12-24T10:46:12.807820+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T10:43:12.807820+00:00", "end": "2026-12-24T10:46:12.807820+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1025, last 1025
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T10:43:12.807820+00:00", "end": "2026-12-24T10:46:12.807820+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E4 search_logs {"start": "2026-12-24T10:43:12.807820+00:00", "end": "2026-12-24T10:46:12.807820+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E5 query_metrics {"promql": "http_request_duration_seconds_sum{path=\"/orders\"}", "start": "2026-12-24T10:43:12.807820+00:00", "end": "2026-12-24T10:46:12.807820+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_sum", "instance": "target:8001", "job": "orders", "path": "/orders"}: min 0, max 198.526, last 198.526

### E6 search_logs {"start": "2026-12-24T10:43:12.807820+00:00", "end": "2026-12-24T10:46:12.807820+00:00", "level": null, "text": "alert", "request_id": null}
0 matches

### E7 query_metrics {"promql": "up", "start": "2026-12-24T10:43:12.807820+00:00", "end": "2026-12-24T10:46:12.807820+00:00"}
- {"__name__": "up", "instance": "target:8001", "job": "orders"}: min 1, max 1, last 1
