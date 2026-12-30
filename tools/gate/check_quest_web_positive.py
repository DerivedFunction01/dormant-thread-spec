#!/usr/bin/env python3
"""PROP-CHK-07 positive quest-web and fail-forward probe (INTAKE-11-8)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GRAPH = ROOT / "graph" / "storyline.json"

def main() -> int:
    g = json.loads(GRAPH.read_text(encoding="utf-8"))
    nodes = g.get("nodes", [])
    edges = g.get("edges", [])
    node_ids = {n["id"] for n in nodes}
    out_deg = {nid: 0 for nid in node_ids}
    in_deg = {nid: 0 for nid in node_ids}
    multi_in = 0
    return_ripples = 0
    irrev_costs = 0
    for e in edges:
        if e["from"] in out_deg:
            out_deg[e["from"]] += 1
        if e["to"] in in_deg:
            in_deg[e["to"]] += 1
        if e.get("return_ripple"):
            return_ripples += 1
        if e.get("irreversible_cost"):
            irrev_costs += 1
    multi_in = sum(1 for nid, d in in_deg.items() if d >= 2)
    dead_non_end = [nid for nid, d in out_deg.items() if d == 0 and not nid.startswith("N-END-")]
    orphan_roots = [nid for nid, d in in_deg.items() if d == 0 and nid != "N-A1-01"]
    ok = len(dead_non_end) == 0 and multi_in >= 10 and return_ripples >= 28 and irrev_costs >= 28
    print(json.dumps({
        "nodes_total": len(nodes),
        "edges_total": len(edges),
        "intersecting_convergent_nodes": multi_in,
        "edges_with_return_ripple": return_ripples,
        "edges_with_irreversible_cost": irrev_costs,
        "dead_non_ending_nodes": dead_non_end,
        "orphan_roots_non_start": orphan_roots,
        "status": "PASS" if ok else "FAIL",
    }, indent=2))
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
