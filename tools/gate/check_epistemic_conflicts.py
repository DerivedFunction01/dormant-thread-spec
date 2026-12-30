#!/usr/bin/env python3
"""Verify unreliable-record conflicts track two sources, narrator bias, and physical corroboration."""
import json
import sys
from pathlib import Path

REQUIRED = ("storyline_node", "source_a", "source_b", "narrator_bias", "physical_corroboration")
ROOT = Path(__file__).resolve().parents[2]
data = json.loads((ROOT / "assets" / "epistemic_conflicts_ledger.json").read_text(encoding="utf-8"))
g = json.loads((ROOT / "graph" / "storyline.json").read_text(encoding="utf-8"))
valid_nodes = {n["id"] for n in g["nodes"]}
conflicts = data.get("conflicts", [])
failures = []
for c in conflicts:
    errs = [k for k in REQUIRED if not str(c.get(k, "")).strip()]
    if c.get("storyline_node") not in valid_nodes:
        errs.append("bad_storyline_node")
    if errs:
        failures.append({"id": c.get("id"), "errors": errs})
ok = len(conflicts) >= 4 and not failures
print(json.dumps({"conflicts_checked": len(conflicts), "failures": failures, "status": "PASS" if ok else "FAIL"}, indent=2))
sys.exit(0 if ok else 1)
