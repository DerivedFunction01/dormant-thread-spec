#!/usr/bin/env python3
"""Read-only AST predicate and flag-registry coverage probe for graph/storyline.json.

Measures the graph in its standing AST form: every edge carries a
condition_ast of the form {"op": ..., "clauses": [...]}, where a clause
names a flag (with cmp and value), a node_visited target, or another
predicate key. The flag registry stands in graph/storyline.json flags
entries under Flag_Name.

Coverage reported: edges carrying a condition_ast, clauses in total,
clauses carrying a numeric comparison value, ending edges (to N-END-*)
carrying a clause AST as their eligibility precondition, and the flags
named by clauses that the registry does not declare. An undeclared
flag is the probe's conviction: the probe exits 1 when any stand.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def flag_registry(graph: dict) -> set:
    flags = graph.get("flags", [])
    if isinstance(flags, dict):
        return set(flags.keys())
    names = set()
    for entry in flags:
        if isinstance(entry, dict):
            name = entry.get("Flag_Name") or entry.get("name") or entry.get("flag_id")
            if name:
                names.add(name)
    return names


def main(argv: list) -> int:
    graph_path = Path(argv[1]) if len(argv) > 1 else ROOT / "graph" / "storyline.json"
    g = json.loads(graph_path.read_text(encoding="utf-8"))
    registry = flag_registry(g)
    edges = g.get("edges", [])

    edges_with_ast = 0
    edges_with_numeric = 0
    clauses_total = 0
    numeric_clauses = 0
    flags_used = set()
    end_total = 0
    end_ast = 0
    for e in edges:
        ast = e.get("condition_ast") or {}
        clauses = ast.get("clauses") or []
        if clauses:
            edges_with_ast += 1
        has_numeric = False
        for clause in clauses:
            if not isinstance(clause, dict):
                continue
            clauses_total += 1
            if clause.get("flag"):
                flags_used.add(clause["flag"])
            value = clause.get("value")
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                numeric_clauses += 1
                has_numeric = True
        if has_numeric:
            edges_with_numeric += 1
        target = str(e.get("to") or e.get("target") or "")
        if target.startswith("N-END-"):
            end_total += 1
            if clauses:
                end_ast += 1

    missing_reg = sorted(flags_used - registry)
    print(json.dumps({
        "graph": str(graph_path),
        "edges_total": len(edges),
        "edges_with_condition_ast": edges_with_ast,
        "clauses_total": clauses_total,
        "numeric_clauses": numeric_clauses,
        "edges_with_numeric_constraints": edges_with_numeric,
        "ending_edges_total": end_total,
        "ending_edges_with_terminal_ast": end_ast,
        "flags_used_in_ast": len(flags_used),
        "undeclared_required_flags": missing_reg,
        "status": "OK" if not missing_reg else "UNDECLARED_FLAGS",
    }, indent=2))
    return 1 if missing_reg else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
