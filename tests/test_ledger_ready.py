"""Ledger ready-verb tests: role pull in the loop config's dispatch precedence."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PY = ROOT / "ledger" / "ledger.py"

CONFIG = {
    "roles": {
        "manager": {},
        "narrative": {},
        "systems": {},
        "world_merger": {},
        "verifier": {},
        "playthrough": {},
        "sim_harness": {},
    },
    "dispatch": {
        "precedence": [
            "bounded_ready",
            "revisit_due",
            "governance",
            "discovery_cadence",
            "idle_draw",
        ],
        "governance_reserved_capacity": 1,
        "idle_draw_weight": "rises_with_time_inactive",
    },
    "discovery_cadence": "every_6_rounds",
    "seed_draw": {"unextracted_bound": 2},
}


def run_ready(tmp_path: Path, rows: list[dict], owner: str) -> dict:
    ledger = tmp_path / "defects.jsonl"
    ledger.write_text(
        "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows),
        encoding="utf-8",
    )
    config = tmp_path / "config.json"
    config.write_text(json.dumps(CONFIG), encoding="utf-8")
    res = subprocess.run(
        [
            sys.executable,
            str(LEDGER_PY),
            "--ledger",
            str(ledger),
            "ready",
            "--owner",
            owner,
            "--config",
            str(config),
        ],
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0, res.stderr
    return json.loads(res.stdout)


def test_ready_returns_routed_row_for_its_role(tmp_path):
    rows = [
        {"id": "T-1", "state": "todo", "owner": "narrative", "finding_class": "drift"},
        {"id": "T-2", "state": "todo", "owner": "systems", "finding_class": "drift"},
        {"id": "T-3", "state": "closed", "owner": "narrative", "finding_class": "drift"},
    ]
    result = run_ready(tmp_path, rows, "narrative")
    assert result["tier"] == "bounded_ready"
    assert [item["id"] for item in result["items"]] == ["T-1"]


def test_ready_precedence_order_holds(tmp_path):
    governance_row = {
        "id": "T-GOV",
        "state": "todo",
        "finding_class": "unchallenged_dimension",
    }
    reopened_row = {
        "id": "T-REV",
        "state": "reopened",
        "owner": "manager",
        "finding_class": "drift",
    }
    result = run_ready(tmp_path, [governance_row, reopened_row], "manager")
    assert result["tier"] == "revisit_due"
    assert [item["id"] for item in result["items"]] == ["T-REV"]
    result = run_ready(tmp_path, [governance_row], "manager")
    assert result["tier"] == "governance"
    assert [item["id"] for item in result["items"]] == ["T-GOV"]


def test_ready_governance_tier_respects_reserved_capacity(tmp_path):
    rows = [
        {"id": "T-G1", "state": "todo", "finding_class": "governance_by_copy"},
        {"id": "T-G2", "state": "todo", "finding_class": "governance_by_copy"},
    ]
    result = run_ready(tmp_path, rows, "systems")
    assert result["tier"] == "governance"
    assert [item["id"] for item in result["items"]] == ["T-G1"]


def test_ready_owner_with_no_routed_rows_gets_fallback_direction(tmp_path):
    rows = [
        {"id": "T-1", "state": "closed", "owner": "systems", "finding_class": "drift"},
    ]
    result = run_ready(tmp_path, rows, "systems")
    assert result["tier"] == "discovery_cadence"
    assert result["items"], "fallback must name the next lawful act, never nothing"
    assert result["items"][0]["act"] == "discovery_cadence"
    assert result["items"][0]["cadence"] == "every_6_rounds"


def test_ready_verifier_selects_implemented_unverified(tmp_path):
    rows = [
        {"id": "T-V1", "state": "implemented_unverified", "owner": "verifier"},
        {"id": "T-V2", "state": "todo", "owner": "verifier"},
    ]
    result = run_ready(tmp_path, rows, "verifier")
    assert result["tier"] == "bounded_ready"
    assert [item["id"] for item in result["items"]] == ["T-V1"]


def test_ready_is_read_only(tmp_path):
    ledger = tmp_path / "defects.jsonl"
    rows = [{"id": "T-1", "state": "todo", "owner": "manager", "finding_class": "drift"}]
    ledger.write_text(
        "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows),
        encoding="utf-8",
    )
    config = tmp_path / "config.json"
    config.write_text(json.dumps(CONFIG), encoding="utf-8")
    before = ledger.read_bytes()
    res = subprocess.run(
        [
            sys.executable,
            str(LEDGER_PY),
            "--ledger",
            str(ledger),
            "ready",
            "--owner",
            "manager",
            "--config",
            str(config),
        ],
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0, res.stderr
    assert ledger.read_bytes() == before


def test_ready_rejects_unknown_owner(tmp_path):
    ledger = tmp_path / "defects.jsonl"
    ledger.write_text("", encoding="utf-8")
    config = tmp_path / "config.json"
    config.write_text(json.dumps(CONFIG), encoding="utf-8")
    res = subprocess.run(
        [
            sys.executable,
            str(LEDGER_PY),
            "--ledger",
            str(ledger),
            "ready",
            "--owner",
            "builder_slices",
            "--config",
            str(config),
        ],
        capture_output=True,
        text=True,
    )
    assert res.returncode != 0
    assert "not a role key" in res.stderr
