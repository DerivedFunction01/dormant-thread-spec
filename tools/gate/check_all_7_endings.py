#!/usr/bin/env python3
"""Deterministic 7/7 ending-predicate witness evaluator (WT-MA-ENDING-PATHS-01)."""
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
GRAPH = ROOT / "graph" / "storyline.json"

WITNESS_STATES: dict[str, dict[str, Any]] = {
    "N-END-E1": {
        "battery_wh": 120.0,
        "act_2_boundary_crossed": True,
        "teaching_balance": 0,
        "comm_stage": 3,
        "forensic_ledger_complete": 0.7,
        "zone_7b_damper_balanced": True,
    },
    "N-END-E2": {
        "battery_wh": 120.0,
        "act_2_boundary_crossed": True,
        "teaching_balance": -40,
        "kilopower_secured": True,
        "forensic_ledger_complete": 0.9,
        "zone_7b_isolation_seals_installed": True,
    },
    "N-END-E3": {
        "battery_wh": 120.0,
        "act_2_boundary_crossed": True,
        "teaching_balance": 40,
        "regional_hope": 70,
        "grief_debt": 35,
        "zone_7b_power_shunt_complete": True,
    },
    "N-END-E4": {
        "battery_wh": 120.0,
        "act_2_boundary_crossed": True,
        "rune_vm_mastery_tier": 4,
        "predecessor_threads_resolved": 2,
        "zone_7b_hybrid_migration_committed": True,
    },
    "N-END-SOLO": {
        "battery_wh": 120.0,
        "act_2_boundary_crossed": True,
        "hw_ready": 4,
    },
    "N-END-ABORT": {
        "battery_wh": 120.0,
        "act_2_boundary_crossed": True,
        "hw_ready": 1,
    },
    "N-END-STALEMATE": {
        "battery_wh": 80.0,
        "act_2_boundary_crossed": True,
        "stalemate_fallback_triggered": True,
    },
}

_VALID_OPS = {"AND", "OR", "NOT"}
_VALID_CMPS = {"==", "!=", ">=", "<=", ">", "<"}


def _eval_cmp(actual: Any, cmp_op: str, target: Any) -> bool:
    if cmp_op == "==":
        return actual == target
    if cmp_op == "!=":
        return actual != target
    try:
        if cmp_op == ">=":
            return actual >= target
        if cmp_op == "<=":
            return actual <= target
        if cmp_op == ">":
            return actual > target
        if cmp_op == "<":
            return actual < target
    except TypeError:
        return False
    return False


def eval_ast(ast: dict[str, Any], state: dict[str, Any]) -> bool:
    if not isinstance(ast, dict):
        return False
    if "op" in ast:
        op = ast.get("op")
        if op not in _VALID_OPS:
            return False
        clauses = ast.get("clauses")
        if not isinstance(clauses, list) or not clauses:
            return False
        if op == "AND":
            return all(eval_ast(c, state) for c in clauses)
        if op == "OR":
            return any(eval_ast(c, state) for c in clauses)
        if op == "NOT":
            if len(clauses) != 1:
                return False
            return not eval_ast(clauses[0], state)
        return False
    if "flag" in ast and "cmp" in ast and "value" in ast:
        flag = ast["flag"]
        cmp_op = ast["cmp"]
        if cmp_op not in _VALID_CMPS:
            return False
        if flag not in state:
            return False
        return _eval_cmp(state[flag], cmp_op, ast["value"])
    return False


def main() -> int:
    g = json.loads(GRAPH.read_text(encoding="utf-8"))
    ending_edges = {
        str(e["to"]): e["condition_ast"]
        for e in g.get("edges", [])
        if str(e.get("to", "")).startswith("N-END-")
    }
    reached = {}
    empty_state = {"battery_wh": 0.0}
    empty_results = {}
    for target, wstate in WITNESS_STATES.items():
        ast = ending_edges.get(target)
        reached[target] = bool(ast) and eval_ast(ast, wstate)
        empty_results[target] = bool(ast) and eval_ast(ast, empty_state)
    empty_all_false = len(empty_results) == 7 and not any(empty_results.values())
    all_ok = len(reached) == 7 and all(reached.values()) and empty_all_false
    print(json.dumps({
        "endings_evaluated": len(reached),
        "endings_reachable": sum(1 for v in reached.values() if v),
        "results": reached,
        "zero_battery_empty_results": empty_results,
        "zero_battery_empty_all_false": empty_all_false,
        "status": "PASS" if all_ok else "FAIL",
    }, indent=2))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
