# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 search_logs {"start": "2026-12-24T11:27:11.277987+00:00", "end": "2026-12-24T11:30:11.277987+00:00"}
{"lines": 1682, "by_level": {"INFO": 1682}, "by_version": {"v1.0.0": 1682}, "requests_by_path_and_status": {"/orders 200": 1188, "/checkout 200": 494}, "duration_ms_by_path": {"/orders": {"avg": 144.8, "max": 2081.92, "requests": 1188, "over_1s": 57}, "/checkout": {"avg": 42.6, "max": 207.02, "requests": 494, "over_1s": 0}}, "top_errors": {}}
