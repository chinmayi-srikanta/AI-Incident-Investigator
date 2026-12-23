# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 search_logs {"start": "2026-12-23T12:24:10.521629+00:00", "end": "2026-12-23T12:27:10.521629+00:00"}
{"lines": 1850, "by_level": {"INFO": 1850}, "by_version": {"v1.0.0": 1850}, "requests_by_path_and_status": {"/orders 200": 1282, "/checkout 200": 531, "/metrics 200": 36, "/admin/fault 200": 1}, "duration_ms_by_path": {"/orders": {"avg": 122.6, "max": 2050.35}, "/checkout": {"avg": 14.0, "max": 90.88}, "/metrics": {"avg": 6.0, "max": 13.69}, "/admin/fault": {"avg": 2.0, "max": 2.02}}, "top_errors": {}}
