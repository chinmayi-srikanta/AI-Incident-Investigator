"""Run one investigation: python -m investigator.run "alert text" --minutes 15"""
from __future__ import annotations

import argparse
import json

from .agent import investigate
from .report import to_markdown
from .tools import InvestigationTools
from .verifier import verify


def main() -> None:
    parser = argparse.ArgumentParser(description="Investigate one alert.")
    parser.add_argument("alert")
    parser.add_argument("--minutes", type=int, default=15, choices=range(1, 61), metavar="1-60")
    args = parser.parse_args()

    tools = InvestigationTools()
    result = investigate(args.alert, tools, args.minutes)

    print(to_markdown(verify(result.report, tools.store)))
    if result.failure_reason:
        print("Failed:", result.failure_reason)
    print("Evidence collected:")
    for record in tools.store.all():
        note = f"  (error: {record.error})" if record.error else ""
        print(f"  {record.id} {record.tool} {json.dumps(record.input)}{note}")


if __name__ == "__main__":
    main()
