#!/usr/bin/env python3
"""Tests for BEGIN-03 schedule inventory, BEGIN-06 schema, and GAP-BOTW-14 backfill."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "tools" / "schedule_inventory.py"


def _validate_round_ledger_entry(entry: dict, schema: dict, valid_class_ids: set[str]) -> list[str]:
    errors: list[str] = []
    for field in schema["required_f11_fields"]:
        if field not in entry:
            errors.append(f"missing required field: {field}")
    pca = entry.get("per_class_additions")
    if "per_class_additions" in entry:
        if not isinstance(pca, dict):
            errors.append("per_class_additions must be a dict")
        else:
            for cid, items in pca.items():
                if cid not in valid_class_ids:
                    errors.append(f"unknown class_id in per_class_additions: {cid}")
                if not isinstance(items, list) or not all(isinstance(x, str) for x in items):
                    errors.append(f"per_class_additions[{cid}] must be list[str]")
    challenged = entry.get("challenged_classes_in_round")
    if "challenged_classes_in_round" in entry:
        if not isinstance(challenged, list):
            errors.append("challenged_classes_in_round must be a list")
        else:
            for cid in challenged:
                if cid not in valid_class_ids:
                    errors.append(f"unknown class_id in challenged_classes_in_round: {cid}")
    return errors


def test_schedule_inventory_double_run_determinism(tmp_path):
    out1 = tmp_path / "inv1.md"
    out2 = tmp_path / "inv2.md"
    r1 = subprocess.run([sys.executable, str(SCRIPT), "--output", str(out1)], capture_output=True, text=True)
    r2 = subprocess.run([sys.executable, str(SCRIPT), "--output", str(out2)], capture_output=True, text=True)
    assert r1.returncode == 0, r1.stderr
    assert r2.returncode == 0, r2.stderr
    b1 = out1.read_text(encoding="utf-8")
    b2 = out2.read_text(encoding="utf-8")
    assert b1 == b2
    assert "Input fingerprint: " in b1
    assert "STATUS_PAUSED" not in b1
    assert "bounded_ready" not in b1


def test_schedule_inventory_check_passes():
    r = subprocess.run([sys.executable, str(SCRIPT), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_schedule_inventory_negative_cadence_mutation_fails(tmp_path):
    cfg = json.loads((ROOT / "loop" / "config.json").read_text(encoding="utf-8"))
    # Mutate verifier cadence to every 15m (4 wakes/hr) so review share exceeds 20% cap
    cfg["roles"]["verifier"]["cadence"] = "every_15m_at_00_15_30_45"
    mut_cfg = tmp_path / "config_mut.json"
    mut_cfg.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    out = tmp_path / "inv_mut.md"
    r = subprocess.run(
        [sys.executable, str(SCRIPT), "--config", str(mut_cfg), "--output", str(out)],
        capture_output=True,
        text=True,
    )
    assert r.returncode != 0
    assert "exceeds declared cap" in r.stderr


def test_round_ledger_entry_schema_positive_and_negative():
    cfg = json.loads((ROOT / "loop" / "config.json").read_text(encoding="utf-8"))
    schema = cfg["round_ledger_entry_schema"]
    classes = json.loads((ROOT / schema["class_id_source"]).read_text(encoding="utf-8"))
    valid_ids = {c["class_id"] for c in classes}

    good = {
        "round_id": "R-014",
        "per_class_additions": {"hardware": ["item_a"]},
        "challenged_classes_in_round": ["hardware"],
    }
    assert _validate_round_ledger_entry(good, schema, valid_ids) == []

    good_empty = {
        "round_id": "R-015",
        "per_class_additions": {},
        "challenged_classes_in_round": [],
    }
    assert _validate_round_ledger_entry(good_empty, schema, valid_ids) == []

    bad_unknown = {
        "round_id": "R-016",
        "per_class_additions": {"not_a_real_class": ["x"]},
        "challenged_classes_in_round": [],
    }
    errs = _validate_round_ledger_entry(bad_unknown, schema, valid_ids)
    assert any("unknown class_id" in e for e in errs)

    bad_missing = {
        "round_id": "R-017",
        "challenged_classes_in_round": [],
    }
    errs2 = _validate_round_ledger_entry(bad_missing, schema, valid_ids)
    assert any("missing required field: per_class_additions" in e for e in errs2)


def test_ledger_defects_backfill_invariants():
    rows = [
        json.loads(line)
        for line in (ROOT / "ledger" / "defects.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(rows) == 253
    rated = 0
    unrated = 0
    for row in rows:
        assert "status" not in row
        p = row["priority"]
        s = row["severity"]
        if p in ("P0", "P1"):
            assert s == "blocking"
            rated += 1
        elif p in ("P2", "P3"):
            assert s == "non_blocking"
            rated += 1
        else:
            assert p == "unrated"
            assert s == "unrated"
            assert row.get("rating_source") == "backfill_unrated_legacy"
            unrated += 1
    assert rated == 63
    assert unrated == 190
