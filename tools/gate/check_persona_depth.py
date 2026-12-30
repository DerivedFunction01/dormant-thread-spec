#!/usr/bin/env python3
"""Read-only persona depth audit (PROP-CHK-05 / INTAKE-11-6)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PERSONAS = ROOT / "assets" / "coverage" / "personas.json"
ZONES = ROOT / "assets" / "zones.jsonl"

def main() -> int:
    pdata = json.loads(PERSONAS.read_text(encoding="utf-8"))
    zones = [json.loads(line) for line in ZONES.read_text(encoding="utf-8").splitlines() if line.strip()]
    zone_ids = [z.get("zone_id") or z.get("id") for z in zones if isinstance(z, dict)]

    # Extract persona entries flexibly
    items = []
    if isinstance(pdata, dict):
        for k in ("cells", "personas", "items", "entries", "records", "rows"):
            if isinstance(pdata.get(k), list):
                items = pdata[k]
                break
        if not items and isinstance(pdata.get("by_zone"), dict):
            for zlist in pdata["by_zone"].values():
                if isinstance(zlist, list):
                    items.extend(zlist)
    elif isinstance(pdata, list):
        items = pdata

    keys_union = set()
    offscreen = contradiction = pruning = 0
    for it in items:
        if isinstance(it, dict):
            keys_union.update(it.keys())
            blob = json.dumps(it).lower()
            if any(w in blob for w in ("off_screen", "offscreen", "goal", "agenda")):
                offscreen += 1
            if any(w in blob for w in ("contradiction", "flaw", "tension", "conflict")):
                contradiction += 1
            if any(w in blob for w in ("prun", "memory_loss", "forget", "stake")):
                pruning += 1

    out = {
        "source": "assets/coverage/personas.json",
        "top_keys": sorted(pdata.keys()) if isinstance(pdata, dict) else ["<list>"],
        "zones_total": len(zone_ids),
        "persona_entries": len(items),
        "offscreen_goal_hits": offscreen,
        "contradiction_hits": contradiction,
        "memory_pruning_hits": pruning,
        "status": "OK" if items else "AUDIT_ONLY_NO_LIST_KEY",
    }
    print(json.dumps(out, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
