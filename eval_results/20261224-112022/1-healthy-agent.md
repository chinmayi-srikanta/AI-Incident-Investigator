# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 recent_deploys {"start": "2026-12-24T11:42:33.169479+00:00", "end": "2026-12-24T11:45:33.169479+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 search_logs {"start": "2026-12-24T11:42:33.169479+00:00", "end": "2026-12-24T11:45:33.169479+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E3 latency_summary {"start": "2026-12-24T11:42:33.169479+00:00", "end": "2026-12-24T11:45:33.169479+00:00"}
{"latency_by_path": {"/checkout": {"requests": 643, "over_1s": 0, "max_ms": 135.73}, "/orders": {"requests": 1516, "over_1s": 0, "max_ms": 145.72}}}

### E4 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T11:42:33.169479+00:00", "end": "2026-12-24T11:45:33.169479+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 643, last 643
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1510, last 1510
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E5 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T11:42:33.169479+00:00", "end": "2026-12-24T11:45:33.169479+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 2

### E6 query_metrics {"promql": "up", "start": "2026-12-24T11:42:33.169479+00:00", "end": "2026-12-24T11:45:33.169479+00:00"}
- {"__name__": "up", "instance": "target:8001", "job": "orders"}: min 1, max 1, last 1

### E7 search_logs {"start": "2026-12-24T11:42:33.169479+00:00", "end": "2026-12-24T11:45:33.169479+00:00", "level": "WARNING", "text": null, "request_id": null}
0 matches
