# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

## 1. Elevated latency on orders service

Category: other

- The p99 HTTP request duration for the /orders path experienced a significant spike up to approximately 2.98 seconds. (evidence: E4; supported)

## Evidence

### E1 query_metrics {"promql": "sum(rate(http_requests_total{path==\"/orders\"}[1m])) by (status)", "start": "2026-12-23T12:20:15.313982+00:00", "end": "2026-12-23T12:31:15.313982+00:00"}
error: ValueError: Prometheus error: invalid parameter "query": 1:35: parse error: unexpected "=" in label matching, expected string

### E2 query_metrics {"promql": "sum(rate(http_requests_total{path=\"/orders\"}[1m])) by (status)", "start": "2026-12-23T12:20:15.313982+00:00", "end": "2026-12-23T12:31:15.313982+00:00"}
- {"status": "200"}: min 0, max 9.31095, last 8.67383
- {"status": "503"}: min 0, max 0, last 0

### E3 query_metrics {"promql": "sum(rate(http_requests_total[1m])) by (status, path)", "start": "2026-12-23T12:20:15.313982+00:00", "end": "2026-12-23T12:31:15.313982+00:00"}
- {"path": "/admin/fault", "status": "200"}: min 0, max 0.109115, last 0
- {"path": "/checkout", "status": "200"}: min 0, max 4.34593, last 4.20053
- {"path": "/checkout", "status": "500"}: min 0, max 0, last 0
- {"path": "/checkout", "status": "503"}: min 0, max 0, last 0
- {"path": "/orders", "status": "200"}: min 0, max 9.31095, last 8.67383
- {"path": "/orders", "status": "503"}: min 0, max 0, last 0

### E4 query_metrics {"promql": "histogram_quantile(0.99, sum(rate(http_request_duration_seconds_bucket[1m])) by (le, path))", "start": "2026-12-23T12:20:15.313982+00:00", "end": "2026-12-23T12:31:15.313982+00:00"}
- {"path": "/admin/fault"}: min 0.0495, max 0.0495, last 0.0495
- {"path": "/checkout"}: min 0.0495, max 0.169, last 0.0495
- {"path": "/orders"}: min 0.093, max 2.99, last 0.096025

### E5 search_logs {"start": "2026-12-23T12:20:15.313982+00:00", "end": "2026-12-23T12:31:15.313982+00:00", "level": null, "text": null, "request_id": null}
5451 matches
- {"ts": "2026-12-23T12:31:15.276267+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "1e9af3c1-1724-4efc-b4df-436f80af26f8", "message": "request completed", "path": "/checkout", "status": 200, "duration_ms": 7.36, "error": null, "line": 199891}
- {"ts": "2026-12-23T12:31:15.289726+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "9c435f53-6cc3-4deb-93c3-4e13f544759e", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 47.45, "error": null, "line": 199892}
- {"ts": "2026-12-23T12:31:15.294804+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "a3ab312e-0f13-48aa-9a43-dc52da7fde39", "message": "request completed", "path": "/orders", "status": 200, "duration_ms": 29.52, "error": null, "line": 199893}

### E6 search_logs {"start": "2026-12-23T12:20:15.313982+00:00", "end": "2026-12-23T12:31:15.313982+00:00", "level": "WARNING", "text": null, "request_id": null}
0 matches

### E7 search_logs {"start": "2026-12-23T12:20:15.313982+00:00", "end": "2026-12-23T12:31:15.313982+00:00", "level": "ERROR", "text": null, "request_id": null}
0 matches

### E8 search_logs {"start": "2026-12-23T12:20:15.313982+00:00", "end": "2026-12-23T12:31:15.313982+00:00", "level": null, "text": "fault", "request_id": null}
10 matches
- {"ts": "2026-12-23T12:27:30.291219+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "8b39c20e-7997-4a51-80f4-12de9d24cc0a", "message": "request completed", "path": "/admin/fault", "status": 200, "duration_ms": 2.4, "error": null, "line": 196963}
- {"ts": "2026-12-23T12:27:30.316898+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "8a5942e9-24a5-4e00-9e1e-14d21f6b7fcb", "message": "request completed", "path": "/admin/fault", "status": 200, "duration_ms": 2.45, "error": null, "line": 196964}
- {"ts": "2026-12-23T12:27:30.339740+00:00", "level": "INFO", "service": "orders", "version": "v1.0.0", "request_id": "cf140e4d-3b0b-4d0a-a114-73e690094995", "message": "request completed", "path": "/admin/fault", "status": 200, "duration_ms": 4.49, "error": null, "line": 196965}
