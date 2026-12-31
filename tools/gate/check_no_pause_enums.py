#!/usr/bin/env python3
"""Fail-closed gate check (L-32) against manufactured waits.

Conviction class: a pause or an awaiting-owner state that an agent attaches
to builder work or to a ticket, with no owner instruction behind it (the
manufactured-wait class). A pause or owner-wait recorded against a builder
task, a lane's work, or a ledger ticket is exactly what this check exists to
convict: pause-style enum tokens (PAUSED_*, HOLD_*, FROZEN_*, WAITING_GATE*,
WAITING_OWNER*, AWAITING_OWNER*) anywhere in an operative surface, and bare
pause words (PAUSED, HOLD, FROZEN, WAITING) standing as values of enum-typed
fields.

Governed operative surfaces: the enum-typed fields of ledger/defects.jsonl
rows (state, status, integration_state, finding_class, track_type, type,
cadence, and the other enum keys named in ENUM_KEY_RE), loop/config.json,
assets/**/*.json, and an optional payload JSON (e.g.
dormant-thread-core-payload.json), whose rule text is operative.

Scope distinctions, stated on this checker's face:

- The sole legitimate owner-wait in this programme is a schedule pause, and
  schedule pauses stand under the owner's approval class. The founding-gate
  pause direction, PAUSED_AWAITING_FOUNDING_GATE, names the schedules' pause
  awaiting the founding gate: it is a schedule pause, not a manufactured
  wait, and it is never a conviction, on any surface. Schedule status
  itself is not repo content (its single home is the harness's own task
  surface), so no schedule-status value stands in the binding config or
  on any other repo surface.
- Evidence prose is not an operative state. A directive quoted inside a
  ledger row's prose fields (title, summary, evidence, source) stands as
  evidence about a state, not as the state itself, so prose fields are
  outside the scan; a ticket is convicted by its enum-typed fields, never by
  what its prose quotes.

Allowed exception carried from the register's data: physical biome climate
vocabulary `"FROZEN"` inside `assets/dimensions/worlds.json` under
`axis_id == "climate_band"`.

Exits 0 on clean operative surfaces and exits 1 whenever a manufactured
pause or awaiting-owner value appears.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

MANUFACTURED_PAUSE_TOKEN_RE = re.compile(
    r"\b("
    r"PAUSED_GATE_OPEN|"
    r"PAUSED_FAIL_CLOSED|"
    r"WAITING_GATE(?:_[A-Z0-9]+)*|"
    r"WAITING_OWNER(?:_[A-Z0-9]+)*|"
    r"AWAITING_OWNER(?:_[A-Z0-9]+)*|"
    r"PAUSED_[A-Z0-9_]+|"
    r"HOLD_[A-Z0-9_]+|"
    r"FROZEN_[A-Z0-9_]+"
    r")\b"
)

ENUM_KEY_RE = re.compile(
    r"^(status|state|verdict|outcome|policy|gate_state|run_state|"
    r"schedule_state_policy|lifecycle|phase|mode|finding_class|type|track_type|"
    r"integration_state|cadence)$",
    re.IGNORECASE,
)

BARE_ENUM_PAUSE_RE = re.compile(r"\b(PAUSED|HOLD|FROZEN|WAITING)\b")

# The founding-gate pause direction names the schedules' pause awaiting the
# founding gate. A schedule pause stands under the owner's approval class,
# the sole legitimate owner-wait in this programme, so this token is never a
# conviction. See the scope statement in the module docstring.
SCHEDULE_PAUSE_TOKENS = {"PAUSED_AWAITING_FOUNDING_GATE"}


def _is_climate_band_frozen(rel_path: str, key_path: str, value: str, parent_axis_id: str | None) -> bool:
    return (
        rel_path.endswith("assets/dimensions/worlds.json")
        and parent_axis_id == "climate_band"
        and value == "FROZEN"
    )


def _append_finding(findings: list[dict[str, Any]], rel_path: str, key_path: str, token: str, message: str) -> None:
    findings.append({
        "lint_id": "L-32",
        "finding_class": "manufactured_pause_enum",
        "path": rel_path,
        "field": key_path,
        "token": token,
        "blocking": True,
        "message": message,
    })


def _scan_value(
    obj: Any,
    rel_path: str,
    findings: list[dict[str, Any]],
    key_path: str = "",
    last_key: str = "",
    parent_axis_id: str | None = None,
) -> None:
    if isinstance(obj, dict):
        axis_id = obj.get("axis_id") if isinstance(obj.get("axis_id"), str) else parent_axis_id
        for k, v in obj.items():
            child_path = f"{key_path}.{k}" if key_path else str(k)
            _scan_value(v, rel_path, findings, child_path, str(k), axis_id)
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            child_path = f"{key_path}[{idx}]"
            _scan_value(item, rel_path, findings, child_path, last_key, parent_axis_id)
    elif isinstance(obj, str):
        # 1. Manufactured pause / awaiting-owner tokens anywhere in the
        # string values of an operative surface, except the schedule-pause
        # token, which names the owner's own pause class.
        for m in MANUFACTURED_PAUSE_TOKEN_RE.finditer(obj):
            token = m.group(1)
            if token in SCHEDULE_PAUSE_TOKENS:
                continue
            _append_finding(
                findings, rel_path, key_path, token,
                f"unauthorized manufactured pause enum {token} at {key_path}",
            )
        # 2. Bare pause-like words inside enum/status/policy fields.
        if ENUM_KEY_RE.match(last_key):
            for m in BARE_ENUM_PAUSE_RE.finditer(obj):
                token = m.group(1)
                if _is_climate_band_frozen(rel_path, key_path, obj, parent_axis_id):
                    continue
                _append_finding(
                    findings, rel_path, key_path, token,
                    f"unauthorized pause-style enum value {token} in field {key_path}",
                )


def _scan_ledger_row(row: dict[str, Any], rel_path: str, lineno: int, findings: list[dict[str, Any]]) -> None:
    # The ledger is a governed surface through its enum-typed fields only:
    # a ticket's state, status, integration_state and class fields are its
    # operative states. Its prose fields (title, summary, evidence, source)
    # are evidence text, where directives stand quoted as evidence rather
    # than operative, and are outside the scan.
    for key, value in row.items():
        if not ENUM_KEY_RE.match(str(key)):
            continue
        _scan_value(value, rel_path, findings, f"row[{lineno}].{key}", str(key))


def scan_registers(root: Path, payload_paths: list[Path] | None = None) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []

    # 1. ledger/defects.jsonl (enum-typed fields of each row)
    ledger_path = root / "ledger" / "defects.jsonl"
    if ledger_path.exists():
        rel = ledger_path.relative_to(root).as_posix()
        with ledger_path.open("r", encoding="utf-8") as fh:
            for lineno, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except json.JSONDecodeError as exc:
                    findings.append({
                        "lint_id": "L-32",
                        "finding_class": "manufactured_pause_enum",
                        "path": rel,
                        "field": f"line:{lineno}",
                        "token": "INVALID_JSON",
                        "blocking": True,
                        "message": f"failed to parse JSONL row {lineno}: {exc}",
                    })
                    continue
                _scan_ledger_row(row, rel, lineno, findings)

    # 2. loop/config.json
    loop_cfg = root / "loop" / "config.json"
    if loop_cfg.exists():
        rel = loop_cfg.relative_to(root).as_posix()
        data = json.loads(loop_cfg.read_text(encoding="utf-8"))
        _scan_value(data, rel, findings)

    # 3. assets/**/*.json
    assets_dir = root / "assets"
    if assets_dir.exists():
        for json_path in sorted(assets_dir.rglob("*.json")):
            rel = json_path.relative_to(root).as_posix()
            data = json.loads(json_path.read_text(encoding="utf-8"))
            _scan_value(data, rel, findings)

    # 4. Optional payload JSON(s): operative rule text.
    for p in payload_paths or []:
        if p.exists():
            data = json.loads(p.read_text(encoding="utf-8"))
            _scan_value(data, str(p), findings)

    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Fail if unauthorized pause enums appear in registers.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--payload", type=Path, action="append", default=[], help="Optional payload JSON path to scan.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    findings = scan_registers(args.root, args.payload)
    if args.json:
        print(json.dumps({"lint_id": "L-32", "status": "FAIL" if findings else "PASS", "findings_count": len(findings), "findings": findings}, indent=2))
    else:
        for f in findings:
            print(f"{f['lint_id']} {f['finding_class']} {f['path']}:{f['field']}: {f['message']}")
        print(f"L-32 status: {'FAIL' if findings else 'PASS'} (findings: {len(findings)})")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
