#!/usr/bin/env python3
"""Read-only pairwise ending-axis independence & EP-SLOT-01..06 coverage check."""
import json
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GRAPH = ROOT / "graph" / "storyline.json"
EP_SLOTS = [f"EP-SLOT-0{i}" for i in range(1, 7)]

def main() -> int:
    data = json.loads(GRAPH.read_text(encoding="utf-8"))
    endings = []
    for e in data.get("edges", []):
        to_n = str(e.get("target") or e.get("to", ""))
        if to_n.startswith("N-END-") and isinstance(e.get("condition_ast"), dict):
            cond = e["condition_ast"]
            sig = json.dumps(cond, sort_keys=True)
            endings.append((to_n, str(e.get("source") or e.get("from", "")), sig))

    identical_pairs = []
    for (a_to, a_fr, a_sig), (b_to, b_fr, b_sig) in combinations(endings, 2):
        if a_to != b_to and a_sig == b_sig:
            identical_pairs.append([f"{a_fr}->{a_to}", f"{b_fr}->{b_to}"])

    # Check EP-SLOT-01..06 presence across graph, data/slices, and docs
    corpus_parts = [GRAPH.read_text(encoding="utf-8")]
    for d in (ROOT / "data" / "slices", ROOT / "docs"):
        if d.exists():
            for fp in d.rglob("*"):
                if fp.is_file() and fp.suffix in (".json", ".md"):
                    corpus_parts.append(fp.read_text(encoding="utf-8", errors="ignore"))
    corpus = "\n".join(corpus_parts)
    ep_found = {slot: (slot in corpus) for slot in EP_SLOTS}

    out = {
        "graph": "graph/storyline.json",
        "ending_edges_checked": len(endings),
        "distinct_ending_nodes": sorted({t for t, _, _ in endings}),
        "distinct_predicate_signatures": len({s for _, _, s in endings}),
        "identical_cross_ending_pairs": identical_pairs,
        "ep_slot_coverage": ep_found,
        "ep_slots_present_count": sum(1 for v in ep_found.values() if v),
        "status": "OK" if not identical_pairs else "OVERLAP_FOUND",
    }
    print(json.dumps(out, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
