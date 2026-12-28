#!/usr/bin/env python3
"""Storyline index generator.

Reads graph/storyline.json (the register) and writes its bounded read
surfaces under exports/storyline/: a per-node index (index.json) and one
slice per act phase (the act's full node records, its internal edges, and
the flag records its nodes read or write). Consumers read the index or a
slice; whole reads of the graph are reserved to its owner role and the
gate (docs/canonical-form.md rule (l)).

Deterministic: every list is sorted by its key and every output carries
the SHA-256 fingerprint of the input file it was generated from.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

VERSION = "1.0.0"


def fingerprint(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump_printed(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, ensure_ascii=False, sort_keys=True)
        handle.write("\n")


def flag_tokens(node: dict[str, Any]) -> set[str]:
    tokens: set[str] = set()
    for key in ("Reads_Flags", "Writes_Flags"):
        value = node.get(key) or ""
        tokens.update(t for t in re.split(r"[,\s]+", str(value)) if t)
    return tokens


def build(root: Path) -> list[Path]:
    graph_path = root / "graph/storyline.json"
    data = json.loads(graph_path.read_text(encoding="utf-8"))
    fp = fingerprint(graph_path)
    nodes = sorted(data["nodes"], key=lambda n: n["id"])
    edges = sorted(data["edges"], key=lambda e: e["Edge_ID"])
    flags = {f["Flag_Name"]: f for f in data["flags"]}

    out_edges: dict[str, list[str]] = {}
    in_edges: dict[str, list[str]] = {}
    for edge in edges:
        out_edges.setdefault(edge["from"], []).append(edge["Edge_ID"])
        in_edges.setdefault(edge["to"], []).append(edge["Edge_ID"])

    index_nodes = [
        {
            "id": n["id"],
            "act_phase": n["Act_Phase"],
            "region_zone": n["Region_Zone"],
            "node_type": n["Node_Type"],
            "branch_tag": n["Branch_Tag"],
            "out_edges": sorted(out_edges.get(n["id"], [])),
            "in_edges": sorted(in_edges.get(n["id"], [])),
            "reads_flags": n.get("Reads_Flags", ""),
            "writes_flags": n.get("Writes_Flags", ""),
        }
        for n in nodes
    ]
    written = []
    index_path = root / "exports/storyline/index.json"
    dump_printed(
        index_path,
        {
            "fingerprint": fp,
            "source": "graph/storyline.json",
            "counts": {
                "nodes": len(nodes),
                "edges": len(edges),
                "flags": len(flags),
            },
            "nodes": index_nodes,
        },
    )
    written.append(index_path)

    acts = sorted({n["Act_Phase"] for n in nodes})
    for act in acts:
        act_nodes = [n for n in nodes if n["Act_Phase"] == act]
        act_ids = {n["id"] for n in act_nodes}
        act_edges = [e for e in edges if e["from"] in act_ids and e["to"] in act_ids]
        named = set()
        for n in act_nodes:
            named.update(flag_tokens(n))
        act_flags = [flags[name] for name in sorted(named) if name in flags]
        slice_path = root / "exports/storyline" / f"{act.lower()}.json"
        dump_printed(
            slice_path,
            {
                "fingerprint": fp,
                "source": "graph/storyline.json",
                "act_phase": act,
                "nodes": act_nodes,
                "edges": act_edges,
                "flags": act_flags,
            },
        )
        written.append(slice_path)
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Storyline index generator")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args(argv)
    written = build(args.root.resolve())
    for path in written:
        print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
