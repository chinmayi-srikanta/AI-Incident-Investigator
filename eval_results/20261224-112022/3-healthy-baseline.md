# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 search_logs {"start": "2026-12-24T12:34:50.875195+00:00", "end": "2026-12-24T12:37:50.875195+00:00"}
{"lines": 1612, "by_level": {"INFO": 1612}, "by_version": {"v1.0.0": 1612}, "requests_by_path_and_status": {"/orders 200": 1143, "/checkout 200": 469}, "duration_ms_by_path": {"/checkout": {"avg": 115.0, "max": 246.34, "requests": 469, "over_1s": 0}, "/orders": {"avg": 130.7, "max": 276.47, "requests": 1143, "over_1s": 0}}, "top_errors": {}}
