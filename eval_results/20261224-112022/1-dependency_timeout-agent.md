# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeout

Category: dependency_timeout

- Orders service encountered multiple errors due to the payment service calling timing out after 2 seconds. (evidence: E2; supported)
- Requests to the /checkout path resulted in HTTP 504 Gateway Timeout responses due to payment service dependency timeouts. (evidence: E3, E8; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T11:37:26.353223+00:00", "end": "2026-12-24T11:40:26.353223+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 search_logs {"start": "2026-12-24T11:37:26.353223+00:00", "end": "2026-12-24T11:40:26.353223+00:00", "level": "ERROR", "text": null, "request_id": null}
43 matches
- {"ts": "2026-12-24T11:40:23.572840+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "e53233a9-980a-4405-98da-838c6acb0c12", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 340698}
- {"ts": "2026-12-24T11:40:25.259068+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "5c2b6568-22ff-46f4-8bc2-33e3ede377a3", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 340704}
- {"ts": "2026-12-24T11:40:26.019299+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "b00c63a2-1e4e-438f-aa11-31a6a89742c7", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 340709}

### E3 latency_summary {"start": "2026-12-24T11:37:26.353223+00:00", "end": "2026-12-24T11:40:26.353223+00:00"}
{"latency_by_path": {"/orders": {"requests": 1315, "over_1s": 0, "max_ms": 195.53}, "/checkout": {"requests": 501, "over_1s": 43, "max_ms": 2069.32}}}

### E4 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T11:37:26.353223+00:00", "end": "2026-12-24T11:40:26.353223+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 2, last 0

### E5 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-24T11:37:26.353223+00:00", "end": "2026-12-24T11:40:26.353223+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 3, max 5, last 5

### E6 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T11:37:26.353223+00:00", "end": "2026-12-24T11:40:26.353223+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E7 search_logs {"start": "2026-12-24T11:37:26.353223+00:00", "end": "2026-12-24T11:40:26.353223+00:00", "level": "WARNING", "text": null, "request_id": null}
0 matches

### E8 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T11:37:26.353223+00:00", "end": "2026-12-24T11:40:26.353223+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 460, last 460
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 2, max 42, last 42
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1320, last 1320
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E9 query_metrics {"promql": "up", "start": "2026-12-24T11:37:26.353223+00:00", "end": "2026-12-24T11:40:26.353223+00:00"}
- {"__name__": "up", "instance": "target:8001", "job": "orders"}: min 1, max 1, last 1
