"""Unit tests for Dormant Thread sim harness and SSOT module (Track C)."""

from __future__ import annotations

import ast
from pathlib import Path
import sys
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from sim import dormant_thread_ssot as ssot
from sim import dt_sim_validator as val
import sim.constants as sim_constants


def test_ssot_unique_cognition_budget_and_xl_s4_01_spec() -> None:
    """Check 1: No duplicate class defs, PodCognitionSpec exists, XL_S4_01_SPEC renamed."""
    src_path = Path(ssot.__file__).resolve()
    tree = ast.parse(src_path.read_text(encoding="utf-8"), filename=str(src_path))
    class_names = [node.name for node in tree.body if isinstance(node, ast.ClassDef)]
    assert len(class_names) == len(set(class_names)), f"Duplicate classes: {class_names}"
    assert "CognitionBudgetSpec" in class_names
    assert "PodCognitionSpec" in class_names
    assert "XlS4OriginDeltaSpec" in class_names
    assert "XlS4OriginDeltaPlaceholder" not in class_names

    assert ssot.COGNITION_BUDGET_SPEC.local_flash_capacity_gb == 64.0
    assert ssot.POD_COGNITION_SPEC.pod_working_set_gb == 10.0
    assert ssot.POD_COGNITION_SPEC.pod_archive_tb == 8.0
    assert ssot.POD_COGNITION_SPEC.zero_runtime_llm_api is True
    assert ssot.POD_COGNITION_SPEC.onboard_mode == "DETERMINISTIC_COMPILED_POLICY"
    assert ssot.POD_COGNITION_SPEC.pod_mode == "LOCAL_BOUNDED_REASONER"
    assert ssot.POD_COGNITION_SPEC.pruning_tradeoff_active is True

    assert hasattr(ssot, "XL_S4_01_SPEC")
    assert not hasattr(ssot, "XL_S4_01_PLACEHOLDER")
    assert ssot.XL_S4_01_SPEC.default_value == 450.0
    assert ssot.run_self_check()["status"] == "PASS"


def test_apply_effect_all_five_real_slice_effects() -> None:
    """Check 2: All 5 non-simple real slice effects execute accurately."""
    state = {
        "day": 1,
        "battery_mwh": 0,
        "battery_cap_mwh": 564_000,
        "carried_g": 0,
        "ambient_dc": 120,
        "forensic_ledger_bps": 0,
        "current_node": "N-A1-01",
        "spare_bodies_alive": 2,
    }
    # 1. day += 1
    val.apply_effect("day += 1", state)
    assert state["day"] == 2

    # 2. if battery_wh == 0.0 then current_node = N-A1-FAIL-BATTERY else current_node = N-A1-01
    if_eff = "if battery_wh == 0.0 then current_node = N-A1-FAIL-BATTERY else current_node = N-A1-01"
    val.apply_effect(if_eff, state)
    assert state["current_node"] == "N-A1-FAIL-BATTERY"
    state["battery_mwh"] = 100_000
    val.apply_effect(if_eff, state)
    assert state["current_node"] == "N-A1-01"

    # 3. day += 0
    val.apply_effect("day += 0", state)
    assert state["day"] == 2

    # 4. unrest_idx -= 5 (missing numeric key initialized to 0)
    val.apply_effect("unrest_idx -= 5", state)
    assert state["unrest_idx"] == -5

    # 5. spare_bodies_alive-=1 (no spaces around -=)
    val.apply_effect("spare_bodies_alive-=1", state)
    assert state["spare_bodies_alive"] == 1


