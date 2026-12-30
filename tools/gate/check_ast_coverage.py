#!/usr/bin/env python3
"""Read-only AST predicate and flag-registry coverage probe for graph/storyline.json."""
import json
import sys
from pathlib import Path


def main() -> int:
    graph_path = Path("graph/storyline.json")
    g = json.loads(graph_path.read_text(encoding="utf-8"))
    flags = g.get("flags", [])
    flag_registry = {
        (f.get("name") or f.get("flag_id")) for f in flags if isinstance(f, dict)
    } if isinstance(flags, list) else set(flags.keys())
    edges = g.get("edges", [])
    num_edges = sum(1 for e in edges if (e.get("condition_ast") or {}).get("numeric_constraints"))
    end_total = sum(1 for e in edges if str(e.get("to") or e.get("target") or "").startswith("N-END-"))
    end_ast = sum(
        1 for e in edges
        if str(e.get("to") or e.get("target") or "").startswith("N-END-")
        and (e.get("condition_ast") or {}).get("type") == "terminal_eligibility_precondition"
    )
    missing_reg = sorted({
        rf
        for e in edges
        for rf in ((e.get("condition_ast") or {}).get("required_flags") or [])
        if rf not in flag_registry
    })
    print(json.dumps({
        "graph": str(graph_path),
        "edges_total": len(edges),
        "edges_with_numeric_constraints": num_edges,
        "ending_edges_total": end_total,
        "ending_edges_with_terminal_ast": end_ast,
        "undeclared_required_flags": missing_reg,
        "status": "OK" if not missing_reg else "UNDECLARED_FLAGS",
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
