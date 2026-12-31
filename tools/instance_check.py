#!/usr/bin/env python3
"""Instance extension checker for this repo.

Generates the derived instance views at docs/instances/<skill>.extensions.md
from the authored specs at docs/instances/<skill>.json, against the skill
cores this repo carries under skills/. The mechanics are the instance
extension checker's contract (starter tools/instance_check.py, carried by
the instance_extension skill): the anchored item block is the run of
consecutive non-blank lines holding the sentinel's first occurrence in the
anchor's module file; its SHA-256 is the block hash an entry's `against`
stamp is read against; states are computed on every run, never stored.

State rules: a `new-item` whose sentinel resolves in the core is redundant,
otherwise current; any other kind whose anchor does not resolve is orphaned;
a block hash equal to `against` is current; a `declare` whose scalar value
now stands in the block is redundant; anything else is overridden. Candidate
core matches (lines carrying the sentinel or the anchor item token) are
listed for the judgment states.

This repo's specs carry programme fields beyond the checker's seven
(anchor_line, status, repaired_by_ticket, prior_anchor_item, canonical_home,
retired markers). Those fields are programme record and are not rendered;
the view carries summary, kind, anchor, computed state, and candidates, in
the canonical derived-view form. A rendered heading strips a leading
"RETIRED (<ticket>): " prefix from the summary, matching the views on
record; the spec itself is never rewritten.

Usage:
  python3 tools/instance_check.py            regenerate every view
  python3 tools/instance_check.py --check    exit 1 naming each stale view
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATES = ("current", "redundant", "overridden", "orphaned")
RETIRED_PREFIX = re.compile(r"^RETIRED \([^)]*\):\s*")


def block_at(text: str, sentinel: str) -> str | None:
    """The blank-line-delimited block holding the sentinel's first
    occurrence, or None when the sentinel does not occur."""
    lines = text.splitlines()
    hit = next((i for i, ln in enumerate(lines) if sentinel in ln), None)
    if hit is None:
        return None
    lo = hit
    while lo > 0 and lines[lo - 1].strip():
        lo -= 1
    hi = hit
    while hi + 1 < len(lines) and lines[hi + 1].strip():
        hi += 1
    return "\n".join(ln.rstrip() for ln in lines[lo:hi + 1])


def block_hash(block: str) -> str:
    return hashlib.sha256(block.encode("utf-8")).hexdigest()


def core_modules(skill: str, root: Path = ROOT) -> dict[str, str]:
    """Basename -> text for the skill's core files in this repo."""
    out: dict[str, str] = {}
    for skill_md in sorted((root / "skills").rglob(f"{skill}/SKILL.md")):
        for path in sorted(skill_md.parent.iterdir()):
            if path.is_file():
                out[path.name] = path.read_text(encoding="utf-8")
        break
    return out


def candidates(modules: dict[str, str], entry: dict) -> list[str]:
    tokens = {entry.get("sentinel", ""), str(entry.get("anchor", {}).get("item", ""))}
    found: list[str] = []
    for name, text in modules.items():
        for i, ln in enumerate(text.splitlines(), 1):
            if any(tok and tok in ln for tok in tokens):
                found.append(f"{name}:{i}")
            if len(found) >= 5:
                return found
    return found


def entry_state(modules: dict[str, str], entry: dict) -> tuple[str, list[str]]:
    kind = entry.get("kind")
    if kind == "new-item":
        if any(entry.get("sentinel", "") in text for text in modules.values()):
            return "redundant", candidates(modules, entry)
        return "current", []
    module = modules.get(entry.get("anchor", {}).get("module", ""))
    if module is None:
        return "orphaned", []
    block = block_at(module, entry.get("sentinel", ""))
    if block is None:
        return "orphaned", []
    if block_hash(block) == entry.get("against"):
        return "current", []
    if kind == "declare" and isinstance(entry.get("value"), (str, int, float)):
        if str(entry["value"]) in block:
            return "redundant", candidates(modules, entry)
    return "overridden", candidates(modules, entry)


def is_spec(path: Path) -> bool:
    """A spec is a JSON file whose top level is a list of entry objects
    carrying anchor, sentinel, and kind. Companion data files in the
    instance root (regression_cases.json) are not specs."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return False
    return (
        isinstance(data, list)
        and bool(data)
        and all(
            isinstance(e, dict) and {"anchor", "sentinel", "kind"} <= set(e)
            for e in data
        )
    )


def render_view(skill: str, rows: list) -> str:
    lines = [
        f"# {skill}: instance extensions (derived view)",
        "",
        "Generated by tools/instance_check.py from the JSON spec "
        "and the current core. Never hand-edit; regenerate.",
        "",
    ]
    for entry, state, found in rows:
        anchor = entry.get("anchor", {})
        summary = RETIRED_PREFIX.sub("", str(entry.get("summary", "")))
        lines.append(f"## {summary}")
        lines.append("")
        lines.append(f"Kind: {entry.get('kind', '')}")
        lines.append(f"Anchor module: {anchor.get('module', '')}")
        lines.append(f"Anchor item: {anchor.get('item', '')}")
        lines.append(f"State: {state}")
        if found:
            lines.append(f"Candidate core matches: {', '.join(found)}")
        lines.append("")
    return "\n".join(lines)


def spec_rows(spec_path: Path, root: Path = ROOT) -> list:
    entries = json.loads(spec_path.read_text(encoding="utf-8"))
    modules = core_modules(spec_path.stem, root)
    return [(entry, *entry_state(modules, entry)) for entry in entries]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="write nothing; exit 1 naming each stale view")
    parser.add_argument("--root", type=Path, default=ROOT,
                        help="repo root (defaults to this tool's repo)")
    parser.add_argument("--max-orphaned", type=int, default=None,
                        help="fail with exit 1 if total orphaned entries exceed this threshold")
    parser.add_argument("--max-overridden", type=int, default=None,
                        help="fail with exit 1 if total overridden entries exceed this threshold")
    args = parser.parse_args(argv)
    instance_root = args.root / "docs" / "instances"
    stale: list[str] = []
    total_orphaned = 0
    total_overridden = 0
    for spec_path in sorted(instance_root.glob("*.json")):
        if not is_spec(spec_path):
            continue
        rows = spec_rows(spec_path, args.root)
        counts = {s: 0 for s in STATES}
        for _, state, _ in rows:
            counts[state] += 1
        total_orphaned += counts["orphaned"]
        total_overridden += counts["overridden"]
        print(f"{spec_path.stem}: " + ", ".join(f"{counts[s]} {s}" for s in STATES))
        view_path = instance_root / f"{spec_path.stem}.extensions.md"
        rendered = render_view(spec_path.stem, rows)
        if args.check:
            current = view_path.read_text(encoding="utf-8") if view_path.exists() else None
            if current != rendered:
                stale.append(str(view_path.relative_to(args.root)))
        else:
            view_path.write_text(rendered, encoding="utf-8")
    failed = False
    if args.check and stale:
        for name in stale:
            print(f"stale view: {name}")
        failed = True
    if args.max_orphaned is not None and total_orphaned > args.max_orphaned:
        print(f"threshold exceeded: {total_orphaned} orphaned > max {args.max_orphaned}")
        failed = True
    if args.max_overridden is not None and total_overridden > args.max_overridden:
        print(f"threshold exceeded: {total_overridden} overridden > max {args.max_overridden}")
        failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
