# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** failed

No causes listed.

## Evidence

### E1 recent_deploys {"start": "2026-12-24T11:47:47.582733+00:00", "end": "2026-12-24T11:50:47.582733+00:00"}
{"version_at_start": "v1.0.0", "deploys": [{"ts": "2026-12-24T11:50:02.575878+00:00", "version": "v1.1.0", "action": "deploy"}]}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T11:47:47.582733+00:00", "end": "2026-12-24T11:50:47.582733+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 493, last 493
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 0, max 175, last 175
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "504"}: min 0, max 0, last 0
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1484, last 1484
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "503"}: min 0, max 0, last 0

### E3 search_logs {"start": "2026-12-24T11:47:47.582733+00:00", "end": "2026-12-24T11:50:47.582733+00:00", "level": "ERROR", "text": null, "request_id": null}
179 matches
- {"ts": "2026-12-24T11:50:45.776008+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "7f8080b2-2324-44d7-a4ef-d101980e3641", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 348109}
- {"ts": "2026-12-24T11:50:46.278851+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "4c436720-40ca-48f7-a422-6c4e725bcef9", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 348116}
- {"ts": "2026-12-24T11:50:46.757845+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "fd9d3e2d-5302-484d-8677-d1383bee412d", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 348123}

### E4 latency_summary {"start": "2026-12-24T11:47:47.582733+00:00", "end": "2026-12-24T11:50:47.582733+00:00"}
{"latency_by_path": {"/checkout": {"requests": 667, "over_1s": 0, "max_ms": 176.25}, "/orders": {"requests": 1484, "over_1s": 0, "max_ms": 176.32}}}
