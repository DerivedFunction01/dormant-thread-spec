#!/usr/bin/env python3
"""Fail-closed gate check for anti-boilerplate hard reject triggers (INTAKE-12-1).

Scans narrative/slice/storyline/asset/instance/ledger authored surfaces
(`data/slices/*.json`, `graph/storyline.json`, `docs/lanes/*.md`,
`assets/**/*.json`, `docs/instances/*.json`, and `ledger/**/*.{json,jsonl,md}`)
for three hard-reject classes:
  1. placeholder_stub: ungrounded TBD/TODO/Insert/lorem-ipsum stub tokens.
  2. restated_criteria: rubric/checklist-echo phrasing or repeated new-item pass_rule.
  3. formula_as_story: template skeletons, masked-skeleton repetition, or duplicate beat prose.

Exits 0 when clean and exits 1 when any blocking finding is detected.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

PLACEHOLDER_STUB_RE = re.compile(
    r"(\[\s*(?:TBD|TODO|INSERT\b[^\]]*)\s*\]|"
    r"<\s*(?:TBD|TODO|PLACEHOLDER)\s*>|"
    r"\b(?:TODO|FIXME)\s*:|"
    r"\blorem\s+ipsum\b|"
    r"\bXXX_PLACEHOLDER\b)",
    re.IGNORECASE,
)

RESTATED_CRITERIA_RE = re.compile(
    r"\b("
    r"meets\s+all\s+(?:the\s+)?criteria|"
    r"satisfies\s+the\s+requirement|"
    r"passes\s+(?:the\s+)?narrative\s+audit|"
    r"checks\s+all\s+(?:the\s+)?boxes|"
    r"as\s+required\s+by\s+the\s+spec|"
    r"per\s+the\s+rubric"
    r")\b",
    re.IGNORECASE,
)

FORMULA_AS_STORY_RE = re.compile(
    r"(\{\{[^}]+\}\}|"
    r"\[\s*scene\s+beat\s*\]|"
    r"\binsert\s+beat\s+here\b|"
    r"\bsetup\s*->\s*conflict\s*->\s*resolution\b|"
    r"\bTBD\s+beat\b)",
    re.IGNORECASE,
)

BRACKET_NUM_RE = re.compile(r"\[\d+\]")
PAREN_AXES_RE = re.compile(r"\([^()]*\)")

# Narrative/prose keys inside JSON slices, storyline graph, assets, and instances to scan.
PROSE_KEYS = frozenset({
    "prose",
    "summary",
    "description",
    "dialogue",
    "text",
    "line",
    "lines",
    "beat",
    "notes",
    "caption",
    "prompt",
    "body",
    "excerpt",
    "scene",
    "narrative",
    "stated",
    "private",
    "offscreen_goal",
    "contradiction",
    "memory_pruning",
    "dramatized_scene",
    "pass_rule",
})

EXACT_DUP_KEYS = frozenset({"prose", "dialogue", "excerpt", "narrative"})


def _normalize_skeleton(text: str) -> str:
    masked = BRACKET_NUM_RE.sub("[N]", text)
    masked = PAREN_AXES_RE.sub("(<axes>)", masked)
    return " ".join(masked.lower().split())


def _make_finding(root: Path, path: Path, finding_class: str, message: str) -> dict[str, Any]:
    try:
        rel = str(path.resolve().relative_to(root.resolve()))
    except ValueError:
        rel = str(path)
    return {
        "lint_id": "L-33",
        "finding_class": finding_class,
        "path": rel,
        "message": message,
        "blocking": True,
    }


def _check_text_triggers(
    root: Path,
    path: Path,
    location: str,
    text: str,
    findings: list[dict[str, Any]],
) -> None:
    for pattern, fclass, label in (
        (PLACEHOLDER_STUB_RE, "placeholder_stub", "placeholder stub"),
        (RESTATED_CRITERIA_RE, "restated_criteria", "restated-criteria boilerplate"),
        (FORMULA_AS_STORY_RE, "formula_as_story", "formula-as-story template"),
    ):
        m = pattern.search(text)
        if m:
            snippet = m.group(0).strip()
            findings.append(
                _make_finding(
                    root,
                    path,
                    fclass,
                    f"{location}: hard-reject {label} detected ({snippet!r})",
                )
            )


def _scan_json_value(
    root: Path,
    path: Path,
    obj: Any,
    findings: list[dict[str, Any]],
    key_path: str = "",
    last_key: str = "",
    prose_seen: dict[str, tuple[str, str]] | None = None,
    skeleton_seen: dict[str, list[str]] | None = None,
    pass_rule_seen: dict[str, list[str]] | None = None,
) -> None:
    if isinstance(obj, dict):
        if (
            pass_rule_seen is not None
            and obj.get("kind") == "new-item"
            and isinstance(obj.get("value"), dict)
            and isinstance(obj["value"].get("pass_rule"), str)
        ):
            norm_rule = " ".join(obj["value"]["pass_rule"].lower().split())
            if norm_rule:
                loc = f"{key_path}.value.pass_rule" if key_path else "value.pass_rule"
                locs = pass_rule_seen.setdefault(norm_rule, [])
                locs.append(loc)
                if len(locs) >= 2:
                    findings.append(
                        _make_finding(
                            root,
                            path,
                            "restated_criteria",
                            f"{loc}: repeated new-item value.pass_rule matches {locs[0]}",
                        )
                    )
        for k, v in obj.items():
            child = f"{key_path}.{k}" if key_path else str(k)
            _scan_json_value(
                root,
                path,
                v,
                findings,
                child,
                str(k),
                prose_seen,
                skeleton_seen,
                pass_rule_seen,
            )
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            child = f"{key_path}[{idx}]"
            _scan_json_value(
                root,
                path,
                item,
                findings,
                child,
                last_key,
                prose_seen,
                skeleton_seen,
                pass_rule_seen,
            )
    elif isinstance(obj, str) and last_key.lower() in PROSE_KEYS:
        _check_text_triggers(root, path, key_path or last_key, obj, findings)
        # Flag exact duplicate long prose across distinct entries in the same file.
        if prose_seen is not None and last_key.lower() in EXACT_DUP_KEYS:
            norm = " ".join(obj.lower().split())
            if len(norm) >= 120:
                if norm in prose_seen:
                    prev_path, prev_loc = prose_seen[norm]
                    findings.append(
                        _make_finding(
                            root,
                            path,
                            "formula_as_story",
                            f"{key_path}: duplicate narrative prose matches {prev_path}:{prev_loc}",
                        )
                    )
                else:
                    prose_seen[norm] = (str(path.name), key_path)
        # Flag masked-skeleton repetition (len >= 40 repeating >= 2 times in a file).
        if skeleton_seen is not None:
            skel = _normalize_skeleton(obj)
            if len(skel) >= 40:
                locs = skeleton_seen.setdefault(skel, [])
                locs.append(key_path or last_key)
                if len(locs) >= 2:
                    findings.append(
                        _make_finding(
                            root,
                            path,
                            "formula_as_story",
                            f"{key_path or last_key}: repeated masked-skeleton template matches {locs[0]}",
                        )
                    )


def _scan_json_file(root: Path, p: Path, findings: list[dict[str, Any]]) -> None:
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        findings.append(_make_finding(root, p, "placeholder_stub", f"unreadable JSON: {exc}"))
        return
    prose_seen: dict[str, tuple[str, str]] = {}
    skeleton_seen: dict[str, list[str]] = {}
    pass_rule_seen: dict[str, list[str]] = {}
    _scan_json_value(
        root,
        p,
        data,
        findings,
        prose_seen=prose_seen,
        skeleton_seen=skeleton_seen,
        pass_rule_seen=pass_rule_seen,
    )


def _scan_jsonl_file(root: Path, p: Path, findings: list[dict[str, Any]]) -> None:
    try:
        lines = p.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        findings.append(_make_finding(root, p, "placeholder_stub", f"unreadable JSONL: {exc}"))
        return
    prose_seen: dict[str, tuple[str, str]] = {}
    skeleton_seen: dict[str, list[str]] = {}
    pass_rule_seen: dict[str, list[str]] = {}
    for lineno, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped:
            continue
        try:
            row = json.loads(stripped)
        except json.JSONDecodeError as exc:
            findings.append(_make_finding(root, p, "placeholder_stub", f"line {lineno}: unreadable JSONL row: {exc}"))
            continue
        _scan_json_value(
            root,
            p,
            row,
            findings,
            key_path=f"line[{lineno}]",
            prose_seen=prose_seen,
            skeleton_seen=skeleton_seen,
            pass_rule_seen=pass_rule_seen,
        )


def _scan_md_file(root: Path, p: Path, findings: list[dict[str, Any]]) -> None:
    try:
        lines = p.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        findings.append(_make_finding(root, p, "placeholder_stub", f"unreadable markdown: {exc}"))
        return
    in_fence = False
    for lineno, line in enumerate(lines, 1):
        stripped = line.lstrip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        _check_text_triggers(root, p, f"line {lineno}", line, findings)


def scan_anti_boilerplate(root: Path) -> list[dict[str, Any]]:
    root = root.resolve()
    findings: list[dict[str, Any]] = []

    # 1. Scan data/slices/*.json
    slices_dir = root / "data" / "slices"
    if slices_dir.is_dir():
        for p in sorted(slices_dir.glob("*.json")):
            _scan_json_file(root, p, findings)

    # 2. Scan graph/storyline.json
    storyline = root / "graph" / "storyline.json"
    if storyline.is_file():
        _scan_json_file(root, storyline, findings)

    # 3. Scan docs/lanes/*.md
    lanes_dir = root / "docs" / "lanes"
    if lanes_dir.is_dir():
        for p in sorted(lanes_dir.glob("*.md")):
            _scan_md_file(root, p, findings)

    # 4. Scan assets/**/*.json
    assets_dir = root / "assets"
    if assets_dir.is_dir():
        for p in sorted(assets_dir.rglob("*.json")):
            if p.is_file():
                _scan_json_file(root, p, findings)

    # 5. Scan docs/instances/*.json
    instances_dir = root / "docs" / "instances"
    if instances_dir.is_dir():
        for p in sorted(instances_dir.glob("*.json")):
            if p.is_file():
                _scan_json_file(root, p, findings)

    # 6. Scan ledger/**/*.{json,jsonl,md}
    ledger_dir = root / "ledger"
    if ledger_dir.is_dir():
        for p in sorted(ledger_dir.rglob("*")):
            if not p.is_file():
                continue
            suf = p.suffix.lower()
            if suf == ".json":
                _scan_json_file(root, p, findings)
            elif suf == ".jsonl":
                _scan_jsonl_file(root, p, findings)
            elif suf == ".md":
                _scan_md_file(root, p, findings)

    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Anti-boilerplate hard reject gate (L-33)")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    findings = scan_anti_boilerplate(args.root)
    if args.json:
        print(json.dumps({"lint_id": "L-33", "status": "FAIL" if findings else "PASS", "findings": findings}, indent=2))
    else:
        for item in findings:
            print(f"{item['lint_id']} {item['finding_class']} {item['path']}: {item['message']}")
        print(f"L-33 status: {'FAIL' if findings else 'PASS'} (findings: {len(findings)})")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
