# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Bad deployment of version v1.1.0 causing database column errors

Category: bad_deploy

- Version v1.1.0 was deployed at 2026-12-24T12:16:52.765953+00:00. (evidence: E1; supported)
- After the deployment, HTTP requests to /checkout started returning status 500 due to psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist. (evidence: E2, E4; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T12:14:37.770786+00:00", "end": "2026-12-24T12:17:37.770786+00:00"}
{"version_at_start": "v1.0.0", "deploys": [{"ts": "2026-12-24T12:16:52.765953+00:00", "version": "v1.1.0", "action": "deploy"}]}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T12:14:37.770786+00:00", "end": "2026-12-24T12:17:37.770786+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 373, last 373
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 131, last 131
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1197, last 1197
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "db_pool_connections_in_use", "start": "2026-12-24T12:14:37.770786+00:00", "end": "2026-12-24T12:17:37.770786+00:00"}
- {"__name__": "db_pool_connections_in_use", "instance": "target:8001", "job": "orders"}: min 0, max 3, last 2

### E4 search_logs {"start": "2026-12-24T12:14:37.770786+00:00", "end": "2026-12-24T12:17:37.770786+00:00", "level": "ERROR", "text": null, "request_id": null}
136 matches
- {"ts": "2026-12-24T12:17:36.926696+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "fea774fc-fa54-4d8b-b9e3-4a7b0e589d75", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 364913}
- {"ts": "2026-12-24T12:17:37.215437+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "76993598-2dfb-4d3d-aa8c-56125f11bcd4", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 364917}
- {"ts": "2026-12-24T12:17:37.426691+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "8ecb10e1-cd8c-46c7-956d-8ef9e0e96586", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 364921}

### E5 latency_summary {"start": "2026-12-24T12:14:37.770786+00:00", "end": "2026-12-24T12:17:37.770786+00:00"}
{"latency_by_path": {"/orders": {"requests": 1202, "over_1s": 0, "max_ms": 324.61}, "/checkout": {"requests": 502, "over_1s": 0, "max_ms": 303.71}}}