def test_apply_effect_fail_closed_effect_parse_01() -> None:
    """Check 3: Unparsed effect raises ValueError, rejects atomically, emits P0 EFFECT-PARSE-01."""
    state = {
        "current_node": "N-1",
        "battery_mwh": 200_000,
        "battery_cap_mwh": 564_000,
        "carried_g": 0,
        "day": 0,
        "time_slot": "DAWN",
        "act_2_boundary_crossed": True,
    }
    snapshot = dict(state)
    with pytest.raises(ValueError, match="EFFECT-PARSE-01"):
        val.apply_effect("garbage effect syntax", state)

    verb = {
        "verb_id": "V-BAD-EFF",
        "from_scene": "N-1",
        "to_scene": "N-2",
        "slot_cost": 1,
        "wh_delta": -5.0,
        "kg_delta": 1.0,
        "effects": ["day += 1", "not_a_valid_effect"],
    }
    scenes = {"N-1": {"is_terminal": False}, "N-2": {"is_terminal": True}}
    status, err, payload, out_state = val.apply_verb_atomic(state, verb, scenes)
    assert status == "REJECTED"
    assert err == "ERR_UNKNOWN_OPERATOR"
    assert payload is None
    assert out_state == snapshot
    assert state == snapshot

    findings, bad = val.check_effect_syntax({"verbs_and_transitions": [verb]}, state)
    assert len(bad) == 1
    assert any(f.check_id == "EFFECT-PARSE-01" and f.severity == "P0" for f in findings)


def test_eval_condition_fail_closed() -> None:
    """Check 4: Empty string is True; unparsed condition raises ValueError and rejects atomically."""
    state = {
        "current_node": "N-1",
        "battery_mwh": 200_000,
        "battery_cap_mwh": 564_000,
        "carried_g": 0,
        "day": 0,
        "time_slot": "DAWN",
        "act_2_boundary_crossed": True,
    }
    assert val.eval_condition("", state) is True
    assert val.eval_condition("   ", state) is True
    with pytest.raises(ValueError, match="ERR_UNKNOWN_OPERATOR"):
        val.eval_condition("battery_wh approx 200", state)

    verb = {
        "verb_id": "V-BAD-PRE",
        "from_scene": "N-1",
        "to_scene": "N-2",
        "preconditions": ["totally_unparsed_expr"],
        "effects": [],
    }
    scenes = {"N-1": {"is_terminal": False}, "N-2": {"is_terminal": True}}
    status, err, payload, out_state = val.apply_verb_atomic(state, verb, scenes)
    assert status == "REJECTED"
    assert err == "ERR_UNKNOWN_OPERATOR"
    assert payload is None
    assert out_state == state


def _synthetic_origin_slice() -> dict:
    return {
        "meta": {
            "slice_id": "SYNTH-ORIGIN",
            "target_start_node": "START",
            "target_exit_node": "EXIT",
        },
        "variables": {
            "current_node": {"initial_value": "START", "type": "str"},
            "battery_wh": {"initial_value": 200.0, "type": "float"},
            "mana_compute_origin": {"initial_value": "PLAYER_FULL", "type": "str"},
        },
        "scenes_and_nodes": {
            "START": {"is_terminal": False},
            "EXIT": {"is_terminal": True},
        },
        "verbs_and_transitions": [
            {
                "verb_id": "V-EXIT-PLAYER-FULL",
                "from_scene": "START",
                "to_scene": "EXIT",
                "preconditions": ["mana_compute_origin == PLAYER_FULL"],
                "effects": [],
            },
            {
                "verb_id": "V-EXIT-PLAYER-PARTIAL",
                "from_scene": "START",
                "to_scene": "EXIT",
                "preconditions": ["mana_compute_origin == PLAYER_PARTIAL"],
                "effects": [],
            },
        ],
    }


def test_origin_matrix_independent_bfs() -> None:
    """Check 5: origin_matrix runs independent BFS per origin."""
    data = _synthetic_origin_slice()
    _findings, result = val.run_hsg_and_bots(data, spare_bodies=1, seed=7)
    om = result["bots"]["origin_matrix"]
    assert om["PLAYER_FULL"]["reached_exit"] is True
    assert om["PLAYER_PARTIAL"]["reached_exit"] is True
    assert om["PREDECESSOR_SEEDED"]["reached_exit"] is False


