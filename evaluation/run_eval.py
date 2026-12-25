"""Compare the agent with the no-tools baseline on injected faults.

Run inside the app container:  python -u -m evaluation.run_eval --repeats 1
Stop loadgen.py first; this script makes its own traffic.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import httpx

import config
import loadgen
from investigator.agent import investigate
from investigator.report import to_markdown
from investigator.tools import InvestigationTools
from investigator.verifier import verify

from .baseline import run_baseline

TARGET_URL = os.getenv("TARGET_URL", "http://target:8001")
FAULTS = ("bad_deploy", "slow_query", "connection_pool_exhaustion", "dependency_timeout")
SCENARIOS = (*FAULTS, "healthy")
# The same neutral alert every time, so the wording gives no hint.
ALERT = "An alert fired for the orders service. Find out whether something is wrong and why."
WINDOW_MINUTES = 3
QUIET_SECONDS = 240  # lets the previous fault leave the window
FAULT_SECONDS = 45   # shorter than the 60 s auto-clear of pool exhaustion


def set_fault(name: str, active: bool, attempts: int = 3) -> None:
    for attempt in range(attempts):
        try:
            response = httpx.post(f"{TARGET_URL}/admin/fault", json={"name": name, "active": active}, timeout=15)
            response.raise_for_status()
            return
        except httpx.HTTPError:
            if attempt == attempts - 1:
                raise
            time.sleep(3)


def clear_faults() -> None:
    for name in FAULTS:
        set_fault(name, False)


def score(scenario: str, investigation, store) -> dict:
    report = verify(investigation.report, store)
    categories = [cause.category.value for cause in report.causes]
    claims = [claim for cause in report.causes for claim in cause.claims]
    completed = report.status.value == "completed"
    if scenario == "healthy":
        top = anywhere = completed and not categories
    else:
        top = completed and categories[:1] == [scenario]
        anywhere = completed and scenario in categories
    return {
        "status": report.status.value,
        "failure_reason": investigation.failure_reason,
        "categories": categories,
        "top_correct": top,
        "any_correct": anywhere,
        "claims": len(claims),
        "rejected": sum(claim.status.value == "rejected" for claim in claims),
        "tool_calls": sum(r.tool != "latency_summary" for r in store.all()),
        "report": to_markdown(report) + describe_evidence(store) + (
            f"\n## Badly formatted answer\n\n{investigation.bad_answer}\n"
            if investigation.bad_answer is not None else ""),
    }


def describe_evidence(store) -> str:
    """What the investigator looked at and got back, for reading failed runs."""
    lines = ["", "## Evidence", ""]
    for record in store.all():
        lines.append(f"### {record.id} {record.tool} {json.dumps(record.input)}")
        if record.error:
            lines.append(f"error: {record.error}")
        elif record.tool == "query_metrics":
            for series in record.result["data"]["result"][:40]:
                values = [float(v) for _, v in series["values"]]
                finite = [v for v in values if math.isfinite(v)]
                stats = f"min {min(finite):g}, max {max(finite):g}, last {finite[-1]:g}" if finite else "no numbers"
                lines.append(f"- {json.dumps(series['metric'])}: {stats}")
        elif record.tool in ("recent_deploys", "service_deps", "latency_summary"):
            lines.append(json.dumps(record.result))
        elif "summary" in record.result:
            lines.append(json.dumps(record.result["summary"]))
        else:
            matches = record.result["matches"]
            lines.append(f"{len(matches)} matches")
            lines += [f"- {json.dumps(entry)}" for entry in matches[-3:]]
        lines.append("")
    return "\n".join(lines)


def summarise(rows: list[dict]) -> str:
    lines = ["| investigator | runs | top correct | correct anywhere | rejected claims | failed |",
             "|---|---|---|---|---|---|"]
    for name in ("agent", "baseline"):
        mine = [row for row in rows if row["investigator"] == name]
        lines.append(
            f"| {name} | {len(mine)} | {sum(r['top_correct'] for r in mine)} | "
            f"{sum(r['any_correct'] for r in mine)} | {sum(r['rejected'] for r in mine)} of "
            f"{sum(r['claims'] for r in mine)} | {sum(r['status'] == 'failed' for r in mine)} |")
    return "\n".join(lines)


def run_scenario(scenario: str) -> list[dict]:
    clear_faults()
    time.sleep(QUIET_SECONDS)
    if scenario != "healthy":
        set_fault(scenario, True)
    time.sleep(FAULT_SECONDS)
    end = datetime.now(timezone.utc)
    rows = []
    try:
        tools = InvestigationTools()
        result = investigate(ALERT, tools, WINDOW_MINUTES, now=end)
        rows.append({"investigator": "agent", **score(scenario, result, tools.store)})

        tools = InvestigationTools()
        result = run_baseline(ALERT, tools, end - timedelta(minutes=WINDOW_MINUTES), end)
        rows.append({"investigator": "baseline", **score(scenario, result, tools.store)})
    finally:
        clear_faults()
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate agent vs baseline.")
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--only", choices=SCENARIOS, action="append")
    args = parser.parse_args()
    scenarios = args.only or SCENARIOS

    folder = Path("eval_results") / datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    folder.mkdir(parents=True)
    minutes = len(scenarios) * args.repeats * (QUIET_SECONDS + FAULT_SECONDS) / 60
    print(f"Model {config.GEMINI_MODEL}. At least {minutes:.0f} minutes. Saving to {folder}")

    loadgen.BASE_URL = TARGET_URL
    workers = [threading.Thread(target=loadgen.worker, daemon=True) for _ in range(3)]
    for thread in workers:
        thread.start()

    rows: list[dict] = []
    try:
        for number in range(1, args.repeats + 1):
            for scenario in scenarios:
                print(f"Run {number}: {scenario} ...", flush=True)
                try:
                    results = run_scenario(scenario)
                except httpx.HTTPError as exc:
                    print(f"  skipped, could not set up the fault: {type(exc).__name__}")
                    continue
                for row in results:
                    report = row.pop("report")
                    row.update(scenario=scenario, run=number)
                    rows.append(row)
                    (folder / f"{number}-{scenario}-{row['investigator']}.md").write_text(report, encoding="utf-8")
                    with (folder / "results.jsonl").open("a", encoding="utf-8") as stream:
                        stream.write(json.dumps(row) + "\n")
                    print(f"  {row['investigator']}: causes={row['categories']} "
                          f"top_correct={row['top_correct']} {row['failure_reason'] or ''}", flush=True)
                (folder / "summary.md").write_text(summarise(rows) + "\n", encoding="utf-8")
    finally:
        loadgen.stop_event.set()
        clear_faults()
    print("\n" + summarise(rows))


if __name__ == "__main__":
    main()
