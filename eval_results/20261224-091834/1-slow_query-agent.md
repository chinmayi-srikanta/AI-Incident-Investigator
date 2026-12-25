# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 recent_deploys {"start": "2026-12-24T09:25:19.863221+00:00", "end": "2026-12-24T09:28:19.863221+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T09:25:19.863221+00:00", "end": "2026-12-24T09:28:19.863221+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 449, last 449
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1041, last 1041

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T09:25:19.863221+00:00", "end": "2026-12-24T09:28:19.863221+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E4 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-24T09:25:19.863221+00:00", "end": "2026-12-24T09:28:19.863221+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E5 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T09:25:19.863221+00:00", "end": "2026-12-24T09:28:19.863221+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E6 search_logs {"start": "2026-12-24T09:25:19.863221+00:00", "end": "2026-12-24T09:28:19.863221+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E7 query_metrics {"promql": "http_request_duration_seconds_bucket", "start": "2026-12-24T09:25:19.863221+00:00", "end": "2026-12-24T09:28:19.863221+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/checkout"}: min 0, max 106, last 106
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/checkout"}: min 0, max 309, last 309
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/checkout"}: min 0, max 447, last 447
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/checkout"}: min 0, max 449, last 449
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "1.0", "path": "/checkout"}: min 0, max 449, last 449
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "2.0", "path": "/checkout"}: min 0, max 449, last 449
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "3.0", "path": "/checkout"}: min 0, max 449, last 449
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "5.0", "path": "/checkout"}: min 0, max 449, last 449
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "10.0", "path": "/checkout"}: min 0, max 449, last 449
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/checkout"}: min 0, max 449, last 449
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 0, max 212, last 212
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 0, max 657, last 657
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 0, max 990, last 990
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 0, max 990, last 990
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "1.0", "path": "/orders"}: min 0, max 990, last 990
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "2.0", "path": "/orders"}: min 0, max 990, last 990
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "3.0", "path": "/orders"}: min 0, max 1041, last 1041
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "5.0", "path": "/orders"}: min 0, max 1041, last 1041
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "10.0", "path": "/orders"}: min 0, max 1041, last 1041
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 0, max 1041, last 1041

### E8 search_logs {"start": "2026-12-24T09:25:19.863221+00:00", "end": "2026-12-24T09:28:19.863221+00:00", "level": "WARNING", "text": null, "request_id": null}
0 matches
