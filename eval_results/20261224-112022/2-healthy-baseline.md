# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 search_logs {"start": "2026-12-24T12:09:26.938318+00:00", "end": "2026-12-24T12:12:26.938318+00:00"}
{"lines": 1925, "by_level": {"INFO": 1925}, "by_version": {"v1.0.0": 1925}, "requests_by_path_and_status": {"/orders 200": 1374, "/checkout 200": 551}, "duration_ms_by_path": {"/orders": {"avg": 75.2, "max": 297.24, "requests": 1374, "over_1s": 0}, "/checkout": {"avg": 70.0, "max": 275.16, "requests": 551, "over_1s": 0}}, "top_errors": {}}
