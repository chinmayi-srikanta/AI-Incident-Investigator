# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 search_logs {"start": "2026-12-24T12:34:50.875195+00:00", "end": "2026-12-24T12:37:50.875195+00:00", "level": null, "text": null, "request_id": null}
1612 matches
- {"ts": "2026-12-24T12:37:50.637011+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "c862963b-5a63-42bc-aa45-b26255d3c6b3", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 122.36, "error": null, "line": 374537}
- {"ts": "2026-12-24T12:37:50.641446+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "f48c9ca8-faaf-4a1f-a901-205d4619b15d", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 120.18, "error": null, "line": 374538}
- {"ts": "2026-12-24T12:37:50.651952+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "4c29285f-7995-49f7-b967-b4fd1b44998c", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 129.31, "error": null, "line": 374539}

### E2 latency_summary {"start": "2026-12-24T12:34:50.875195+00:00", "end": "2026-12-24T12:37:50.875195+00:00"}
{"latency_by_path": {"/checkout": {"requests": 469, "over_1s": 0, "max_ms": 246.34}, "/orders": {"requests": 1143, "over_1s": 0, "max_ms": 276.47}}}

### E3 query_metrics {"promql": "up", "start": "2026-12-24T12:34:50.875195+00:00", "end": "2026-12-24T12:37:50.875195+00:00"}
- {"__name__": "up", "instance": "target:8001", "job": "orders"}: min 1, max 1, last 1

### E4 query_metrics {"promql": "db_pool_connections_available", "start": "2026-12-24T12:34:50.875195+00:00", "end": "2026-12-24T12:37:50.875195+00:00"}
- {"__name__": "db_pool_connections_available", "instance": "target:8001", "job": "orders"}: min 2, max 5, last 5

### E5 query_metrics {"promql": "db_pool_requests_waiting", "start": "2026-12-24T12:34:50.875195+00:00", "end": "2026-12-24T12:37:50.875195+00:00"}
- {"__name__": "db_pool_requests_waiting", "instance": "target:8001", "job": "orders"}: min 0, max 0, last 0

### E6 recent_deploys {"start": "2026-12-24T12:34:50.875195+00:00", "end": "2026-12-24T12:37:50.875195+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E7 query_metrics {"promql": "sum(rate(http_requests_total{status=~\"5..\"}[1m]))", "start": "2026-12-24T12:34:50.875195+00:00", "end": "2026-12-24T12:37:50.875195+00:00"}
- {}: min 0, max 0, last 0
