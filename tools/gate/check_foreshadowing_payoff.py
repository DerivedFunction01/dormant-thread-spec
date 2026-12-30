#!/usr/bin/env python3
"""Verify foreshadowing-to-payoff chains reference real storyline nodes with non-empty cues."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ledger = json.loads((ROOT / "assets" / "foreshadowing_payoff_ledger.json").read_text(encoding="utf-8"))
g = json.loads((ROOT / "graph" / "storyline.json").read_text(encoding="utf-8"))
valid_nodes = {n["id"] for n in g["nodes"]}
chains = ledger.get("chains", [])
failures = []
for c in chains:
    errs = []
    if c.get("setup_node") not in valid_nodes:
        errs.append("bad_setup_node")
    if c.get("payoff_node") not in valid_nodes:
        errs.append("bad_payoff_node")
    if not str(c.get("seed_cue", "")).strip():
        errs.append("missing_seed_cue")
    if not str(c.get("payoff_delta", "")).strip():
        errs.append("missing_payoff_delta")
    if errs:
        failures.append({"id": c.get("id"), "errors": errs})
ok = len(chains) >= 6 and not failures
print(json.dumps({"chains_checked": len(chains), "failures": failures, "status": "PASS" if ok else "FAIL"}, indent=2))
sys.exit(0 if ok else 1)
