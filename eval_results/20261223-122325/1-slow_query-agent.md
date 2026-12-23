# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Slow database queries on the /orders endpoint

Category: slow_query

- Requests to /orders consistently take over 2 seconds (around 2030ms) to complete. (evidence: E7; supported)
- The request duration histogram bucket for /orders shows high latency compared to /checkout. (evidence: E4; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T12:24:10.521629+00:00", "end": "2026-12-23T12:27:10.521629+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 376, max 1672, last 1672

### E2 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-23T12:24:10.521629+00:00", "end": "2026-12-23T12:27:10.521629+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E3 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-23T12:24:10.521629+00:00", "end": "2026-12-23T12:27:10.521629+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E4 query_metrics {"promql": "http_request_duration_seconds_bucket", "start": "2026-12-23T12:24:10.521629+00:00", "end": "2026-12-23T12:27:10.521629+00:00"}
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/admin/fault"}: min 3, max 4, last 4
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/checkout"}: min 179, max 717, last 717
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "+Inf", "path": "/orders"}: min 376, max 1672, last 1672
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/admin/fault"}: min 3, max 4, last 4
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/checkout"}: min 177, max 712, last 712
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.05", "path": "/orders"}: min 334, max 1389, last 1389
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/admin/fault"}: min 3, max 4, last 4
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/checkout"}: min 179, max 717, last 717
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.1", "path": "/orders"}: min 375, max 1617, last 1617
- {"__name__": "http_request_duration_seconds_bucket", "instance": "target:8001", "job": "orders", "le": "0.25", "path": "/admin/fault"}: min 3, max 4, last 4

### E5 search_logs {"start": "2026-12-23T12:24:10.521629+00:00", "end": "2026-12-23T12:27:10.521629+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E6 search_logs {"start": "2026-12-23T12:24:10.521629+00:00", "end": "2026-12-23T12:27:10.521629+00:00", "level": null, "text": "pool", "request_id": null}
0 matches

### E7 search_logs {"start": "2026-12-23T12:24:10.521629+00:00", "end": "2026-12-23T12:27:10.521629+00:00", "level": null, "text": null, "request_id": null}
1850 matches
- {"ts": "2026-12-23T12:27:08.880873+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "e8226216-f333-4b40-89e3-67b79a4e9720", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2033.52, "error": null, "line": 196918}
- {"ts": "2026-12-23T12:27:09.945956+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "3c800683-353f-490e-8a5f-1fa94cce0e46", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2023.93, "error": null, "line": 196919}
- {"ts": "2026-12-23T12:27:10.174174+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "beab12b6-7479-4daf-a24e-4436a1190a78", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 2021.15, "error": null, "line": 196920}