def test_dynamic_skey_differentiates_slice_vars() -> None:
    """Check 6: Dynamic slice variables are included in BFS state key."""
    data = {
        "meta": {
            "slice_id": "SYNTH-DYN-SKEY",
            "target_start_node": "A",
            "target_exit_node": "EXIT",
        },
        "variables": {
            "current_node": {"initial_value": "A", "type": "str"},
            "battery_wh": {"initial_value": 200.0, "type": "float"},
            "key_unlocked": {"initial_value": False, "type": "bool"},
        },
        "scenes_and_nodes": {
            "A": {"is_terminal": False},
            "EXIT": {"is_terminal": True},
        },
        "verbs_and_transitions": [
            {
                "verb_id": "V-UNLOCK",
                "from_scene": "A",
                "to_scene": "A",
                "preconditions": ["key_unlocked == false"],
                "effects": ["key_unlocked = true"],
            },
            {
                "verb_id": "V-GO-EXIT",
                "from_scene": "A",
                "to_scene": "EXIT",
                "preconditions": ["key_unlocked == true"],
                "effects": [],
            },
        ],
    }
    _findings, result = val.run_hsg_and_bots(data, spare_bodies=1, seed=1)
    assert result["hsg"]["exit_reachable"] is True
    assert result["hsg"]["states_explored"] >= 3


def test_hsg_truncated_finding_and_metadata() -> None:
    """Check 7: BFS truncation emits P1 HSG-TRUNCATED and exposes truncated/max_states."""
    scenes = {f"N-{i}": {"is_terminal": False} for i in range(6)}
    scenes["EXIT"] = {"is_terminal": True}
    verbs = [
        {
            "verb_id": f"V-{i}",
            "from_scene": f"N-{i}",
            "to_scene": f"N-{i + 1}",
            "preconditions": [],
            "effects": [],
        }
        for i in range(5)
    ]
    data = {
        "meta": {
            "slice_id": "SYNTH-TRUNC",
            "target_start_node": "N-0",
            "target_exit_node": "EXIT",
        },
        "variables": {
            "current_node": {"initial_value": "N-0", "type": "str"},
            "battery_wh": {"initial_value": 200.0, "type": "float"},
        },
        "scenes_and_nodes": scenes,
        "verbs_and_transitions": verbs,
    }
    findings, result = val.run_hsg_and_bots(data, spare_bodies=1, seed=1, max_states=3)
    assert result["hsg"]["truncated"] is True
    assert result["hsg"]["max_states"] == 3
    assert result["hsg"]["states_explored"] == 3
    assert any(f.check_id == "HSG-TRUNCATED" and f.severity == "P1" for f in findings)


def test_check_dt_rip_pwr_contracts_reads_ssot(monkeypatch: pytest.MonkeyPatch) -> None:
    """Check 8: check_dt_rip_pwr_contracts reads power_thermal_spec from sim.constants."""
    class _FakeConstants:
        def power_thermal_spec(self) -> dict:
            return {
                "mmrtg_bol_w": 100.0,
                "mode_a_bare_sleep_watchdog_max_w": 20.0,
                "battery_capacity_wh": 500.0,
                "zone_7b_entry_floor_wh": 100.0,
            }

    monkeypatch.setattr(sim_constants, "load_constants", lambda path=None: _FakeConstants())
    findings, metrics = val.check_dt_rip_pwr_contracts()
    assert metrics["dt_rip_pwr_01_mmrtg_35yr_w"]["bol"] == 100.0
    assert metrics["tier4_reserve_floor_mwh"] == 100_000
    assert metrics["dt_rip_pwr_03_cold_sag_mwh"]["+20C"]["usable_mwh"] == 500_000
    assert metrics["dt_rip_pwr_03_cold_sag_mwh"]["+20C"]["discretionary_mwh"] == 400_000
    assert any(f.check_id == "PWR-01" for f in findings)


def test_apply_effect_clamp_and_fail_closed() -> None:
    """Check 9: apply_effect supports clamp(<expr>, <lo>, <hi>) and fails closed with EFFECT-PARSE-01."""
    state = {"battery_mwh": 564_000, "battery_cap_mwh": 564_000}
    val.apply_effect("battery_wh = clamp(battery_wh - 528.0, 0.0, 564.0)", state)
    assert state["battery_mwh"] == 36_000

    # Lower bound clamp
    val.apply_effect("battery_wh = clamp(battery_wh - 100.0, 0.0, 564.0)", state)
    assert state["battery_mwh"] == 0

    # Upper bound clamp
    val.apply_effect("battery_wh = clamp(battery_wh + 999.0, 0.0, 564.0)", state)
    assert state["battery_mwh"] == 564_000

    # Fail closed on malformed clamp expressions
    for bad in (
        "battery_wh = clamp(battery_wh - 10.0, 0.0)",
        "battery_wh = clamp(unknown_var - 1.0, 0.0, 564.0)",
        "battery_wh = clamp(battery_wh * 2.0, 0.0, 564.0)",
        "battery_wh = clamp(battery_wh - 1.0, 564.0, 0.0)",
    ):
        with pytest.raises(ValueError, match="EFFECT-PARSE-01"):
            val.apply_effect(bad, dict(state))


