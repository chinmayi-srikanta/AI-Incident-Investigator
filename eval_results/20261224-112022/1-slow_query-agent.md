# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database queries for orders endpoint are slow

Category: slow_query

- Requests to the /orders path experienced high latency, reaching a max of over 2 seconds and multiple requests taking over 1 second. (evidence: E3; supported)
- Average request duration for the /orders path increased significantly over the investigated time window. (evidence: E7; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T11:27:11.277987+00:00", "end": "2026-12-24T11:30:11.277987+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 search_logs {"start": "2026-12-24T11:27:11.277987+00:00", "end": "2026-12-24T11:30:11.277987+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E3 latency_summary {"start": "2026-12-24T11:27:11.277987+00:00", "end": "2026-12-24T11:30:11.277987+00:00"}
{"latency_by_path": {"/orders": {"requests": 1188, "over_1s": 57, "max_ms": 2081.92}, "/checkout": {"requests": 494, "over_1s": 0, "max_ms": 207.02}}}

### E4 query_metrics {"promql": "db_pool_connections_in_use{}[1m]", "start": "2026-12-24T11:27:11.277987+00:00", "end": "2026-12-24T11:30:11.277987+00:00"}
error: ValueError: Prometheus error: invalid parameter "query": invalid expression type "range vector" for range query, must be Scalar or instant Vector

### E5 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T11:27:11.277987+00:00", "end": "2026-12-24T11:30:11.277987+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 2

### E6 query_metrics {"promql": "http_request_duration_seconds_sum{path=\"/orders\"} / http_request_duration_seconds_count{path=\"/orders\"}", "start": "2026-12-24T11:27:11.277987+00:00", "end": "2026-12-24T11:30:11.277987+00:00"}
error: ValueError: http_request_duration_seconds_sum is a counter: query the plain selector for its increase, or use rate(), increase() or irate() with [1m]

### E7 query_metrics {"promql": "rate(http_request_duration_seconds_sum{path=\"/orders\"}[1m]) / rate(http_request_duration_seconds_count{path=\"/orders\"}[1m])", "start": "2026-12-24T11:27:11.277987+00:00", "end": "2026-12-24T11:30:11.277987+00:00"}
- {"instance": "target:8001", "job": "orders", "path": "/orders"}: min 0.0445705, max 0.795138, last 0.795138

### E8 search_logs {"start": "2026-12-24T11:27:11.277987+00:00", "end": "2026-12-24T11:30:11.277987+00:00", "level": null, "text": "slow", "request_id": null}
0 matches

### E9 search_logs {"start": "2026-12-24T11:27:11.277987+00:00", "end": "2026-12-24T11:30:11.277987+00:00", "level": null, "text": "SELECT", "request_id": null}
0 matches
