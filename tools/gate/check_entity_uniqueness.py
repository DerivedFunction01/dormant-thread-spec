#!/usr/bin/env python3
"""Reusable cross-lane entity uniqueness ledger and duplicate-ID probe (INTAKE-12-2).

Read-only by default: the run recomputes the ledger and compares it against the
tracked copy, reporting staleness as a failure, and never writes. Regeneration
is an explicit act: pass --write to rewrite docs/world/entity_uniqueness_ledger.json.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def main() -> int:
    write = "--write" in sys.argv[1:]
    seen = {}
    dups = []

    def add(kind: str, eid: str, src: str) -> None:
        key = (kind, eid)
        if key in seen:
            dups.append({"kind": kind, "id": eid, "sources": [seen[key], src]})
        else:
            seen[key] = src

    zones_p = ROOT / "assets" / "zones.jsonl"
    zone_ids = []
    for line in zones_p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        row = json.loads(line)
        zid = row.get("id") or row.get("zone_id")
        if zid:
            zone_ids.append(zid)
            add("zone", zid, "assets/zones.jsonl")

    graph_p = ROOT / "graph" / "storyline.json"
    g = json.loads(graph_p.read_text(encoding="utf-8"))
    node_ids = []
    for n in g.get("nodes", []):
        nid = n["id"]
        node_ids.append(nid)
        add("story_node", nid, "graph/storyline.json")

    personas_p = ROOT / "assets" / "coverage" / "personas.json"
    p = json.loads(personas_p.read_text(encoding="utf-8"))
    persona_ids = []
    for c in p.get("cells", []):
        pid = f"{c['cell']['disposition']}:{c['cell']['role_archetype']}"
        persona_ids.append(pid)
        add("persona_cell", pid, "assets/coverage/personas.json")

    out_p = ROOT / "docs" / "world" / "entity_uniqueness_ledger.json"
    ledger_doc = {
        "schema": "entity_uniqueness_ledger.v1",
        "zones_count": len(zone_ids),
        "story_nodes_count": len(node_ids),
        "persona_cells_count": len(persona_ids),
        "total_entities": len(seen),
        "duplicates": dups,
    }
    rendered = json.dumps(ledger_doc, indent=2) + "\n"
    if write:
        out_p.write_text(rendered, encoding="utf-8")
        ledger_matches = True
    else:
        ledger_matches = out_p.exists() and out_p.read_text(encoding="utf-8") == rendered
    ok = len(dups) == 0 and ledger_matches
    print(json.dumps({
        "zones": len(zone_ids),
        "story_nodes": len(node_ids),
        "persona_cells": len(persona_ids),
        "total_entities": len(seen),
        "duplicates_count": len(dups),
        "ledger_matches": ledger_matches,
        "status": "PASS" if ok else "FAIL",
    }, indent=2))
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
