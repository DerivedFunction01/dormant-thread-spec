#!/usr/bin/env python3
"""Replayable founding-gate rehearsal probes for Dormant Thread.

Exits 0 on accepted/valid cases and 1 on refused/convicted cases.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _load_seed_ids(seeds_path: Path) -> set[str]:
    raw = json.loads(seeds_path.read_text(encoding="utf-8"))
    rows = raw.get("seeds", raw) if isinstance(raw, dict) else raw
    ids: set[str] = set()
    for row in rows:
        if isinstance(row, dict):
            sid = row.get("seed_id") or row.get("id")
            if isinstance(sid, str):
                ids.add(sid)
    return ids


def cmd_seed_draw(args: argparse.Namespace) -> int:
    ids = _load_seed_ids(Path(args.seeds))
    found = args.seed_id in ids
    out = {
        "probe": "seed_draw",
        "seed_id": args.seed_id,
        "outcome": "DRAWN" if found else "REFUSED",
        "reason": "registered_in_assets_seeds" if found else "unregistered_seed_id",
        "exit_code": 0 if found else 1,
    }
    print(json.dumps(out, sort_keys=True))
    return 0 if found else 1


def cmd_depth_gate(args: argparse.Namespace) -> int:
    payload = json.loads(args.json_payload)
    keys = ("new_properties", "new_dimensions", "new_relations", "connectivity_links")
    figures = {k: int(payload.get(k, 0)) for k in keys}
    passed = any(v > 0 for v in figures.values())
    out = {
        "probe": "depth_gate",
        "yield_figures": figures,
        "refusing_test": None if passed else "docs/expansion.md#substantive_test",
        "outcome": "PASS" if passed else "REFUSED",
        "exit_code": 0 if passed else 1,
    }
    print(json.dumps(out, sort_keys=True))
    return 0 if passed else 1


def cmd_shallow_probe(args: argparse.Namespace) -> int:
    payload = json.loads(args.json_payload)
    prose_words = int(payload.get("prose_words", 0))
    decisions = int(payload.get("decisions_recorded", 0))
    passed = decisions > 0
    out = {
        "probe": "shallow_zero_decision",
        "prose_words": prose_words,
        "decisions_recorded": decisions,
        "outcome": "PASS" if passed else "REFUSED_ZERO_DECISIONS",
        "exit_code": 0 if passed else 1,
    }
    print(json.dumps(out, sort_keys=True))
    return 0 if passed else 1


def cmd_repeat_probe(args: argparse.Namespace) -> int:
    closed_ids: set[str] = set()
    for line in Path(args.ledger).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        row = json.loads(line)
        if row.get("state") == "closed" and isinstance(row.get("id"), str):
            closed_ids.add(row["id"])
    already_closed = args.ticket_id in closed_ids
    out = {
        "probe": "repeat_closed_under_new_label",
        "ticket_id": args.ticket_id,
        "already_closed": already_closed,
        "outcome": "REFUSED_ALREADY_CLOSED" if already_closed else "PASS",
        "exit_code": 0 if not already_closed else 1,
    }
    print(json.dumps(out, sort_keys=True))
    return 0 if not already_closed else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Dormant Thread founding-gate rehearsal probes")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_seed = sub.add_parser("seed-draw", help="Accept registered seed ID (exit 0) or refuse unregistered (exit 1)")
    p_seed.add_argument("--seeds", default="assets/seeds.json")
    p_seed.add_argument("seed_id")
    p_seed.set_defaults(func=cmd_seed_draw)

    p_depth = sub.add_parser("depth-gate", help="Refuse zero-yield augmentation payload (exit 1)")
    p_depth.add_argument("json_payload")
    p_depth.set_defaults(func=cmd_depth_gate)

    p_shallow = sub.add_parser("shallow-probe", help="Refuse shallow prose-only zero-decision pass (exit 1)")
    p_shallow.add_argument("json_payload")
    p_shallow.set_defaults(func=cmd_shallow_probe)

    p_repeat = sub.add_parser("repeat-probe", help="Refuse repeat of already-closed ledger ticket (exit 1)")
    p_repeat.add_argument("--ledger", default="ledger/defects.jsonl")
    p_repeat.add_argument("ticket_id")
    p_repeat.set_defaults(func=cmd_repeat_probe)

    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
