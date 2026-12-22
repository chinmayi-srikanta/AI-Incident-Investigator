"""Manual check against the running stack: python -m investigator.check"""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

from .tools import InvestigationTools


def main() -> None:
    tools = InvestigationTools()
    end = datetime.now(timezone.utc)
    start = end - timedelta(minutes=10)

    for promql in ("sum by (path, status) (rate(http_requests_total[1m]))",
                   "db_pool_connections_in_use", "app_version_info"):
        result = tools.query_metrics(promql, start, end)
        print(f"\n{result['evidence_id']} query_metrics: {promql}")
        if "error" in result:
            print("  ERROR:", result["error"])
            continue
        if not result["series"]:
            print("  no data")
        for series in result["series"]:
            stats = {key: series[key] for key in ("first_seen", "last_seen", "first", "last", "min", "max", "avg")}
            print(" ", series["labels"], stats)

    result = tools.search_logs(start, end, level="ERROR")
    print(f"\n{result['evidence_id']} search_logs: level=ERROR")
    if "error" in result:
        print("  ERROR:", result["error"])
        return
    print(f"  total matches: {result['total_matches']}, skipped lines: {result['skipped_lines']}")
    for line in result["lines"][-5:]:
        print(" ", json.dumps(line))


if __name__ == "__main__":
    main()
