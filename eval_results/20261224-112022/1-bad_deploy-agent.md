# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. A new version (v1.1.0) was deployed that references a non-existent database column ('inventory_reserved'), causing checkout requests to fail with 500 errors.

Category: bad_deploy

- Version v1.1.0 was deployed at 2026-12-24T11:24:23.508828+00:00. (evidence: E1; supported)
- HTTP 500 errors on the /checkout path started appearing immediately after the deployment. (evidence: E2; supported)
- Logs show multiple errors with psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist. (evidence: E3; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T11:22:08.502920+00:00", "end": "2026-12-24T11:25:08.502920+00:00"}
{"version_at_start": "v1.0.0", "deploys": [{"ts": "2026-12-24T11:24:23.508828+00:00", "version": "v1.1.0", "action": "deploy"}]}

### E2 query_metrics {"promql": "http_requests_total", "start": "2026-12-24T11:22:08.502920+00:00", "end": "2026-12-24T11:25:08.502920+00:00", "value_is": "increase since the window start"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 0, max 491, last 491
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 9, max 187, last 187
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 0, max 1514, last 1514

### E3 search_logs {"start": "2026-12-24T11:22:08.502920+00:00", "end": "2026-12-24T11:25:08.502920+00:00", "level": "ERROR", "text": null, "request_id": null}
200 matches
- {"ts": "2026-12-24T11:25:07.861313+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "cb24f9d2-ff95-47d2-8498-2314b4334e59", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 331355}
- {"ts": "2026-12-24T11:25:08.216186+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "566cd39f-db0e-4452-9abc-dd19ec6f81df", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 331360}
- {"ts": "2026-12-24T11:25:08.433291+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "254e4476-2de8-47f2-a818-7c9ec1e524ac", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 331364}

### E4 latency_summary {"start": "2026-12-24T11:22:08.502920+00:00", "end": "2026-12-24T11:25:08.502920+00:00"}
{"latency_by_path": {"/checkout": {"requests": 680, "over_1s": 0, "max_ms": 166.65}, "/orders": {"requests": 1518, "over_1s": 0, "max_ms": 184.84}}}
