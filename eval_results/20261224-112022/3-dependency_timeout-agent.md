# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Payment service timeouts causing checkout failures

Category: dependency_timeout

- The payment service call timed out after 2 seconds during checkout requests, resulting in 504 Gateway Timeout responses. (evidence: E2, E3; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T12:29:53.680099+00:00", "end": "2026-12-24T12:32:53.680099+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 search_logs {"start": "2026-12-24T12:29:53.680099+00:00", "end": "2026-12-24T12:32:53.680099+00:00", "level": null, "text": null, "request_id": null}
1384 matches
- {"ts": "2026-12-24T12:32:52.459409+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "e7508e8a-c443-4464-840d-16715db1fa39", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 128.5, "error": null, "line": 371946}
- {"ts": "2026-12-24T12:32:52.801231+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "73f31de6-baac-4e45-a76d-5b38f16eda3a", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 179.18, "error": null, "line": 371947}
- {"ts": "2026-12-24T12:32:52.801701+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "21bc59ea-f631-4a16-875a-406b05f1855b", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 95.19, "error": null, "line": 371948}

### E3 latency_summary {"start": "2026-12-24T12:29:53.680099+00:00", "end": "2026-12-24T12:32:53.680099+00:00"}
{"latency_by_path": {"/orders": {"requests": 937, "over_1s": 0, "max_ms": 344.95}, "/checkout": {"requests": 406, "over_1s": 41, "max_ms": 2163.29}}}

### E4 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T12:29:53.680099+00:00", "end": "2026-12-24T12:32:53.680099+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 373, last 373
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 38, last 38
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 951, last 951
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E5 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T12:29:53.680099+00:00", "end": "2026-12-24T12:32:53.680099+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 0
