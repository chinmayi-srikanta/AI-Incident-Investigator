# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Bad deployment of orders service v1.1.0

Category: bad_deploy

- The orders service was updated from version v1.0.0 to v1.1.0. (evidence: E5; supported)
- Following the deployment, checkout requests started failing with status 500. (evidence: E3; supported)
- Logs show psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist error during checkout. (evidence: E4; supported)

## Evidence

### E1 query_metrics {"promql": "http_requests_total{path=\"/orders\"}", "start": "2026-12-23T16:13:16.278482+00:00", "end": "2026-12-23T16:16:16.278482+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 865, max 2342, last 2342

### E2 query_metrics {"promql": "rate(http_requests_total{path=\"/orders\"}[1m])", "start": "2026-12-23T16:13:16.278482+00:00", "end": "2026-12-23T16:16:16.278482+00:00"}
- {"instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 7.92958, max 8.34788, last 8.27513

### E3 query_metrics {"promql": "http_requests_total", "start": "2026-12-23T16:13:16.278482+00:00", "end": "2026-12-23T16:16:16.278482+00:00"}
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "200"}: min 371, max 863, last 863
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/checkout", "status": "500"}: min 14, max 160, last 160
- {"__name__": "http_requests_total", "instance": "target:8001", "job": "orders", "path": "/orders", "status": "200"}: min 865, max 2342, last 2342

### E4 search_logs {"start": "2026-12-23T16:13:16.278482+00:00", "end": "2026-12-23T16:16:16.278482+00:00", "level": "ERROR", "text": null, "request_id": null}
165 matches
- {"ts": "2026-12-23T16:16:15.625239+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "84c534fc-3d40-400b-9aec-7f6a93381cea", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 204993}
- {"ts": "2026-12-23T16:16:15.702158+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "3e2a0537-8421-46cc-b7a1-84a75a6c9b24", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 204996}
- {"ts": "2026-12-23T16:16:16.134248+00:00", "level": "ERROR", "service": "orders", "version": "v1.1.0", "request_id": "c7079af2-3f29-4d04-bea9-1ff03a307d86", "message": "checkout failed after deployment", "error": "psycopg.errors.UndefinedColumn: column 'inventory_reserved' does not exist", "line": 205001}

### E5 query_metrics {"promql": "app_version_info", "start": "2026-12-23T16:13:16.278482+00:00", "end": "2026-12-23T16:16:16.278482+00:00"}
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.0.0"}: min 1, max 1, last 1
- {"__name__": "app_version_info", "instance": "target:8001", "job": "orders", "version": "v1.1.0"}: min 1, max 1, last 1
