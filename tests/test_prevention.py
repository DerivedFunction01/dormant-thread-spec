#!/usr/bin/env python3
"""Tests for the prevention checks L-34 to L-38 and tools/instance_check.py.

Each gate check is exercised in both directions against a planted fixture
root built under tmp_path: the clean form passes and the planted defect
form is convicted. The instance checker is exercised for generation,
determinism of state computation, and --check staleness.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "gate"))
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT))

import check as gate  # noqa: E402
import instance_check  # noqa: E402


def findings_for(check_fn, root: Path, lint_id: str):
    findings: list = []
    check_fn(root, findings)
    return [f for f in findings if f["lint_id"] == lint_id]


# --- L-34 stale cross-reference -------------------------------------------

def _lane_root(tmp_path: Path) -> Path:
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "LANE-A-HARDWARE.md").write_text(
        "Section 21: Cluster A Hardware\n"
        "21.3 Disturbed-Ground Thermal Creep Bounds\n"
        "22. Cluster A Hardware Contracts\n",
        encoding="utf-8",
    )
    return tmp_path


def test_l34_clean_references_pass(tmp_path):
    root = _lane_root(tmp_path)
    citing = root / "docs" / "lanes" / "LANE-B-MAGIC.md"
    citing.write_text(
        "Parity across LANE-A Sec 21.3, LANE-A Section 21, and LANE-A Sec 22.\n",
        encoding="utf-8",
    )
    assert findings_for(gate.check_l34, root, "L-34") == []


def test_l34_renumbered_section_is_convicted(tmp_path):
    root = _lane_root(tmp_path)
    citing = root / "docs" / "lanes" / "LANE-B-MAGIC.md"
    citing.write_text(
        "Parity across LANE-A Sec 25.2 (renumbered with no reference updates).\n",
        encoding="utf-8",
    )
    hits = findings_for(gate.check_l34, root, "L-34")
    assert len(hits) == 1 and "25.2" in hits[0]["message"]


def test_l34_subsection_removal_is_convicted(tmp_path):
    root = _lane_root(tmp_path)
    (root / "docs" / "lanes" / "LANE-A-HARDWARE.md").write_text(
        "Section 21: Cluster A Hardware\n",
        encoding="utf-8",
    )
    citing = root / "docs" / "lanes" / "LANE-B-MAGIC.md"
    citing.write_text("Parity across LANE-A Sec 21.3.\n", encoding="utf-8")
    hits = findings_for(gate.check_l34, root, "L-34")
    assert len(hits) == 1 and "21.3" in hits[0]["message"]


# --- L-35 slice-pin parity -------------------------------------------------

def _pin_root(tmp_path: Path, pin: str) -> Path:
    slices = tmp_path / "data" / "slices"
    slices.mkdir(parents=True)
    (slices / "slice_01.json").write_text('{"a": 1}\n', encoding="utf-8")
    tests = tmp_path / "tests"
    tests.mkdir()
    (tests / "regression_cases_offline.json").write_text(
        json.dumps({"cases": [{
            "id": "RC-SLICE-01",
            "slice_path": "data/slices/slice_01.json",
            "slice_sha256": pin,
        }]}, indent=2),
        encoding="utf-8",
    )
    return tmp_path


def test_l35_matching_pin_passes(tmp_path):
    pin = hashlib.sha256(b'{"a": 1}\n').hexdigest()
    root = _pin_root(tmp_path, pin)
    assert findings_for(gate.check_l35, root, "L-35") == []


def test_l35_stale_pin_is_convicted(tmp_path):
    root = _pin_root(tmp_path, "0" * 64)
    hits = findings_for(gate.check_l35, root, "L-35")
    assert len(hits) == 1 and "RC-SLICE-01" in hits[0]["message"]


# --- L-36 ledger enum parity ----------------------------------------------

def _ledger_root(tmp_path: Path, rows: list[dict]) -> Path:
    data_dir = tmp_path / "tools" / "gate" / "data"
    data_dir.mkdir(parents=True)
    shutil.copy(ROOT / "tools" / "gate" / "data" / "ledger-enums.json",
                data_dir / "ledger-enums.json")
    ledger = tmp_path / "ledger"
    ledger.mkdir()
    (ledger / "defects.jsonl").write_text(
        "".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    return tmp_path


def test_l36_declared_values_and_exempted_mirror_pass(tmp_path):
    root = _ledger_root(tmp_path, [
        {"id": "T-1", "state": "todo", "priority": "unrated", "severity": "unrated"},
        {"id": "T-2", "state": "closed", "priority": "P1", "severity": "blocking"},
        {"id": "T-3", "state": "implemented_unverified", "priority": "P2", "severity": "non_blocking"},
    ])
    assert findings_for(gate.check_l36, root, "L-36") == []


def test_l36_novel_enum_is_convicted(tmp_path):
    root = _ledger_root(tmp_path, [
        {"id": "T-3", "state": "active_unverified", "priority": "unrated", "severity": "unrated"},
    ])
    hits = findings_for(gate.check_l36, root, "L-36")
    assert len(hits) == 1 and "active_unverified" in hits[0]["message"]


def test_l36_unexempted_disagreement_is_convicted(tmp_path):
    root = _ledger_root(tmp_path, [
        {"id": "T-4", "state": "closed", "status": "open", "priority": "P1", "severity": "blocking"},
    ])
    hits = findings_for(gate.check_l36, root, "L-36")
    assert len(hits) == 1 and "legacy key" in hits[0]["message"]


def test_l36_priority_severity_mismatch_and_missing_are_convicted(tmp_path):
    root = _ledger_root(tmp_path, [
        {"id": "T-5", "state": "open", "priority": "P0", "severity": "non_blocking"},
        {"id": "T-6", "state": "open"},
    ])
    hits = findings_for(gate.check_l36, root, "L-36")
    assert len(hits) == 3
    msgs = " | ".join(h["message"] for h in hits)
    assert "T-5" in msgs and "mismatch" in msgs
    assert "T-6" in msgs and "priority" in msgs and "severity" in msgs


# --- L-37 Drive-identifier scan -------------------------------------------

def test_l37_clean_tokens_pass(tmp_path):
    docs = tmp_path / "docs"
    docs.mkdir(parents=True)
    (docs / "note.md").write_text(
        "Hash 1f7f3beafc641607c60c94212f4e4e29aa144e82617c934f1c594efe60af5a1b "
        "and CANONICAL-CONSTANTS-AND-ZONE-LOCK-v0 and "
        "https://example.com/1f_OzAxYEvOwYf4MAkJrufeR07mfCFT4wHWpqTDgLWoc stand here.\n",
        encoding="utf-8",
    )
    assert findings_for(gate.check_l37, tmp_path, "L-37") == []


def test_l37_drive_identifier_is_convicted(tmp_path):
    docs = tmp_path / "docs"
    docs.mkdir(parents=True)
    (docs / "note.md").write_text(
        "Verified in SEED-GAP-AUDIT-23.md "
        "(" + "1f_OzAxYEvOwYf4MAkJrufe" + "R07mfCFT4wHWpqTDgLWoc" + "), truncated.\n",
        encoding="utf-8",
    )
    hits = findings_for(gate.check_l37, tmp_path, "L-37")
    assert len(hits) == 1


def test_l37_ledger_source_identifier_is_convicted(tmp_path):
    ledger = tmp_path / "ledger"
    ledger.mkdir(parents=True)
    (ledger / "defects.jsonl").write_text(
        json.dumps({"id": "GAP-1", "source": "gap spec " + "1Ab2Cd3Ef4_Gh5Ij" + "6Kl7Mn8Op9Qr0St1Uv"}) + "\n",
        encoding="utf-8",
    )
    hits = findings_for(gate.check_l37, tmp_path, "L-37")
    assert len(hits) == 1


# --- L-38 banned dash scan -------------------------------------------------

def _dash_root(tmp_path: Path, body: str) -> Path:
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "LANE-A-HARDWARE.md").write_text(body, encoding="utf-8")
    return tmp_path


def test_l38_clean_prose_passes(tmp_path):
    root = _dash_root(tmp_path, "Power: 4.0 to 6.0 W, total: 16.0 W.\n")
    assert findings_for(gate.check_l38, root, "L-38") == []


def test_l38_em_dash_in_prose_is_convicted(tmp_path):
    root = _dash_root(tmp_path, "Power budget \u2014 the rail holds.\n")
    hits = findings_for(gate.check_l38, root, "L-38")
    assert len(hits) == 1 and "em dash" in hits[0]["message"]


def test_l38_en_dash_in_code_fence_passes(tmp_path):
    root = _dash_root(tmp_path, "```\nrange 4.0\u20136.0\n```\nClean prose.\n")
    assert findings_for(gate.check_l38, root, "L-38") == []


# --- tools/instance_check.py ----------------------------------------------

def _instance_root(tmp_path: Path) -> Path:
    skill_dir = tmp_path / "skills" / "review" / "demo_skill"
    skill_dir.mkdir(parents=True)
    core = "Intro line.\n\n**The demo sentinel.**\nIt governs the demo.\n"
    (skill_dir / "SKILL.md").write_text(core, encoding="utf-8")
    block = "**The demo sentinel.**\nIt governs the demo."
    against = hashlib.sha256(block.encode("utf-8")).hexdigest()
    instances = tmp_path / "docs" / "instances"
    instances.mkdir(parents=True)
    (instances / "demo_skill.json").write_text(
        json.dumps([{
            "anchor": {"item": "demo-item", "module": "SKILL.md"},
            "against": against,
            "basis": "fixture basis",
            "kind": "declare",
            "sentinel": "**The demo sentinel.**",
            "summary": "Demo declaration",
            "value": {"bound": 1},
        }], indent=2),
        encoding="utf-8",
    )
    return tmp_path


def test_instance_check_current_state_and_view(tmp_path):
    root = _instance_root(tmp_path)
    rows = instance_check.spec_rows(root / "docs" / "instances" / "demo_skill.json", root)
    assert [state for _, state, _ in rows] == ["current"]
    view = instance_check.render_view("demo_skill", rows)
    assert "## Demo declaration" in view
    assert "State: current" in view


def test_instance_check_orphaned_when_sentinel_moves(tmp_path):
    root = _instance_root(tmp_path)
    spec = root / "docs" / "instances" / "demo_skill.json"
    entries = json.loads(spec.read_text(encoding="utf-8"))
    entries[0]["sentinel"] = "**A sentinel the core does not carry.**"
    spec.write_text(json.dumps(entries, indent=2), encoding="utf-8")
    rows = instance_check.spec_rows(spec, root)
    assert [state for _, state, _ in rows] == ["orphaned"]


def test_instance_check_cli_check_mode(tmp_path):
    import subprocess
    root = _instance_root(tmp_path)
    script = ROOT / "tools" / "instance_check.py"
    gen = subprocess.run(
        [sys.executable, str(script), "--root", str(root)],
        capture_output=True, text=True)
    assert gen.returncode == 0, gen.stdout + gen.stderr
    view = root / "docs" / "instances" / "demo_skill.extensions.md"
    assert view.exists()
    ok = subprocess.run(
        [sys.executable, str(script), "--root", str(root), "--check"],
        capture_output=True, text=True)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    view.write_text(view.read_text(encoding="utf-8") + "hand edit\n", encoding="utf-8")
    stale = subprocess.run(
        [sys.executable, str(script), "--root", str(root), "--check"],
        capture_output=True, text=True)
    assert stale.returncode == 1
    assert "demo_skill.extensions.md" in stale.stdout
