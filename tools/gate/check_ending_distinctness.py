#!/usr/bin/env python3
"""Verify every N-END-* node has a unique predicate_signature and non-empty emotional_epilogue."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
g = json.loads((ROOT / "graph" / "storyline.json").read_text(encoding="utf-8"))
graph_endings = sorted(n["id"] for n in g["nodes"] if str(n["id"]).startswith("N-END-"))
data = json.loads((ROOT / "assets" / "ending_epilogues.json").read_text(encoding="utf-8"))
rows = data.get("endings", [])
by_id = {r.get("ending_id"): r for r in rows}
sigs = [r.get("predicate_signature", "").strip() for r in rows]
missing = [eid for eid in graph_endings if eid not in by_id]
empty_ep = [eid for eid in graph_endings if not str(by_id.get(eid, {}).get("emotional_epilogue", "")).strip()]
dup_sigs = len(sigs) != len(set(sigs)) or any(not s for s in sigs)
ok = not missing and not empty_ep and not dup_sigs and len(graph_endings) >= 7
print(json.dumps({
    "graph_endings": len(graph_endings),
    "epilogues_present": len(rows),
    "missing_endings": missing,
    "empty_epilogues": empty_ep,
    "unique_predicates": not dup_sigs,
    "status": "PASS" if ok else "FAIL",
}, indent=2))
sys.exit(0 if ok else 1)
