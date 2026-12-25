# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeouts causing checkout failures

Category: dependency_timeout

- The checkout service experienced multiple 504 gateway timeout errors due to downstream payment service calls timing out after 2 seconds. (evidence: E2, E5; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T10:53:32.497712+00:00", "end": "2026-12-24T10:56:32.497712+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T10:53:32.497712+00:00", "end": "2026-12-24T10:56:32.497712+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 386, last 386
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 40, last 40
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1009, last 1009
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T10:53:32.497712+00:00", "end": "2026-12-24T10:56:32.497712+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-24T10:53:32.497712+00:00", "end": "2026-12-24T10:56:32.497712+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 2, max 5, last 5

### E5 search_logs {"start": "2026-12-24T10:53:32.497712+00:00", "end": "2026-12-24T10:56:32.497712+00:00", "level": "ERROR", "text": null, "request_id": null}
42 matches
- {"ts": "2026-12-24T10:56:29.960887+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "ea139056-eb19-4461-800c-910801b27f2b", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 324660}
- {"ts": "2026-12-24T10:56:31.488666+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "333f02ac-b5a2-4a8e-8d9b-6be683127f49", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 324667}
- {"ts": "2026-12-24T10:56:32.225541+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "6d63bdd7-dd3d-4065-8129-2833e58e77f1", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 324671}