def _load_repo_json(rel_path: str) -> dict:
    import json

    return json.loads((REPO_ROOT / rel_path).read_text(encoding="utf-8"))


def test_check_sequence_independence_positive() -> None:
    """GAP-BOTW-09: Real graph/storyline.json passes all 4! = 24 clue permutations and Act 1 callback guard."""
    graph_data = _load_repo_json("graph/storyline.json")
    res = val.check_sequence_independence(graph_data)
    assert res["ok"] is True, res["errors"]
    assert res["permutations_checked"] == 24
    assert res["inv_seq_clue_01"] is True
    assert res["inv_seq_mem_01"] is True


def test_check_sequence_independence_negative() -> None:
    """GAP-BOTW-09: Missing PROM/ALLY guard or non-DIRECT_SENSOR channel fails closed."""
    import copy

    graph_data = _load_repo_json("graph/storyline.json")
    bad_mem = copy.deepcopy(graph_data)
    bad_mem["sequence_independence_invariants"]["INV-SEQ-MEM-01"]["blocked_callback_prefixes_when_false"] = ["PROM"]
    res_mem = val.check_sequence_independence(bad_mem)
    assert res_mem["ok"] is False
    assert any("ALLY" in e for e in res_mem["errors"])

    bad_chan = copy.deepcopy(graph_data)
    bad_chan["clue_graph"]["epistemic_bonus_channel"] = "HEARSAY"
    res_chan = val.check_sequence_independence(bad_chan)
    assert res_chan["ok"] is False
    assert any("DIRECT_SENSOR" in e for e in res_chan["errors"])


def test_check_ending_band_disjointness_positive() -> None:
    """GAP-SUBN-05: Real teaching_balance_bands partition [-100, 100] with exact E-58/E-61/E-64 parity."""
    graph_data = _load_repo_json("graph/storyline.json")
    s6_data = _load_repo_json("data/slices/slice_06_act3_endings_matrix_r20.json")
    res = val.check_ending_band_disjointness(graph_data, s6_data)
    assert res["ok"] is True, res["errors"]
    assert res["points_checked"] == 201
    assert res["overlaps"] == []
    assert res["gaps"] == []
    assert res["edge_mismatches"] == []


def test_check_ending_band_disjointness_negative() -> None:
    """GAP-SUBN-05: Overlapping bands or gaps in [-100, 100] are caught."""
    import copy

    graph_data = _load_repo_json("graph/storyline.json")
    s6_data = _load_repo_json("data/slices/slice_06_act3_endings_matrix_r20.json")

    bad_overlap = copy.deepcopy(s6_data)
    bad_overlap["post_ending_contract"]["teaching_balance_bands"]["E1"] = [-40, 39]
    res_ov = val.check_ending_band_disjointness(graph_data, bad_overlap)
    assert res_ov["ok"] is False
    assert -40 in res_ov["overlaps"]

    bad_gap = copy.deepcopy(s6_data)
    bad_gap["post_ending_contract"]["teaching_balance_bands"]["E3"] = [41, 100]
    res_gap = val.check_ending_band_disjointness(graph_data, bad_gap)
    assert res_gap["ok"] is False
    assert 40 in res_gap["gaps"]


def test_check_tech_tree_graph_positive() -> None:
    """GAP-SUBN-06: Real tech_tree_graph is acyclic, bounded [1, 3], zero orphans, LANE-H referenced."""
    graph_data = _load_repo_json("graph/storyline.json")
    res = val.check_tech_tree_graph(graph_data)
    assert res["ok"] is True, res["errors"]
    assert res["acyclic"] is True
    assert res["orphans"] == []
    assert res["node_count"] >= 7
    assert res["edge_count"] >= 7


