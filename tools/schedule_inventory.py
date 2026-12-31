#!/usr/bin/env python3
"""Deterministic schedule inventory generator (BEGIN-03).

Reads loop/config.json and the grouped skills/ tree (ADR-012) and writes
loop/schedule_inventory.md. The inventory carries cadences and role
structure only: schedule status is not repo content (its single home is
the harness's own task surface), so no status stands in the config or in
this inventory. A role whose config entry declares no cadence (the
overlay roles, ADR-016) carries its hours on the harness's schedule
surface: the inventory prints the pointer for such a role, and its wakes
stand outside the balance figures, which recompute from the cadence
declarations standing in the config. Never restates
dispatch.precedence inline (L-23).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = HERE.parent

HOURS_RE = re.compile(r"^every_(\d+)h(?:_|$)")
MINS_RE = re.compile(r"^every_(\d+)m(?:_|$)")


def parse_wakes_per_hour(cadence: str) -> float:
    m = HOURS_RE.match(cadence)
    if m:
        hours = int(m.group(1))
        if hours <= 0:
            raise ValueError(f"invalid cadence hours in {cadence!r}")
        return 1.0 / hours
    m = MINS_RE.match(cadence)
    if m:
        mins = int(m.group(1))
        if mins <= 0:
            raise ValueError(f"invalid cadence minutes in {cadence!r}")
        return 60.0 / mins
    raise ValueError(f"unrecognized cadence format: {cadence!r}")


def format_wake_rate(rate: float) -> str:
    if abs(rate - round(rate)) < 1e-9:
        n = int(round(rate))
        unit = "wake" if n == 1 else "wakes"
        return f"{n} {unit} per hour"
    return f"{rate:g} wakes per hour"


def discover_skill_paths(root: Path) -> list[str]:
    skills_dir = root / "skills"
    if not skills_dir.exists():
        return []
    found: list[str] = []
    for p in skills_dir.rglob("SKILL.md"):
        found.append(p.parent.relative_to(root).as_posix())
    return sorted(found)


def compute_input_fingerprint(config_bytes: bytes, skill_paths: list[str]) -> str:
    h = hashlib.sha256()
    h.update(config_bytes)
    h.update(b"\n--skills--\n")
    h.update("\n".join(skill_paths).encode("utf-8"))
    return h.hexdigest()


def role_task_path(role: str) -> str:
    return f"tasks/{role.replace('_', '-')}/TASK.md"


def render_inventory(
    config: dict[str, Any],
    skill_paths: list[str],
    fingerprint: str,
) -> tuple[str, dict[str, float]]:
    roles = config.get("roles") or {}
    dispatch = config.get("dispatch") or {}
    balance = config.get("balance") or {}
    cap = float(balance.get("review_share_cap", 0.2))
    exc_lane = balance.get("exception_sampling_lane", "")
    corpus_files = (config.get("analysis_corpus_manifest") or {}).get("files") or []

    total_wakes = 0.0
    review_wakes = 0.0
    role_rates: dict[str, float] = {}
    pointer_roles: list[str] = []
    for role, meta in roles.items():
        cadence = meta.get("cadence")
        if not cadence:
            pointer_roles.append(role)
            continue
        rate = parse_wakes_per_hour(cadence)
        instances = meta.get("instances")
        if isinstance(instances, dict):
            rate *= int(instances.get("count", 1))
        role_rates[role] = rate
        total_wakes += rate
        if meta.get("layer") == "review_coordination":
            review_wakes += rate

    review_share = (review_wakes / total_wakes) if total_wakes > 0 else 0.0
    if review_share > cap + 1e-9:
        raise ValueError(
            f"review share {review_share * 100:.1f}% exceeds declared cap of {cap * 100:.0f}%"
        )

    lines: list[str] = [
        "# Schedule Inventory",
        "",
        "Generated from `loop/config.json` and the current grouped `skills/` tree (ADR-012, pin-free). "
        "Schedule status is not repo content and stands in no inventory: its single home is the "
        "harness's own task surface.",
        "",
        f"Input fingerprint: {fingerprint}",
        "",
        "## Role Cadences",
        "",
    ]
    for role, meta in roles.items():
        instances = meta.get("instances")
        inst_note = ""
        if isinstance(instances, dict):
            inst_note = (
                f", instances: {instances.get('count')} "
                f"(floor {instances.get('floor')}, cap {instances.get('cap')})"
            )
        if role in pointer_roles:
            lines.append(
                f"- `{role}`: cadence stands on the harness's schedule surface "
                f"(not repo content; ADR-016){inst_note}, "
                f"task file `{role_task_path(role)}`"
            )
        else:
            lines.append(
                f"- `{role}`: cadence `{meta['cadence']}`{inst_note}, "
                f"task file `{role_task_path(role)}`"
            )

    lines.extend([
        "",
        "## Dispatch Precedence and Bounds",
        "",
        "- Precedence order: governed by `loop/config.json` (`dispatch.precedence`; not restated here per L-23)",
        "",
        f"- Anti-starvation bound: {dispatch.get('anti_starvation_bound')}",
        f"- Governance reserved capacity: {dispatch.get('governance_reserved_capacity')}",
        f"- Operating cost measure: `{config.get('operating_cost_measure')}`",
        f"- Analysis corpus count: {len(corpus_files)} files",
        "",
        "## Balance (review-and-generation budget)",
        "",
        "Layer declarations and the budget stand in `loop/config.json` (the roles' `layer` fields "
        "and the `balance` block); the figures below recompute from the cadence and layer declarations above. "
        "Roles whose cadence stands on the harness's schedule surface declare no cadence in the config; "
        "their wakes stand outside these figures.",
        "",
    ])

    review_roles = [r for r, m in roles.items() if m.get("layer") == "review_coordination"]
    gen_roles = [r for r, m in roles.items() if m.get("layer") != "review_coordination"]
    for role in review_roles + gen_roles:
        meta = roles[role]
        layer_label = "review/coordination" if meta.get("layer") == "review_coordination" else "generation/execution"
        span = meta.get("span")
        span_note = f"; span: {span.replace('_', ' ')}" if span else ""
        if role in pointer_roles:
            lines.append(f"- `{role}`: layer {layer_label}, cadence on the harness's schedule surface (wakes outside these figures){span_note}")
        else:
            lines.append(f"- `{role}`: layer {layer_label}, {format_wake_rate(role_rates[role])}{span_note}")

    lines.extend([
        f"- Total declared wakes: {total_wakes:g} per hour; review-layer wakes: {review_wakes:g} per hour; "
        f"review share {review_share * 100:.1f} percent, at or under the declared cap of {cap * 100:g} percent",
        f"- Exception/sampling lane for the review stream: `{exc_lane}` (declared in the loop config balance block)",
        "",
        "## Active Grouped Skill Paths (ADR-012)",
        "",
    ])
    for sp in skill_paths:
        lines.append(f"- `{sp}`")
    lines.append("")

    metrics = {
        "total_wakes_per_hour": total_wakes,
        "review_wakes_per_hour": review_wakes,
        "review_share": review_share,
        "review_share_cap": cap,
    }
    return "\n".join(lines), metrics


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic schedule inventory generator")
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument("--config", type=Path, default=None)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--check", action="store_true", help="Exit nonzero if output differs from generated text")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    config_path = args.config.resolve() if args.config else root / "loop" / "config.json"
    output_path = args.output.resolve() if args.output else root / "loop" / "schedule_inventory.md"

    config_bytes = config_path.read_bytes()
    config = json.loads(config_bytes.decode("utf-8"))
    skill_paths = discover_skill_paths(root)
    fp = compute_input_fingerprint(config_bytes, skill_paths)

    try:
        rendered, metrics = render_inventory(config, skill_paths, fp)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.check:
        if not output_path.exists():
            print(f"stale: {output_path} does not exist", file=sys.stderr)
            return 1
        current = output_path.read_text(encoding="utf-8")
        if current != rendered:
            print(f"stale: {output_path} differs from generated inventory (fingerprint {fp})", file=sys.stderr)
            return 1
        print(
            f"ok: {output_path} matches fingerprint={fp} "
            f"review_share={metrics['review_share'] * 100:.1f}%"
        )
        return 0

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")
    print(
        f"wrote: {output_path} fingerprint={fp} "
        f"review_share={metrics['review_share'] * 100:.1f}%"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
