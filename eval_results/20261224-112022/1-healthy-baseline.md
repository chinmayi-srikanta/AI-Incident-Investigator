# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 search_logs {"start": "2026-12-24T11:42:33.169479+00:00", "end": "2026-12-24T11:45:33.169479+00:00"}
{"lines": 2159, "by_level": {"INFO": 2159}, "by_version": {"v1.0.0": 2159}, "requests_by_path_and_status": {"/orders 200": 1516, "/checkout 200": 643}, "duration_ms_by_path": {"/checkout": {"avg": 41.1, "max": 135.73, "requests": 643, "over_1s": 0}, "/orders": {"avg": 47.3, "max": 145.72, "requests": 1516, "over_1s": 0}}, "top_errors": {}}
