# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Slow requests on the /orders path

Category: slow_query

- Requests to the /orders endpoint take over 2 seconds to complete as seen in the service logs and duration metrics. (evidence: E6, E7; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T09:52:27.597512+00:00", "end": "2026-12-24T09:55:27.597512+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T09:52:27.597512+00:00", "end": "2026-12-24T09:55:27.597512+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 959, last 959
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T09:52:27.597512+00:00", "end": "2026-12-24T09:55:27.597512+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E4 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T09:52:27.597512+00:00", "end": "2026-12-24T09:55:27.597512+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 397, last 397
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 959, last 959
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E5 search_logs {"start": "2026-12-24T09:52:27.597512+00:00", "end": "2026-12-24T09:55:27.597512+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E6 search_logs {"start": "2026-12-24T09:52:27.597512+00:00", "end": "2026-12-24T09:55:27.597512+00:00", "level": null, "text": null, "request_id": null}
1326 matches
- {"ts": "2026-12-24T09:55:25.594621+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "e1333928-76d0-4d75-95ea-8ddcbaa43cce", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2079.21, "error": null, "line": 306118}
- {"ts": "2026-12-24T09:55:26.411493+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "d9a98f53-aeb6-430b-8994-c66a5ccd08b8", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2078.88, "error": null, "line": 306119}
- {"ts": "2026-12-24T09:55:27.062483+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "6d640921-eaa1-4722-b7d5-aa0d81e63dca", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2076.96, "error": null, "line": 306120}

### E7 query_metrics {"promql": "http_request_duration_seconds_sum{path=\"/orders\"}", "start": "2026-12-24T09:52:27.597512+00:00", "end": "2026-12-24T09:55:27.597512+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_sum", "instance": "target:8001", "job": "orders", "path": "/orders"}: min 0, max 198.882, last 198.882

### E8 query_metrics {"promql": "http_request_duration_seconds_bucket{le=\"2.0\",path=\"/orders\"}", "start": "2026-12-24T09:52:27.597512+00:00", "end": "2026-12-24T09:55:27.597512+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "2.0", "path": "/orders"}: min 0, max 912, last 912
