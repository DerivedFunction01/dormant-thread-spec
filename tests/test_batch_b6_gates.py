#!/usr/bin/env python3
"""Unit and regression tests for Separate Builder Batch B-6 (GAP-BOTW-13, GAP-SUBN-14, GAP-FRIR-13, GAP-FRIR-14)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "gate"))
sys.path.insert(0, str(ROOT / "sim"))
sys.path.insert(0, str(ROOT))

import check as gate  # noqa: E402
import dt_sim_validator as sim_val  # noqa: E402


# --- 1. L-39 / GAP-BOTW-13 -------------------------------------------------

def test_l39_passes_on_live_repo():
    res = sim_val.check_botw_mushoku_invariants(ROOT)
    assert res["status"] == "PASS", f"BOTW/Mushoku invariants failed: {res}"
    findings: list = []
    gate.check_l39(ROOT, findings)
    assert findings == [], f"L-39 unexpected findings: {findings}"


def test_l39_fails_on_xl_s4_01_unspecified_regression(tmp_path: Path):
    # Minimal mirror of ssot + sim + slice_04 with regressed status
    (tmp_path / "sim").mkdir()
    (tmp_path / "data" / "slices").mkdir(parents=True)
    (tmp_path / "docs" / "lanes").mkdir(parents=True)
    (tmp_path / "sim" / "dormant_thread_ssot.py").write_text(
        (ROOT / "sim" / "dormant_thread_ssot.py").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (tmp_path / "sim" / "dt_sim_validator.py").write_text(
        (ROOT / "sim" / "dt_sim_validator.py").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (tmp_path / "docs" / "lanes" / "LANE-K-NARRATIVE-BRANCHES-ENDINGS.md").write_text(
        (ROOT / "docs" / "lanes" / "LANE-K-NARRATIVE-BRANCHES-ENDINGS.md").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    s4 = json.loads((ROOT / "data" / "slices" / "slice_04_pioneer_origin_mana_compute.json").read_text(encoding="utf-8"))
    for row in s4["cross_lane_checks"]:
        if row["check_id"] == "XL-S4-01":
            row["status"] = "unspecified"
    (tmp_path / "data" / "slices" / "slice_04_pioneer_origin_mana_compute.json").write_text(
        json.dumps(s4),
        encoding="utf-8",
    )
    findings: list = []
    gate.check_l39(tmp_path, findings)
    assert any("status must be 'specified'" in f["message"] for f in findings)


# --- 2. GAP-SUBN-14 regressions --------------------------------------------

def test_n_z7b_stalemate_unspecified_absent_everywhere():
    targets = [
        ROOT / "data" / "slices" / "slice_06_act3_endings_matrix_r20.json",
        ROOT / "docs" / "lanes" / "LANE-K-NARRATIVE-BRANCHES-ENDINGS.md",
        ROOT / "graph" / "storyline.json",
        ROOT / "exports" / "storyline" / "act_3_finale.json",
    ]
    for p in targets:
        txt = p.read_text(encoding="utf-8")
        assert "N-Z7B-STALEMATE-UNSPECIFIED" not in txt, f"Found retired token in {p}"
        assert "N-Z7B-STALEMATE-FALLBACK" in txt, f"Missing canonical fallback token in {p}"


def test_xl_s4_01_specified_values_exact():
    s4_path = ROOT / "data" / "slices" / "slice_04_pioneer_origin_mana_compute.json"
    raw = s4_path.read_text(encoding="utf-8")
    assert '"xl_s4_01_placeholder"' not in raw
    assert '"xl_s4_01_spec"' in raw
    data = json.loads(raw)
    row = next(r for r in data["cross_lane_checks"] if r["check_id"] == "XL-S4-01")
    assert row["status"] == "specified"
    assert row["specified_values"] == {
        "nominal_e4_bps": 450,
        "hardcore_e4_bps": 562,
        "passive_cool_bps": 300,
        "shunt_throttle_at_bps": 9500,
        "shunt_throttle_net_bps": -75,
    }


# --- 3. L-40 / GAP-FRIR-13 & GAP-FRIR-14 -----------------------------------

def test_l40_passes_on_live_repo():
    findings: list = []
    gate.check_l40(ROOT, findings)
    assert findings == [], f"L-40 unexpected findings on live repo: {findings}"


def test_l40_catches_midfile_eof_sentinel(tmp_path: Path):
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "LANE-Z-TEST.md").write_text(
        "## Section 1\nBody text.\nEOF\n## Section 2\nMore text.\n",
        encoding="utf-8",
    )
    findings: list = []
    gate.check_l40(tmp_path, findings)
    assert any("mid-file EOF sentinel" in f["message"] for f in findings)


def test_l40_catches_duplicate_h2_h3_headings(tmp_path: Path):
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "LANE-Z-TEST.md").write_text(
        "## Alpha\nBody 1.\n### Sub\nBody 2.\n## Alpha\nBody 3.\n",
        encoding="utf-8",
    )
    findings: list = []
    gate.check_l40(tmp_path, findings)
    assert any("duplicate H2/H3 heading 'alpha'" in f["message"] for f in findings)


def test_l40_monolithic_evil_vs_technical_monolithic(tmp_path: Path):
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    # Technical uses must NOT trigger
    (lanes / "LANE-TECH.md").write_text(
        "Never jumps in one monolithic delta.\nSingle-stage monolithic cargo carrier.\n",
        encoding="utf-8",
    )
    findings_clean: list = []
    gate.check_l40(tmp_path, findings_clean)
    assert findings_clean == []

    # Guardrail wording must NOT trigger
    (lanes / "LANE-GUARD.md").write_text(
        "Guardrail: no polity may be authored as a monolithic-evil faction.\n",
        encoding="utf-8",
    )
    findings_guard: list = []
    gate.check_l40(tmp_path, findings_guard)
    assert findings_guard == []

    # Unqualified monolithic_evil MUST trigger
    (lanes / "LANE-BAD.md").write_text(
        "The guild is a monolithic_evil cabal bent on destruction.\n",
        encoding="utf-8",
    )
    findings_bad: list = []
    gate.check_l40(tmp_path, findings_bad)
    assert any("monolithic-evil" in f["message"] for f in findings_bad)


def test_author_splice_no_false_positives_and_catches_real_hits(tmp_path: Path):
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    # Safe terms explicitly required not to false-positive
    (lanes / "LANE-SAFE.md").write_text(
        "Contributor: Nadia Ferns.\nProvenance: Frieren seed benchmark.\n"
        "TOWN-06: Thermal Basin Apothecary and Grove Village.\n",
        encoding="utf-8",
    )
    findings_safe: list = []
    gate.check_author_splice(tmp_path, findings_safe)
    assert findings_safe == []

    # Real-world author splice + non-canonical TOWN-06 + charcoal camp MUST trigger
    (lanes / "LANE-BAD.md").write_text(
        "Written by Brandon Sanderson near the charcoal camp.\n"
        "TOWN-06: Apothecary and Healer Grove Village.\n",
        encoding="utf-8",
    )
    findings_bad: list = []
    gate.check_author_splice(tmp_path, findings_bad)
    msgs = " | ".join(f["message"] for f in findings_bad)
    assert "Brandon Sanderson" in msgs
    assert "charcoal camp" in msgs
    assert "non-canonical TOWN-06 display name" in msgs


def test_lane_l_retired_alias_echo_scrubbed():
    txt = (ROOT / "docs" / "lanes" / "LANE-L-FIRST-CONTACT-SEEDBANK-CULTURE.md").read_text(encoding="utf-8")
    lines = txt.splitlines()
    assert "Hearth-Singer Nera Veld" in lines[747]
    assert "retired Conflict Triangle" not in lines[747]
    assert "Hearth-Singer Nera Veld" in lines[951]
    assert "retired Conflict Triangle" not in lines[951]


def test_botw_weather_stack_cap_live_check():
    from sim import dt_sim_validator
    res = dt_sim_validator.check_botw_mushoku_invariants(str(ROOT))
    assert "botw_weather_stack_cap" in res["checks"]
    assert res["checks"]["botw_weather_stack_cap"] is True
