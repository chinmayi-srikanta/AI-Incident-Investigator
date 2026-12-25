# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Database connection pool exhaustion in orders service

Category: connection_pool_exhaustion

- Logs show multiple errors for 'timed out waiting 3 seconds for an orders database connection' and 'database connection pool timeout' / 'checkout database failure'. (evidence: E2, E6; supported)

## Evidence

### E1 recent_deploys {"start": "2026-12-24T10:48:25.319366+00:00", "end": "2026-12-24T10:51:25.319366+00:00"}
{"version_at_start": "v1.0.0", "deploys": []}

### E2 search_logs {"start": "2026-12-24T10:48:25.319366+00:00", "end": "2026-12-24T10:51:25.319366+00:00", "level": "ERROR", "text": null, "request_id": null}
40 matches
- {"ts": "2026-12-24T10:51:22.146013+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "eef5ad6c-ee23-4e88-99b6-3a2798a9b92b", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 322107}
- {"ts": "2026-12-24T10:51:22.181113+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "0e12702a-db67-487d-a133-023f96179f8c", "message": "database connection pool timeout", "error": "timed out waiting 3 seconds for an orders database connection", "line": 322109}
- {"ts": "2026-12-24T10:51:25.261009+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "3c8c4af2-e667-4783-9522-21887dbfdd7b", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 322111}

### E3 query_metrics {"promql": "db_pool_connections_in_use{}[1m]", "start": "2026-12-24T10:48:25.319366+00:00", "end": "2026-12-24T10:51:25.319366+00:00"}
error: ValueError: Prometheus error: invalid parameter "query": invalid expression type "range vector" for range query, must be Scalar or instant Vector

### E4 query_metrics {"promql": "http_requests_total{}[1m]", "start": "2026-12-24T10:48:25.319366+00:00", "end": "2026-12-24T10:51:25.319366+00:00"}
error: ValueError: http_requests_total is a counter: query the plain selector for its increase, or use rate(), increase() or irate() with [1m]

### E5 query_metrics {"promql": "db_pool_requests_waiting{}[1m]", "start": "2026-12-24T10:48:25.319366+00:00", "end": "2026-12-24T10:51:25.319366+00:00"}
error: ValueError: Prometheus error: invalid parameter "query": invalid expression type "range vector" for range query, must be Scalar or instant Vector

### E6 search_logs {"start": "2026-12-24T10:48:25.319366+00:00", "end": "2026-12-24T10:51:25.319366+00:00", "level": null, "text": null, "request_id": null}
1427 matches
- {"ts": "2026-12-24T10:51:22.184283+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "0e12702a-db67-487d-a133-023f96179f8c", "message": "request completed", "path": "/orders", "status": 503, "duration_ms": 3007.53, "error": null, "line": 322110}
- {"ts": "2026-12-24T10:51:25.261009+00:00", "level": "ERROR", "service": "orders", "version": "v1.0.0", "request_id": "3c8c4af2-e667-4783-9522-21887dbfdd7b", "message": "checkout database failure", "error": "timed out waiting 3 seconds for an orders database connection", "line": 322111}
- {"ts": "2026-12-24T10:51:25.262598+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "3c8c4af2-e667-4783-9522-21887dbfdd7b", "message": "request completed", "path": "/checkout", "status": 503, "duration_ms": 3060.22, "error": null, "line": 322112}
