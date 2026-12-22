"""Generate a small mix of orders traffic for local incident exercises."""
from __future__ import annotations

import random
import threading
import time
from collections import Counter

import httpx

BASE_URL = "http://localhost:8001"
stop_event = threading.Event()
counts: Counter[tuple[str, str]] = Counter()
counts_lock = threading.Lock()


def worker() -> None:
    with httpx.Client(timeout=10.0) as client:
        while not stop_event.is_set():
            if random.random() < 0.7:
                path, method = "/orders", "GET"
                try:
                    response = client.get(BASE_URL + path)
                    result = str(response.status_code)
                except Exception as exc:
                    result = f"error:{type(exc).__name__}"
            else:
                path, method = "/checkout", "POST"
                try:
                    response = client.post(BASE_URL + path, json={"item": "loadgen-item", "quantity": 1})
                    result = str(response.status_code)
                except Exception as exc:
                    result = f"error:{type(exc).__name__}"
            with counts_lock:
                counts[(method + " " + path, result)] += 1
            stop_event.wait(0.2)


def report() -> None:
    while not stop_event.wait(10):
        with counts_lock:
            snapshot = dict(counts)
            counts.clear()
        print("Counts in the last 10 seconds:")
        for (endpoint, status), count in sorted(snapshot.items()):
            print(f"  {endpoint} {status}: {count}")


def main() -> None:
    workers = [threading.Thread(target=worker, daemon=True) for _ in range(3)]
    reporter = threading.Thread(target=report, daemon=True)
    for thread in workers + [reporter]:
        thread.start()
    try:
        while any(thread.is_alive() for thread in workers):
            time.sleep(0.25)
    except KeyboardInterrupt:
        stop_event.set()
        for thread in workers:
            thread.join()
        reporter.join(timeout=1)
        with counts_lock:
            snapshot = dict(counts)
        print("Final counts:")
        for (endpoint, status), count in sorted(snapshot.items()):
            print(f"  {endpoint} {status}: {count}")


if __name__ == "__main__":
    main()
