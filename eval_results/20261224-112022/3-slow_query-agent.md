# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Elevated latency on the /orders endpoint

Category: other

- Requests to the /orders endpoint experienced elevated max latencies up to 2214.69ms during the investigation window. (evidence: E3; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T12:19:37.589159+00:00", "end": "2026-12-24T12:22:37.589159+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 search_logs {"start": "2026-12-24T12:19:37.589159+00:00", "end": "2026-12-24T12:22:37.589159+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E3 latency_summary {"start": "2026-12-24T12:19:37.589159+00:00", "end": "2026-12-24T12:22:37.589159+00:00"}
{"latency_by_path": {"/orders": {"requests": 893, "over_1s": 54, "max_ms": 2214.69}, "/checkout": {"requests": 387, "over_1s": 0, "max_ms": 294.07}}}

### E4 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T12:19:37.589159+00:00", "end": "2026-12-24T12:22:37.589159+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 2

### E5 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T12:19:37.589159+00:00", "end": "2026-12-24T12:22:37.589159+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E6 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T12:19:37.589159+00:00", "end": "2026-12-24T12:22:37.589159+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 390, last 390
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 911, last 911
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E7 query_metrics {"promql": "http_request_duration_seconds_bucket{le=\"1.0\"}", "start": "2026-12-24T12:19:37.589159+00:00", "end": "2026-12-24T12:22:37.589159+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "1.0", "path": "/checkout"}: min 0, max 390, last 390
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "1.0", "path": "/orders"}: min 0, max 860, last 860

### E8 query_metrics {"promql": "http_request_duration_seconds_bucket{path=\"/orders\"}", "start": "2026-12-24T12:19:37.589159+00:00", "end": "2026-12-24T12:22:37.589159+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 0, max 53, last 53
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 0, max 235, last 235
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 0, max 860, last 860
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 0, max 860, last 860
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "1.0", "path": "/orders"}: min 0, max 860, last 860
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "2.0", "path": "/orders"}: min 0, max 860, last 860
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "3.0", "path": "/orders"}: min 0, max 911, last 911
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "5.0", "path": "/orders"}: min 0, max 911, last 911
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "10.0", "path": "/orders"}: min 0, max 911, last 911
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 0, max 911, last 911

### E9 query_metrics {"promql": "http_request_duration_seconds_sum{path=\"/orders\"}", "start": "2026-12-24T12:19:37.589159+00:00", "end": "2026-12-24T12:22:37.589159+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_sum", "instance": "target:8001", "job": "orders", "path": "/orders"}: min 0, max 219.828, last 219.828
