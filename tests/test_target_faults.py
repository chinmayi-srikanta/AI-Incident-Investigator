import json

from target_service import faults


def test_fault_state_and_records_use_temp_dir(tmp_path, monkeypatch):
    monkeypatch.setenv("LOG_DIR", str(tmp_path))
    faults.reset_state()
    faults.record_initial_deploy()
    assert faults.set_fault("bad_deploy", True)
    assert faults.get_current_version() == "v1.1.0"
    assert faults.set_fault("bad_deploy", False)
    assert faults.get_current_version() == "v1.0.0"

    deploys = [json.loads(line) for line in (tmp_path / "deploys.jsonl").read_text().splitlines()]
    ground_truth = [json.loads(line) for line in (tmp_path / "ground_truth.jsonl").read_text().splitlines()]
    assert [(d["version"], d["action"]) for d in deploys] == [
        ("v1.0.0", "deploy"), ("v1.1.0", "deploy"), ("v1.0.0", "rollback")
    ]
    assert [(r["fault"], r["action"]) for r in ground_truth] == [
        ("bad_deploy", "injected"), ("bad_deploy", "cleared")
    ]
    assert all(set(record) == {"ts", "service", "version", "action"} for record in deploys)
    assert all(set(record) == {"ts", "fault", "action"} for record in ground_truth)
    faults.reset_state()


def test_connection_exhaustion_holds_and_releases_every_connection():
    faults.reset_state()

    class FakePool:
        max_size = 3

        def __init__(self):
            self.returned = []

        def getconn(self, timeout):
            assert timeout == 3
            return object()

        def putconn(self, conn):
            self.returned.append(conn)

    pool = FakePool()
    faults.set_fault("connection_pool_exhaustion", True, pool=pool)
    assert pool.returned == []
    faults.set_fault("connection_pool_exhaustion", False, pool=pool)
    assert len(pool.returned) == pool.max_size
    faults.reset_state()
