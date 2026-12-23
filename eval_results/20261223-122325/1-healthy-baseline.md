# Root cause analysis draft

**Alert:** An alert fired for the orders service. Find out whether something is wrong and why.
**Investigation status:** completed

No causes listed.

## Evidence

### E1 search_logs {"start": "2026-12-23T12:28:15.313982+00:00", "end": "2026-12-23T12:31:15.313982+00:00"}
{"lines": 2353, "by_level": {"INFO": 2353}, "by_version": {"v1.0.0": 2353}, "requests_by_path_and_status": {"/orders 200": 1587, "/checkout 200": 730, "/metrics 200": 36}, "duration_ms_by_path": {"/orders": {"avg": 33.4, "max": 86.43}, "/checkout": {"avg": 14.5, "max": 251.91}, "/metrics": {"avg": 4.5, "max": 14.56}}, "top_errors": {}}
