# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T09:42:13.382574+00:00", "end": "2026-12-24T09:45:13.382574+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1268, last 1268
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E2 query_metrics {"promql": "db_pool_connections_in_use{,path==\"\"}", "start": "2026-12-24T09:42:13.382574+00:00", "end": "2026-12-24T09:45:13.382574+00:00"}
error: ValueError: Prometheus error: invalid parameter "query": 1:28: parse error: unexpected "," in label matching, expected identifier or "}"

### E3 search_logs {"start": "2026-12-24T09:42:13.382574+00:00", "end": "2026-12-24T09:45:13.382574+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E4 recent_deploys {"start": "2026-12-24T09:42:13.382574+00:00", "end": "2026-12-24T09:45:13.382574+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E5 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T09:42:13.382574+00:00", "end": "2026-12-24T09:45:13.382574+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 2, last 0

### E6 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-24T09:42:13.382574+00:00", "end": "2026-12-24T09:45:13.382574+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 3, max 5, last 5

### E7 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T09:42:13.382574+00:00", "end": "2026-12-24T09:45:13.382574+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E8 search_logs {"start": "2026-12-24T09:42:13.382574+00:00", "end": "2026-12-24T09:45:13.382574+00:00", "level": "WARNING", "text": null, "request_id": null}
0 matches
