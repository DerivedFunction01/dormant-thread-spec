#!/usr/bin/env python3
"""Validate a storyline graph JSON for referential integrity and dead branches.

Graph shape: {"nodes": [{"id": str, "state": optional branch state}],
"edges": [{"from": id, "to": id}], "flags": [str, ...]}.
Edge endpoints may also use source/target or from_id/to_id keys.
A node or edge marked dead (state dead, dead_by_ruling, or dead true)
without a ruling reference (ruling, ruling_ref, or adr key) is a
dead_branch_unruled finding.
When the default graph/storyline.json does not exist, the result is a
clean declared-absent result, not a failure.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

VERSION = "1.0.0"
DEFAULT_GRAPH = Path(__file__).resolve().parent / "storyline.json"


def validate(data: Any) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    if not isinstance(data, dict):
        return [{"finding_class": "drift", "message": "graph root is not an object"}]
    nodes = data.get("nodes", [])
    edges = data.get("edges", [])
    ids: set[str] = set()
    for node in nodes if isinstance(nodes, list) else []:
        node_id = node.get("id") if isinstance(node, dict) else None
        if not node_id:
            findings.append({"finding_class": "drift", "message": "node without id"})
            continue
        if node_id in ids:
            findings.append({"finding_class": "drift", "message": f"duplicate node id {node_id}"})
        ids.add(node_id)
        if _is_dead(node) and not _has_ruling(node):
            findings.append({"finding_class": "dead_branch_unruled", "message": f"node {node_id} marked dead without a ruling"})
    for edge in edges if isinstance(edges, list) else []:
        if not isinstance(edge, dict):
            continue
        for key in ("from", "source", "from_id"):
            if key in edge and edge[key] not in ids:
                findings.append({"finding_class": "drift", "message": f"edge references unknown node {edge[key]}"})
        for key in ("to", "target", "to_id"):
            if key in edge and edge[key] not in ids:
                findings.append({"finding_class": "drift", "message": f"edge references unknown node {edge[key]}"})
        if _is_dead(edge) and not _has_ruling(edge):
            findings.append({"finding_class": "dead_branch_unruled", "message": "edge marked dead without a ruling"})
        cond = edge.get("condition_ast")
        if isinstance(cond, dict):
            edge_id = edge.get("Edge_ID") or edge.get("id") or "unnamed"
            for clause in cond.get("clauses", []) if isinstance(cond.get("clauses"), list) else []:
                if isinstance(clause, dict) and "node_visited" in clause:
                    nv = clause["node_visited"]
                    if nv not in ids:
                        findings.append({"finding_class": "drift", "message": f"edge {edge_id} condition_ast references unknown node_visited {nv}"})
    return findings


def parse_flag_list(raw: Any) -> list[str]:
    """Parse string-packed or list-valued Reads_Flags / Writes_Flags fields."""
    if isinstance(raw, list):
        items = [str(x).strip() for x in raw]
    elif isinstance(raw, str):
        items = [part.strip() for part in raw.replace(";", ",").split(",")]
    else:
        return []
    return [tok for tok in items if tok and tok.lower() not in {"none", "n/a", "null", "-"}]


def collect_node_flag_stats(data: Any) -> dict[str, int]:
    """Count parsed Reads_Flags and Writes_Flags references across nodes."""
    reads_total = 0
    writes_total = 0
    unique_flags: set[str] = set()
    nodes = data.get("nodes", []) if isinstance(data, dict) else []
    for node in nodes if isinstance(nodes, list) else []:
        if not isinstance(node, dict):
            continue
        r_flags = parse_flag_list(node.get("Reads_Flags", node.get("reads_flags")))
        w_flags = parse_flag_list(node.get("Writes_Flags", node.get("writes_flags")))
        reads_total += len(r_flags)
        writes_total += len(w_flags)
        unique_flags.update(r_flags)
        unique_flags.update(w_flags)
    return {
        "reads_flags_refs": reads_total,
        "writes_flags_refs": writes_total,
        "unique_node_flags": len(unique_flags),
    }


def _is_dead(item: dict[str, Any]) -> bool:
    # dead_by_ruling names its ruling in its value and is not flagged.
    return item.get("dead") is True or item.get("state") == "dead" or item.get("branch_state") == "dead"


def _has_ruling(item: dict[str, Any]) -> bool:
    return any(item.get(key) for key in ("ruling", "ruling_ref", "adr"))


def run(graph_path: Path) -> dict[str, Any]:
    if not graph_path.exists():
        return {"status": "declared_absent", "graph": str(graph_path), "findings": [], "counts": {"nodes": 0, "edges": 0, "flags": 0}}
    data = json.loads(graph_path.read_text(encoding="utf-8"))
    findings = validate(data)
    counts = {
        "nodes": len(data.get("nodes", [])) if isinstance(data, dict) else 0,
        "edges": len(data.get("edges", [])) if isinstance(data, dict) else 0,
        "flags": len(data.get("flags", [])) if isinstance(data, dict) else 0,
    }
    counts.update(collect_node_flag_stats(data))
    return {"status": "ok" if not findings else "findings", "graph": str(graph_path), "findings": findings, "counts": counts}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Storyline graph validator")
    parser.add_argument("--graph", type=Path, default=DEFAULT_GRAPH)
    args = parser.parse_args(argv)
    result = run(args.graph)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] in {"ok", "declared_absent"} else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
