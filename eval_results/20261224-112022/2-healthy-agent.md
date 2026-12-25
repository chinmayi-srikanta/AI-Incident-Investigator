# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 search_logs {"start": "2026-12-24T12:09:26.938318+00:00", "end": "2026-12-24T12:12:26.938318+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E2 latency_summary {"start": "2026-12-24T12:09:26.938318+00:00", "end": "2026-12-24T12:12:26.938318+00:00"}
{"latency_by_path": {"/orders": {"requests": 1374, "over_1s": 0, "max_ms": 297.24}, "/checkout": {"requests": 551, "over_1s": 0, "max_ms": 275.16}}}

### E3 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T12:09:26.938318+00:00", "end": "2026-12-24T12:12:26.938318+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 547, last 547
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1384, last 1384
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E4 query_metrics {"promql": "up", "start": "2026-12-24T12:09:26.938318+00:00", "end": "2026-12-24T12:12:26.938318+00:00"}
- {"__name__": "up", "instance": "target:8001", "job": "orders"}: min 1, max 1, last 1

### E5 recent_deploys {"start": "2026-12-24T12:09:26.938318+00:00", "end": "2026-12-24T12:12:26.938318+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E6 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-24T12:09:26.938318+00:00", "end": "2026-12-24T12:12:26.938318+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 2, max 5, last 5

### E7 search_logs {"start": "2026-12-24T12:09:26.938318+00:00", "end": "2026-12-24T12:12:26.938318+00:00", "level": "WARNING", "text": null, "request_id": null}
0 matches

### E8 search_logs {"start": "2026-12-24T12:09:26.938318+00:00", "end": "2026-12-24T12:12:26.938318+00:00", "level": null, "text": "alert", "request_id": null}
0 matches
