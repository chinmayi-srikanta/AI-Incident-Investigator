"""Run one investigation: python -m investigator.run "alert text" --minutes 15

Add --create-incident --alert-id ALERT-1 to open an incident on the platform.
"""
from __future__ import annotations

import argparse
import json

from . import incidents
from .agent import investigate
from .report import to_markdown
from .tools import InvestigationTools
from .verifier import verify


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Investigate one alert.")
    parser.add_argument("alert")
    parser.add_argument("--minutes", type=int, default=15, choices=range(1, 61), metavar="1-60")
    parser.add_argument("--create-incident", action="store_true")
    parser.add_argument("--alert-id", help="same ID, same incident")
    parser.add_argument("--severity", default="MEDIUM", type=str.upper, choices=incidents.SEVERITIES)
    args = parser.parse_args(argv)
    if args.create_incident:
        if not args.alert_id or not incidents.ALERT_ID.fullmatch(args.alert_id):
            parser.error("--create-incident needs --alert-id (letters, digits, . _ -)")
        try:
            incidents.check_settings()  # before spending a model call
        except incidents.PlatformError as exc:
            parser.error(str(exc))

    tools = InvestigationTools()
    result = investigate(args.alert, tools, args.minutes)
    report = verify(result.report, tools.store)

    print(to_markdown(report))
    if result.failure_reason:
        print("Failed:", result.failure_reason)
    print("Evidence collected:")
    for record in tools.store.all():
        note = f"  (error: {record.error})" if record.error else ""
        print(f"  {record.id} {record.tool} {json.dumps(record.input)}{note}")
    saved = incidents.save_run(report, tools.store.all(), result.failure_reason, result.bad_answer)
    print("Saved to", saved.as_posix())

    if not args.create_incident:
        return
    reason = incidents.skip_reason(report)
    if reason:
        print(f"No incident created: {reason}.")
        return
    try:
        done = incidents.create_incident(report, args.alert_id, args.severity)
    except incidents.PlatformError as exc:
        hint = " For a repeat, use the same alert text and severity." if "HTTP 409" in str(exc) else ""
        raise SystemExit(f"Incident step failed: {str(exc).rstrip('.')}.{hint} The report is saved; "
                         "run again with the same --alert-id.")
    word = "Created" if done["created"] else "Already exists:"
    print(f"{word} incident {done['id']}" + (" (note added)" if done["note_added"] else ""))


if __name__ == "__main__":
    main()
