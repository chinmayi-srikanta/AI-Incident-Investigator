# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 search_logs {"start": "2026-12-24T11:54:22.630399+00:00", "end": "2026-12-24T11:57:22.630399+00:00"}
{"lines": 1641, "by_level": {"INFO": 1641}, "by_version": {"v1.0.0": 1641}, "requests_by_path_and_status": {"/orders 200": 1147, "/checkout 200": 494}, "duration_ms_by_path": {"/checkout": {"avg": 56.2, "max": 190.59, "requests": 494, "over_1s": 0}, "/orders": {"avg": 151.1, "max": 2160.65, "requests": 1147, "over_1s": 57}}, "top_errors": {}}
