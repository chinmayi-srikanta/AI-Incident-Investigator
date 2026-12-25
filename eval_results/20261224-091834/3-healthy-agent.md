# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 recent_deploys {"start": "2026-12-24T10:58:40.897005+00:00", "end": "2026-12-24T11:01:40.897005+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T10:58:40.897005+00:00", "end": "2026-12-24T11:01:40.897005+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 485, last 485
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1265, last 1265
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T10:58:40.897005+00:00", "end": "2026-12-24T11:01:40.897005+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-24T10:58:40.897005+00:00", "end": "2026-12-24T11:01:40.897005+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 2, max 5, last 5

### E5 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T10:58:40.897005+00:00", "end": "2026-12-24T11:01:40.897005+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E6 search_logs {"start": "2026-12-24T10:58:40.897005+00:00", "end": "2026-12-24T11:01:40.897005+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E7 search_logs {"start": "2026-12-24T10:58:40.897005+00:00", "end": "2026-12-24T11:01:40.897005+00:00", "level": "WARNING", "text": null, "request_id": null}
0 matches

### E8 query_metrics {"promql": "up", "start": "2026-12-24T10:58:40.897005+00:00", "end": "2026-12-24T11:01:40.897005+00:00"}
- {"__name__": "up", "instance": "target:8001", "job": "orders"}: min 1, max 1, last 1
