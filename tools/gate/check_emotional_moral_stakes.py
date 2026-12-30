#!/usr/bin/env python3
"""Verify every slice encodes emotional_register, interpersonal_tension, and loss_stake."""
import json
import sys
from pathlib import Path

REQUIRED = ("emotional_register", "interpersonal_tension", "loss_stake")
ROOT = Path(__file__).resolve().parents[2]
slices = sorted((ROOT / "data" / "slices").glob("slice_*.json"))
failures = []
for p in slices:
    data = json.loads(p.read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED if not str(data.get(k, "")).strip()]
    if missing:
        failures.append({"slice": p.name, "missing": missing})
out = {
    "slices_checked": len(slices),
    "required_keys": list(REQUIRED),
    "failures": failures,
    "status": "PASS" if slices and not failures else "FAIL",
}
print(json.dumps(out, indent=2))
sys.exit(0 if out["status"] == "PASS" else 1)