def test_check_tech_tree_graph_negative() -> None:
    """GAP-SUBN-06: Cycles, out-of-range scan counts, orphan blueprints, and missing source_ref fail."""
    import copy

    graph_data = _load_repo_json("graph/storyline.json")

    bad_cycle = copy.deepcopy(graph_data)
    bad_cycle["tech_tree_graph"]["edges"].append(
        {
            "from": "BP-DAMPER-RING",
            "to": "BP-FARADAY-BAFFLE",
            "fragment_scans_required": 1,
            "source_ref": "docs/lanes/LANE-H-CRAFTING-EXPERIMENTATION-RECIPES.md",
        }
    )
    res_cyc = val.check_tech_tree_graph(bad_cycle)
    assert res_cyc["ok"] is False
    assert res_cyc["acyclic"] is False

    bad_scan = copy.deepcopy(graph_data)
    bad_scan["tech_tree_graph"]["nodes"][0]["fragment_scans_required"] = 5
    res_scan = val.check_tech_tree_graph(bad_scan)
    assert res_scan["ok"] is False

    bad_orphan = copy.deepcopy(graph_data)
    bad_orphan["tech_tree_graph"]["nodes"].append(
        {
            "node_id": "BP-ORPHAN",
            "tier": 1,
            "is_root": False,
            "blueprint_flag": "has_schematic_blueprint",
            "fragment_scans_required": 2,
            "source_ref": "",
        }
    )
    res_orp = val.check_tech_tree_graph(bad_orphan)
    assert res_orp["ok"] is False
    assert "BP-ORPHAN" in res_orp["orphans"]
    assert any("source_ref" in e for e in res_orp["errors"])


def test_check_sequence_independence_probe_invariant_mismatch() -> None:
    """P1-1 adversarial probe 1: Mismatched INV-SEQ-CLUE-01 threshold/channel must fail."""
    import copy

    graph_data = _load_repo_json("graph/storyline.json")
    bad = copy.deepcopy(graph_data)
    bad["sequence_independence_invariants"]["INV-SEQ-CLUE-01"]["exit_threshold_pairs"] = 99
    bad["sequence_independence_invariants"]["INV-SEQ-CLUE-01"]["bonus_channel"] = "WRONG"
    res = val.check_sequence_independence(bad)
    assert res["ok"] is False
    assert any("exit_threshold_pairs" in e for e in res["errors"])
    assert any("bonus_channel" in e for e in res["errors"])


def test_check_sequence_independence_probe_order_constraint() -> None:
    """P1-1 adversarial probe 2: Injected requires_prior or order_dependent: true must fail."""
    import copy

    graph_data = _load_repo_json("graph/storyline.json")
    bad_prior = copy.deepcopy(graph_data)
    bad_prior["clue_graph"]["clue_pairs"][1]["requires_prior"] = "CLUE-PAIR-01"
    res_prior = val.check_sequence_independence(bad_prior)
    assert res_prior["ok"] is False
    assert any("requires_prior" in e for e in res_prior["errors"])

    bad_ord = copy.deepcopy(graph_data)
    bad_ord["clue_graph"]["clue_pairs"][2]["order_dependent"] = True
    res_ord = val.check_sequence_independence(bad_ord)
    assert res_ord["ok"] is False
    assert any("order_dependent" in e for e in res_ord["errors"])


def test_check_sequence_independence_probe_stripped_node_writer() -> None:
    """P1-1 adversarial probe 3: Stripping clue_pair_01_resolved from N-A1-02 Writes_Flags must fail."""
    import copy

    graph_data = _load_repo_json("graph/storyline.json")
    bad = copy.deepcopy(graph_data)
    for node in bad["nodes"]:
        if node.get("id") == "N-A1-02":
            flags = [t.strip() for t in node["Writes_Flags"].split(",") if t.strip() and t.strip() != "clue_pair_01_resolved"]
            node["Writes_Flags"] = ", ".join(flags)
            break
    res = val.check_sequence_independence(bad)
    assert res["ok"] is False
    assert any("clue_pair_01_resolved" in e and "not written" in e for e in res["errors"])
