#!/usr/bin/env python3
"""Read-only storyline craft audit (PROP-CHK-06 / INTAKE-11-7)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GRAPH = ROOT / "graph" / "storyline.json"
PACING = ROOT / "docs" / "narrative_bible" / "discovery_pacing_curve.md"
ACTORS = ROOT / "docs" / "narrative_bible" / "actor_depth_profiles.md"
VIGNETTES = ROOT / "docs" / "narrative_bible" / "zone_vignettes.md"

def main() -> int:
    g = json.loads(GRAPH.read_text(encoding="utf-8"))
    edges = g.get("edges", [])
    irrev = sum(1 for e in edges if str(e.get("Irreversible_Cost", "")).strip().lower() not in ("", "none", "n/a"))
    ripple = sum(1 for e in edges if str(e.get("Return_Ripple", "")).strip().lower() not in ("", "none", "n/a"))

    pacing_ok = PACING.exists() and "tension" in PACING.read_text(encoding="utf-8").lower()
    actors_ok = ACTORS.exists() and ACTORS.read_text(encoding="utf-8").count("## ZONE_") == 9
    vignettes_ok = VIGNETTES.exists() and VIGNETTES.read_text(encoding="utf-8").replace("`", "").count("## ZONE_") == 9

    out = {
        "graph": "graph/storyline.json",
        "edges_total": len(edges),
        "edges_with_irreversible_cost": irrev,
        "edges_with_return_ripple": ripple,
        "pacing_curve_present": pacing_ok,
        "actor_profiles_9_of_9": actors_ok,
        "zone_vignettes_9_of_9": vignettes_ok,
        "status": "OK" if (irrev > 0 and actors_ok and vignettes_ok) else "GAPS_FOUND",
    }
    print(json.dumps(out, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
