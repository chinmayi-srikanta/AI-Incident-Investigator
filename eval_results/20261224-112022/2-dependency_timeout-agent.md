# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeouts causing checkout failures

Category: dependency_timeout

- Orders service logged multiple payment service call timed out errors during checkout. (evidence: E3; supported)
- Requests to /checkout experienced 504 gateway timeout responses due to payment service not responding within 2 seconds. (evidence: E2, E3, E5; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T12:04:27.426619+00:00", "end": "2026-12-24T12:07:27.426619+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T12:04:27.426619+00:00", "end": "2026-12-24T12:07:27.426619+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 458, last 458
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 41, last 41
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1260, last 1260
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 search_logs {"start": "2026-12-24T12:04:27.426619+00:00", "end": "2026-12-24T12:07:27.426619+00:00", "level": "ERROR", "text": null, "request_id": null}
44 matches
- {"ts": "2026-12-24T12:07:25.225680+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "950fa973-f7d8-47de-9a01-a41248fdcbb7", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 358686}
- {"ts": "2026-12-24T12:07:25.789956+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "84def08e-7376-4b0c-af82-9f037ddc37fa", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 358690}
- {"ts": "2026-12-24T12:07:27.178150+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "49847536-cc6f-4f35-9115-b5afa913f6a7", "message": "payment service call timed out", "error": "payments did not respond within 2 seconds", "line": 358699}

### E4 latency_summary {"start": "2026-12-24T12:04:27.426619+00:00", "end": "2026-12-24T12:07:27.426619+00:00"}
{"latency_by_path": {"/checkout": {"requests": 495, "over_1s": 44, "max_ms": 2084.7}, "/orders": {"requests": 1253, "over_1s": 0, "max_ms": 114.38}}}

### E5 service_deps {}
{"dependencies": [{"service": "orders", "depends_on": "orders-db", "type": "PostgreSQL database", "used_by": ["GET /orders", "POST /checkout"]}, {"service": "orders", "depends_on": "payments", "type": "HTTP service", "used_by": ["POST /checkout"], "timeout_seconds": 2}]}
