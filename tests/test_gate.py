"""Gate, schema, and constants accessor tests."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(ROOT / "tools" / "gate"))
sys.path.insert(0, str(ROOT))

import check as gate  # noqa: E402
from sim.constants import Constants  # noqa: E402


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_gate_convicts_drift_fixture():
    result = gate.run_gate(FIXTURES)
    hits = [f for f in result["findings"] if f["lint_id"] == "L-03S"]
    assert hits, result["findings"]
    assert any("drift_lane_fixture" in f["path"] for f in hits)


def test_gate_convicts_unchallenged_dimension_fixture():
    result = gate.run_gate(FIXTURES)
    hits = [f for f in result["findings"] if f["lint_id"] == "L-16S"]
    assert hits, result["findings"]
    assert any("dimension_challenge_fixture" in f["path"] for f in hits)


def test_gate_repo_wide_excludes_negative_fixtures():
    result = gate.run_gate(ROOT)
    fixture_hits = [
        f for f in result["findings"]
        if f["path"].startswith("tests/fixtures/") and f["lint_id"] in {"L-03S", "L-16S"}
    ]
    assert fixture_hits == [], fixture_hits
    non_content_gate_hits = [
        f for f in result["findings"]
        if f["blocking"] and f["lint_id"] not in {"CE-04", "L-33", "GATE-HEADLESS"}
    ]
    assert non_content_gate_hits == [], non_content_gate_hits


def test_gate_include_fixtures_convicts_l03s_and_l16s():
    result = gate.run_gate(ROOT, include_fixtures=True)
    l03_hits = [f for f in result["findings"] if f["lint_id"] == "L-03S" and f["path"] == "tests/fixtures/drift_lane_fixture.md"]
    l16_hits = [f for f in result["findings"] if f["lint_id"] == "L-16S" and f["path"] == "tests/fixtures/dimension_challenge_fixture.json"]
    assert len(l03_hits) == 1, result["findings"]
    assert len(l16_hits) == 1, result["findings"]


def test_gate_declares_not_implemented_rows():
    result = gate.run_gate(FIXTURES)
    declared = {item["lint_id"] for item in result["declared_not_implemented"]}
    assert {"L-01", "L-04", "L-12", "L-21"} <= declared


def test_seed_draw_fixture_conforms_and_covers_both_decisions():
    schema = load(ROOT / "data" / "schemas" / "seed-register.schema.json")
    data = load(FIXTURES / "seed_draw_fixture.json")
    errors = list(Draft202012Validator(schema).iter_errors(data))
    assert errors == []
    decisions = [event["decision"] for row in data for event in row["draw_events"]]
    assert "drawn" in decisions and "refused" in decisions
    drawn = [e for row in data for e in row["draw_events"] if e["decision"] == "drawn"][0]
    refused = [e for row in data for e in row["draw_events"] if e["decision"] == "refused"][0]
    assert drawn["draw_reason"] and drawn["no_draw_reason"] is None
    assert refused["no_draw_reason"] and refused["draw_reason"] is None


def test_augmentation_refusal_fixture_yield_is_none():
    data = load(FIXTURES / "augmentation_refusal_fixture.json")
    assert data["yield"] == {
        "new_properties": [],
        "new_dimensions": [],
        "new_relations": [],
        "connectivity_links": [],
    }


def test_dimension_fixture_shape_and_empty_challenge_records():
    schema = load(ROOT / "data" / "schemas" / "dimension-register.schema.json")
    data = load(FIXTURES / "dimension_challenge_fixture.json")
    errors = list(Draft202012Validator(schema).iter_errors(data))
    assert errors == []
    assert data["axes"] and data["challenge"]["records"] == []


def test_canonical_json_files_validate_against_schemas():
    assets = ROOT / "assets"
    if not assets.exists():
        pytest.skip("assets not present yet")
    checked = 0
    for asset in sorted(assets.rglob("*.json")):
        schema_path = gate.schema_for_asset(asset, ROOT)
        if schema_path is None:
            continue
        schema = load(schema_path)
        errors = list(Draft202012Validator(schema).iter_errors(load(asset)))
        assert errors == [], f"{asset}: {errors}"
        checked += 1
    assert checked >= 1


def test_constants_accessor_matches_file():
    data = load(ROOT / "assets" / "constants.json")
    accessor = Constants.load(ROOT / "assets" / "constants.json")
    assert accessor.raw() == data
    for key, value in data.items():
        assert accessor.section(key) == value
    assert accessor.zone_ids() == data["zone_ids"]
    assert accessor.power_thermal_spec() == data["power_thermal_spec"]
    assert accessor.ep_slots() == data["ep_slots"]


def test_per_slice_exit_reachability_gate():
    import subprocess
    res = subprocess.run(
        [sys.executable, str(ROOT / "sim" / "dt_sim_validator.py"), "--check-exit-reachability-dir", str(ROOT / "data" / "slices")],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )
    assert res.returncode == 0, res.stderr or res.stdout
    payload = json.loads(res.stdout)
    assert payload["status"] == "PASS"
    assert payload["total_slices"] >= 6
    assert payload["unreachable_slices"] == []


def test_loop_config_prop_chk_03_bounds():
    cfg = load(ROOT / "loop" / "config.json")
    bounds = cfg.get("bounds")
    assert isinstance(bounds, dict), "loop/config.json missing bounds block (INTAKE-11-4)"
    assert bounds["slice_01_dag_edge_floor"] >= 9
    assert bounds["slice_01_min_nodes"] >= 4
    assert bounds["max_unmitigated_failure_modes_per_slice"] == 0
    assert bounds["max_unbounded_emergent_interactions_per_slice"] == 0
    s1 = load(ROOT / "data" / "slices" / "slice_01_act1_opening.json")
    assert len(s1.get("verbs_and_transitions", [])) >= bounds["slice_01_dag_edge_floor"]
    assert len(s1.get("scenes_and_nodes", [])) >= bounds["slice_01_min_nodes"]


def test_regression_set_rejects_self_referential_source_target():
    import tempfile
    sys.path.insert(0, str(ROOT / "sim"))
    import dt_sim_validator as dtv  # noqa: E402
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
        json.dump({
            "cases": [{
                "id": "SYNTH-SELF-REF",
                "kind": "text_guard",
                "assertion_source": "docs/instances/pillar_breadth_audit.json",
                "path": "docs/instances/pillar_breadth_audit.json",
                "assertion": {"must_contain": ["genshin_bar"]},
            }]
        }, tf)
        tmp_path = tf.name
    try:
        res = dtv.check_regression_set(tmp_path, fixture_root=str(ROOT))
        assert res["status"] != "PASS", f"Expected FAIL on self-referential case, got {res}"
        assert res["failed"] == 1
        assert any("GOV-A06" in r for r in res["cases"][0]["reasons"])
    finally:
        Path(tmp_path).unlink(missing_ok=True)
