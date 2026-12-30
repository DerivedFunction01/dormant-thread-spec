#!/usr/bin/env python3
"""Deterministic multi-turn BFS traversal from N-S0-00 across graph/storyline.json."""
import json
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GRAPH = ROOT / "graph" / "storyline.json"

def main() -> int:
    g = json.loads(GRAPH.read_text(encoding="utf-8"))
    nodes = g.get("nodes", [])
    edges = g.get("edges", [])
    adj = {n["id"]: [] for n in nodes}
    for e in edges:
        if e["from"] in adj:
            adj[e["from"]].append(e["to"])

    start = "N-A1-01"
    dist = {start: 0}
    parent = {start: None}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1
                parent[v] = u
                q.append(v)

    endings = sorted(n["id"] for n in nodes if n["id"].startswith("N-END-"))
    reached_endings = {eid: dist[eid] for eid in endings if eid in dist}
    unreached_endings = [eid for eid in endings if eid not in dist]
    unreachable_nodes = sorted(n["id"] for n in nodes if n["id"] not in dist)
    ok = len(endings) == 7 and len(unreached_endings) == 0
    print(json.dumps({
        "start_node": start,
        "total_nodes": len(nodes),
        "reachable_nodes": len(dist),
        "unreachable_nodes": unreachable_nodes,
        "endings_total": len(endings),
        "endings_reached_from_start": len(reached_endings),
        "shortest_hops_to_ending": reached_endings,
        "unreached_endings": unreached_endings,
        "status": "PASS" if ok else "FAIL",
    }, indent=2))
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
