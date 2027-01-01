import argparse
import json
import re
import sys
from pathlib import Path
from typing import List, Tuple

FAUNA_ID_RE = re.compile(r"\bB-\d{2,}\b")


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _collect_slice_text(slices_dir: Path) -> str:
    if not slices_dir.exists():
        return ""
    parts: List[str] = []
    for p in sorted(slices_dir.glob("*.json")):
        parts.append(p.read_text(encoding="utf-8"))
    return "\n".join(parts)


def check_cross_wire(root: Path) -> List[Tuple[str, str, str]]:
    """Return list of (rule_id, location, message) findings."""
    findings: List[Tuple[str, str, str]] = []
    slices_dir = root / "data" / "slices"
    slice_corpus = _collect_slice_text(slices_dir)
    slice_01_path = slices_dir / "slice_01_act1_opening.json"
    slice_01_text = slice_01_path.read_text(encoding="utf-8") if slice_01_path.exists() else ""

    # 1. Bestiary coverage state and explicit B-XX fauna wiring
    bestiary_path = root / "assets" / "coverage" / "bestiary.json"
    if bestiary_path.exists():
        data = _load_json(bestiary_path)
        cells = data.get("cells", [])
        thin_or_empty = 0
        for idx, entry in enumerate(cells):
            state = entry.get("state", "")
            if state in ("thin", "empty"):
                thin_or_empty += 1
            fauna_ids = set(FAUNA_ID_RE.findall(json.dumps(entry)))
            for fid in sorted(fauna_ids):
                if fid not in slice_01_text and fid not in slice_corpus:
                    findings.append((
                        "XWIRE-FAUNA",
                        f"assets/coverage/bestiary.json:cells[{idx}]",
                        f"declared fauna {fid} has zero references in data/slices/",
                    ))
        if thin_or_empty > 0:
            findings.append((
                "XWIRE-BESTIARY",
                "assets/coverage/bestiary.json:cells",
                f"{thin_or_empty}/{len(cells)} bestiary cells remain thin or empty",
            ))

    # 2. Tech-tree nodes declared in graph/storyline.json
    graph_path = root / "graph" / "storyline.json"
    if graph_path.exists():
        graph = _load_json(graph_path)
        ttg = graph.get("tech_tree_graph") or {}
        nodes = ttg.get("nodes", [])
        for idx, node in enumerate(nodes):
            nid = node.get("id") or node.get("node_id")
            if nid and nid not in slice_corpus:
                findings.append((
                    "XWIRE-TECHTREE",
                    f"graph/storyline.json:tech_tree_graph.nodes[{idx}]",
                    f"tech-tree node {nid} has zero references in data/slices/",
                ))

    # 3. Discovery log slots (if declared in assets/coverage/discovery_slots.json)
    disc_path = root / "assets" / "coverage" / "discovery_slots.json"
    if disc_path.exists():
        disc = _load_json(disc_path)
        for idx, slot in enumerate(disc.get("slots", [])):
            sid = slot.get("id", f"slot_{idx}")
            status = str(slot.get("state") or slot.get("status") or "").lower()
            if status in ("", "empty", "pending", "thin"):
                findings.append((
                    "XWIRE-DISCOVERY",
                    f"assets/coverage/discovery_slots.json:slots[{idx}]",
                    f"discovery slot {sid} is {status or 'empty'}",
                ))

    return findings


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Cross-lane declared-vs-slice-wired gate check (GATE-XWIRE-01)"
    )
    parser.add_argument("--root", default=".", help="Repository root path")
    parser.add_argument(
        "--report-only",
        action="store_true",
        help="Emit diagnostics and exit 0 for incremental remediation",
    )
    args = parser.parse_args(argv)
    findings = check_cross_wire(Path(args.root).resolve())
    for rule_id, loc, msg in findings:
        print(f"{rule_id} {loc} {msg}")
    if findings and not args.report_only:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
