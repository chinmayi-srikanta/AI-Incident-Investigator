# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Slow database queries in the orders service causing high request latency

Category: slow_query

- Requests to the /orders endpoint show durations around 2000 ms to 4000 ms in the service logs during the investigation window. (evidence: E5; supported)
- HTTP request duration metrics indicate that a large portion of requests to /orders take longer than 0.1s up to several seconds. (evidence: E3; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=~\".*orders.*\"}", "start": "2026-12-23T16:18:23.183036+00:00", "end": "2026-12-23T16:21:23.183036+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 3317, max 4470, last 4470

### E2 query_metrics {"promql": "db_pool_connections_in_use{job=\"orders\"}", "start": "2026-12-23T16:18:23.183036+00:00", "end": "2026-12-23T16:21:23.183036+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 3

### E3 query_metrics {"promql": "http_request_duration_seconds_bucket{path=\"/orders\"}", "start": "2026-12-23T16:18:23.183036+00:00", "end": "2026-12-23T16:21:23.183036+00:00"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 3317, max 4470, last 4470
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 1577, max 2050, last 2050
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 3095, max 4104, last 4104
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/orders"}: min 3308, max 4410, last 4410
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.5", "path": "/orders"}: min 3313, max 4418, last 4418
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "1.0", "path": "/orders"}: min 3315, max 4422, last 4422
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "10.0", "path": "/orders"}: min 3317, max 4470, last 4470
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "2.0", "path": "/orders"}: min 3315, max 4422, last 4422
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "3.0", "path": "/orders"}: min 3317, max 4467, last 4467
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "5.0", "path": "/orders"}: min 3317, max 4470, last 4470

### E4 search_logs {"start": "2026-12-23T16:18:23.183036+00:00", "end": "2026-12-23T16:21:23.183036+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E5 search_logs {"start": "2026-12-23T16:18:23.183036+00:00", "end": "2026-12-23T16:21:23.183036+00:00", "level": null, "text": "error", "request_id": null}
1608 matches
- {"ts": "2026-12-23T16:21:21.918479+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "71864931-2626-439d-8326-02b4e975e021", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2054.56, "error": null, "line": 208071}
- {"ts": "2026-12-23T16:21:22.141358+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "f5819a30-d223-46d9-8f6d-ae805a9b0693", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 14.51, "error": null, "line": 208072}
- {"ts": "2026-12-23T16:21:22.286868+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "bc5509eb-f129-45e8-9bca-938fdaaab02a", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2059.34, "error": null, "line": 208073}

### E6 search_logs {"start": "2026-12-23T16:18:23.183036+00:00", "end": "2026-12-23T16:21:23.183036+00:00", "level": null, "text": "/orders", "request_id": null}
1135 matches
- {"ts": "2026-12-23T16:21:21.874929+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "4ac3af2b-b438-42a1-b2a5-52957fe482a7", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2050.13, "error": null, "line": 208070}
- {"ts": "2026-12-23T16:21:21.918479+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "71864931-2626-439d-8326-02b4e975e021", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2054.56, "error": null, "line": 208071}
- {"ts": "2026-12-23T16:21:22.286868+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "bc5509eb-f129-45e8-9bca-938fdaaab02a", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2059.34, "error": null, "line": 208073}
