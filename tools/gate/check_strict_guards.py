#!/usr/bin/env python3
"""Read-only 5-policy strict condition_ast reachability probe for graph/storyline.json.

Reports per-policy terminal node, step count, outcome (OK | GUARD_BLOCKED | NO_OUTGOING | MAX_STEPS),
and first missing required_flags when blocked. Exit code 0 always in report mode (pass --fail-on-block
to return non-zero when any policy fails to reach N-END-*).
"""
import argparse
import json
from pathlib import Path


def _wflags(node):
    return {
        f.strip()
        for f in str(node.get("Writes_Flags") or "").split(",")
        if f.strip() and f.strip().upper() != "NONE"
    }


def _missing(edge, flags):
    req = (edge.get("condition_ast") or {}).get("required_flags") or []
    return sorted(set(req) - flags)


def run_probe(graph_path: Path, start: str = "N-A1-01", max_steps: int = 60):
    g = json.loads(graph_path.read_text(encoding="utf-8"))
    nodes = {n["id"]: n for n in g["nodes"]}
    adj = {nid: [] for nid in nodes}
    for e in g["edges"]:
        u = e.get("from") or e.get("source")
        v = e.get("to") or e.get("target")
        if u in adj and v in adj:
            adj[u].append((v, e))

    policies = [
        ("cooperative", lambda o, s: o[s % len(o)]),
        ("clue_skipping", lambda o, s: o[0]),
        ("adversarial", lambda o, s: o[-1] if s % 2 == 0 else o[0]),
        ("resource_starved", lambda o, s: o[-1]),
        ("out_of_order", lambda o, s: o[len(o) // 2]),
    ]
    results = []
    for name, chooser in policies:
        cur = start
        flags = _wflags(nodes[cur])
        steps = 1
        status = "MAX_STEPS"
        for s in range(max_steps):
            outs = [ve for ve in adj.get(cur, []) if not _missing(ve[1], flags)]
            if not outs:
                status = "GUARD_BLOCKED" if adj.get(cur) else "NO_OUTGOING"
                break
            cur = chooser(outs, s)[0]
            steps += 1
            flags |= _wflags(nodes[cur])
            if cur.startswith("N-END-"):
                status = "OK"
                break
        blocked = [
            {"to": v, "missing_flags": _missing(e, flags)}
            for v, e in adj.get(cur, [])
        ] if status == "GUARD_BLOCKED" else []
        results.append({
            "policy": name,
            "terminal": cur,
            "steps": steps,
            "status": status,
            "blocked": blocked[:3],
        })
    return {"graph": str(graph_path), "start": start, "results": results}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--graph", default="graph/storyline.json")
    ap.add_argument("--fail-on-block", action="store_true")
    args = ap.parse_args()
    out = run_probe(Path(args.graph))
    print(json.dumps(out, indent=2))
    if args.fail_on_block and any(r["status"] != "OK" for r in out["results"]):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
