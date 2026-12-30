#!/usr/bin/env python3
"""Deterministic 7/7 ending-predicate witness evaluator (WT-MA-ENDING-PATHS-01)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GRAPH = ROOT / "graph" / "storyline.json"

WITNESS_STATES = {
    "N-END-E1": {"flags": {"ending_e1_eligible"}, "battery_wh": 120.0, "hw_ready": 2},
    "N-END-E2": {"flags": {"ending_e2_eligible"}, "battery_wh": 120.0, "hw_ready": 2},
    "N-END-E3": {"flags": {"ending_e3_eligible"}, "battery_wh": 120.0, "hw_ready": 2},
    "N-END-E4": {"flags": {"ending_e4_eligible"}, "battery_wh": 120.0, "hw_ready": 2},
    "N-END-SOLO": {"flags": set(), "battery_wh": 120.0, "hw_ready": 4},
    "N-END-ABORT": {"flags": set(), "battery_wh": 120.0, "hw_ready": 1},
    "N-END-STALEMATE": {"flags": set(), "battery_wh": 80.0, "hw_ready": 2},
}

def eval_ast(ast: dict, state: dict) -> bool:
    op = ast.get("op")
    if op == "FALLBACK_NONE":
        return not any(f in state["flags"] for f in ast.get("fallback_when_none_eligible", []))
    for f in ast.get("required_flags", []):
        if f not in state["flags"]:
            return False
    for nc in ast.get("numeric_constraints", []):
        val = state.get(nc["field"], 0)
        t = nc["value"]
        if nc["op"] == ">=" and not (val >= t):
            return False
        if nc["op"] == "<" and not (val < t):
            return False
        if nc["op"] == "<=" and not (val <= t):
            return False
        if nc["op"] == ">" and not (val > t):
            return False
        if nc["op"] == "==" and not (val == t):
            return False
    return True

def main() -> int:
    g = json.loads(GRAPH.read_text(encoding="utf-8"))
    ending_edges = {str(e["to"]): e["condition_ast"] for e in g.get("edges", []) if str(e.get("to", "")).startswith("N-END-")}
    reached = {}
    for target, wstate in WITNESS_STATES.items():
        ast = ending_edges.get(target)
        ok = bool(ast) and eval_ast(ast, wstate)
        reached[target] = ok
    all_ok = len(reached) == 7 and all(reached.values())
    print(json.dumps({
        "endings_evaluated": len(reached),
        "endings_reachable": sum(1 for v in reached.values() if v),
        "results": reached,
        "status": "PASS" if all_ok else "FAIL",
    }, indent=2))
    return 0 if all_ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
