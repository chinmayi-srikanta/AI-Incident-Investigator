# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service call timeouts

Category: dependency_timeout

- The orders service logs show continuous errors where calls to the payment service timed out after 2 seconds. (evidence: E5; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T09:37:14.002772+00:00", "end": "2026-12-24T09:40:14.002772+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-24T09:37:14.002772+00:00", "end": "2026-12-24T09:40:14.002772+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 985, last 985
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T09:37:14.002772+00:00", "end": "2026-12-24T09:40:14.002772+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0

### E4 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T09:37:14.002772+00:00", "end": "2026-12-24T09:40:14.002772+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E5 search_logs {"start": "2026-12-24T09:37:14.002772+00:00", "end": "2026-12-24T09:40:14.002772+00:00", "level": "ERROR", "text": null, "request_id": null}
41 matches
- {"ts": "2026-12-24T09:40:11.146535+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "1264625c-7009-498c-8691-4405cecb799d", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 297531}
- {"ts": "2026-12-24T09:40:12.360295+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "a56b0a53-6e69-40ce-bc9f-128118ebe3ee", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 297538}
- {"ts": "2026-12-24T09:40:13.791650+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "8a468166-b7d9-4eeb-a6a1-68a1ce93aa70", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 297540}
