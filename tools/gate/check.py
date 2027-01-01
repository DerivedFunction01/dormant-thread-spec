#!/usr/bin/env python3
"""Gate runner. Python form of the gate entry point.

The starter gate catalog form is tools/gate/check.mjs (JavaScript) in
spec-synced repos. This repo implements its gate at tools/gate/check.py in
Python because its sim and ledger machinery is Python per the contracts.
The form difference is recorded in the build notes for the coordinator
delta record.

Implemented mechanically: L-08, L-09, L-10, L-11, L-14, L-22, L-23, L-24,
L-25, L-27, L-29, L-30, L-31, L-32, L-33, L-34, L-35, L-36, L-37, L-38, L-39, L-40,
plus two named mechanical subsets, L-03S (superseded-term subset) and
L-16S (unchallenged-dimension subset). Every other register row is
reported as declared-not-implemented with its register ID, never skipped
silently.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

VERSION = "1.0.0"

DECLARED_NOT_IMPLEMENTED = [
    {"lint_id": "L-01", "reason": "judgment-covered sentinel scan; a finding stands on a reader recompute, not a resolver output"},
    {"lint_id": "L-02", "reason": "judgment-covered restated-literal scan; a finding stands on a reader recompute"},
    {"lint_id": "L-03", "reason": "judgment-covered superseded-term scan; mechanical subset runs as L-03S only"},
    {"lint_id": "L-04", "reason": "pending generator verdicts; owns-edge check runs with the repo graph audit, not this runner"},
    {"lint_id": "L-05", "reason": "pending generator verdicts; value-equal copy check not yet mechanical"},
    {"lint_id": "L-06", "reason": "pending generator verdicts; fingerprint staleness needs every generated surface present"},
    {"lint_id": "L-07", "reason": "pending generator verdicts; regeneration diff needs every generator present"},
    {"lint_id": "L-12", "reason": "named in register; no declared index scope is present in data form yet"},
    {"lint_id": "L-13", "reason": "named in register; tally-in-prose comparison is judgment work over computed tallies"},
    {"lint_id": "L-15", "reason": "named in register; form mismatch needs the class register rows as its source of truth"},
    {"lint_id": "L-16", "reason": "named in register; full challenge-currency check needs round ledger additions; mechanical subset runs as L-16S only"},
    {"lint_id": "L-17", "reason": "named in register; dead-branch ruling lookup runs in graph/validate_graph.py"},
    {"lint_id": "L-18", "reason": "named in register; tried-ledger lookup is loop-operational state, not present at founding"},
    {"lint_id": "L-19", "reason": "named in register; round telemetry is loop-operational state, not present at founding"},
    {"lint_id": "L-20", "reason": "named in register; blocked aging is loop-operational state, not present at founding"},
    {"lint_id": "L-21", "reason": "named in register; operating-cost computation needs the loop config measure, unset at founding"},
    {"lint_id": "L-26", "reason": "named in register; prompt strings stand in tasks/ since the tasks migration, and the mechanical subset (hashes, harness identifiers, spacing marks) runs as L-27; the judgment remainder is snapshot labels and frozen lists inside body prose"},
]

ALLOWED_URLS = [
    "https://github.com/DerivedFunction01/dormant-thread-spec",
]
TEXT_SUFFIXES = {".md", ".json", ".txt", ".py"}
FIELD_TO_VOCAB = {
    "completeness_status": "completeness_status",
    "class_kind": "class_kind",
    "decision": "draw_decision",
    "draw_reason": "draw_reason",
    "no_draw_reason": "no_draw_reason",
    "provenance_class": "seed_provenance_class",
    "branch_state": "branch_state",
    "finding_class": "finding_class",
    "item_state": "item_state",
    "work_mode": "work_mode",
    "temporal_mode": "temporal_mode",
    "axis_form": "axis_form",
    "representation_form": "representation_form",
    "coverage_cell_state": "coverage_cell_state",
    "dispatch_source": "dispatch_source",
    "propagation_disposition": "propagation_disposition",
    "dimension_challenge_outcome": "dimension_challenge_outcome",
}
ASSET_SCHEMA_MAP = {
    "constants.json": "constants.schema.json",
    "seeds.json": "seed-register.schema.json",
    "classes.json": "class-register.schema.json",
    "protagonist.json": "protagonist.schema.json",
    "map.json": "map.schema.json",
    "ending_epilogues.json": "ending-epilogues.schema.json",
    "epistemic_conflicts_ledger.json": "epistemic-conflicts-ledger.schema.json",
    "foreshadowing_payoff_ledger.json": "foreshadowing-payoff-ledger.schema.json",
}

JSONL_SCHEMA_MAP = {
    "zones.jsonl": "zones.schema.json",
    "routes.jsonl": "routes.schema.json",
}

# Negative synthetic fixtures excluded from repo-wide L-03S / L-16S scans.
# Both checks remain active on all real repo files and still convict these
# fixtures when run with include_fixtures=True or rooted at tests/fixtures.
NEGATIVE_FIXTURE_PREFIXES = (
    ("tests", "fixtures"),
)


def is_negative_fixture_path(rel: Path) -> bool:
    return any(rel.parts[:len(prefix)] == prefix for prefix in NEGATIVE_FIXTURE_PREFIXES)


def finding(lint_id: str, finding_class: str, path: Path, root: Path, message: str, blocking: bool = True) -> dict[str, Any]:
    try:
        shown = str(path.relative_to(root))
    except ValueError:
        shown = str(path)
    return {"lint_id": lint_id, "finding_class": finding_class, "blocking": blocking, "path": shown, "message": message}


def iter_files(root: Path, suffixes: set[str]):
    if not root.exists():
        return
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix not in suffixes:
            continue
        parts = set(path.relative_to(root).parts)
        if ".git" in parts:
            continue
        yield path


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def vocabularies(root: Path) -> dict[str, list[str]]:
    data = load_json(root / "enums" / "vocabularies.json")
    if isinstance(data, dict):
        return data.get("vocabularies", {})
    return {}


def walk_values(node: Any):
    if isinstance(node, dict):
        for key, value in node.items():
            yield key, value
            yield from walk_values(value)
    elif isinstance(node, list):
        for item in node:
            yield from walk_values(item)


def check_l08(root: Path, findings: list) -> None:
    vocabs = vocabularies(root)
    if not vocabs:
        return
    schemas_dir = root / "data" / "schemas"
    if schemas_dir.exists():
        for schema_path in sorted(schemas_dir.glob("*.json")):
            schema = load_json(schema_path)
            if schema is None:
                continue
            for node in _walk_dicts(schema):
                enum = node.get("enum")
                desc = node.get("description", "")
                if not isinstance(enum, list) or not isinstance(desc, str):
                    continue
                match = re.search(r"Mirrors (\w+) in enums/vocabularies\.json", desc)
                if match and match.group(1) in vocabs:
                    if sorted(map(str, enum)) != sorted(map(str, vocabs[match.group(1)])):
                        findings.append(finding("L-08", "drift", schema_path, root, f"schema mirror of {match.group(1)} does not equal the owning vocabulary"))
    assets_dir = root / "assets"
    if assets_dir.exists():
        for asset in sorted(assets_dir.rglob("*.json")):
            data = load_json(asset)
            if data is None:
                continue
            for key, value in walk_values(data):
                vocab_name = FIELD_TO_VOCAB.get(key)
                if vocab_name and vocab_name in vocabs:
                    values = value if isinstance(value, list) else [value]
                    for item in values:
                        if isinstance(item, str) and item not in vocabs[vocab_name]:
                            findings.append(finding("L-08", "drift", asset, root, f"value {item} for {key} is not in vocabulary {vocab_name}"))


def _walk_dicts(node: Any):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from _walk_dicts(value)
    elif isinstance(node, list):
        for item in node:
            yield from _walk_dicts(item)


def schema_for_asset(asset: Path, root: Path) -> Path | None:
    parent = asset.parent.name
    if parent == "dimensions":
        candidate = root / "data" / "schemas" / "dimension-register.schema.json"
        return candidate if candidate.exists() else None
    if parent == "coverage":
        candidate = root / "data" / "schemas" / "coverage-grid.schema.json"
        return candidate if candidate.exists() else None
    name = ASSET_SCHEMA_MAP.get(asset.name)
    if name:
        candidate = root / "data" / "schemas" / name
        return candidate if candidate.exists() else None
    return None


def check_l09_l10(root: Path, findings: list, unchecked: list) -> None:
    try:
        from jsonschema import Draft202012Validator
    except ImportError:
        findings.append(finding("L-09", "drift", root, root, "jsonschema library unavailable"))
        return
    targets: list[Path] = []
    assets_dir = root / "assets"
    if assets_dir.exists():
        targets.extend(sorted(assets_dir.rglob("*.json")))
    for asset in targets:
        schema_path = schema_for_asset(asset, root)
        if schema_path is None:
            unchecked.append(str(asset.relative_to(root)) if asset.is_relative_to(root) else str(asset))
            continue
        schema = load_json(schema_path)
        data = load_json(asset)
        if schema is None or data is None:
            findings.append(finding("L-09", "drift", asset, root, "file or schema is not valid JSON"))
            continue
        validator = Draft202012Validator(schema)
        for error in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
            findings.append(finding("L-09", "drift", asset, root, f"schema conformance: {error.message} at {list(error.path)}"))
            if isinstance(data, dict) and isinstance(schema, dict) and schema.get("additionalProperties") is False:
                props = set(schema.get("properties", {}))
                extra = set(data) - props
                if extra and "Additional properties" in error.message:
                    findings.append(finding("L-10", "drift", asset, root, f"keys without schema: {sorted(extra)}"))
    if assets_dir.exists():
        for table in sorted(assets_dir.rglob("*.jsonl")):
            schema_name = JSONL_SCHEMA_MAP.get(table.name)
            if not schema_name:
                continue
            schema_path = root / "data" / "schemas" / schema_name
            schema = load_json(schema_path)
            if schema is None:
                findings.append(finding("L-09", "drift", table, root, "record schema is not valid JSON"))
                continue
            validator = Draft202012Validator(schema)
            for lineno, line in enumerate(table.read_text(encoding="utf-8").splitlines(), start=1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except Exception:
                    findings.append(finding("L-09", "drift", table, root, f"record on line {lineno} is not valid JSON"))
                    continue
                for error in sorted(validator.iter_errors(record), key=lambda e: list(e.path)):
                    findings.append(finding("L-09", "drift", table, root, f"schema conformance line {lineno}: {error.message} at {list(error.path)}"))


def check_l11(root: Path, findings: list) -> None:
    known: set[str] = set()
    seeds = root / "assets" / "seeds.json"
    sources = [seeds] if seeds.exists() else []
    if not sources:
        for candidate in iter_files(root, {".json"}) or []:
            data = load_json(candidate)
            if isinstance(data, list) and data and all(isinstance(r, dict) and "seed_id" in r for r in data):
                sources.append(candidate)
    for source in sources:
        data = load_json(source)
        rows = data if isinstance(data, list) else []
        for row in rows:
            if isinstance(row, dict) and isinstance(row.get("seed_id"), str):
                known.add(row["seed_id"])
    if not sources:
        return
    for path in iter_files(root, TEXT_SUFFIXES) or []:
        if path in sources or "loop" in path.relative_to(root).parts and "skills" in path.relative_to(root).parts:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        local_known = set(known)
        own = load_json(path) if path.suffix == ".json" else None
        if isinstance(own, list):
            for row in own:
                if isinstance(row, dict) and isinstance(row.get("seed_id"), str):
                    local_known.add(row["seed_id"])
        for ref in sorted(set(re.findall(r"(?<![A-Za-z0-9-])SEED-[A-Z0-9][A-Z0-9-]*(?![A-Za-z0-9-]|\.md)", text))):
            if ref not in local_known:
                findings.append(finding("L-11", "drift", path, root, f"seed reference {ref} is not in the seed register"))


def check_l14(root: Path, findings: list) -> None:
    heading_re = re.compile(r"^#{1,6}\s+(addendum|correction log|superseded copy)\b", re.IGNORECASE)
    dated_heading_re = re.compile(r"^#{1,6}\s+.*\b\d{4}-\d{2}-\d{2}\b.*(addendum|correction log)", re.IGNORECASE)
    for path in iter_files(root, {".md"}) or []:
        rel = path.relative_to(root)
        if rel.parts and rel.parts[0] in {"archive"}:
            continue
        if "loop" in rel.parts and "skills" in rel.parts:
            continue
        for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            if heading_re.match(line) or dated_heading_re.match(line):
                findings.append(finding("L-14", "governance_by_copy", path, root, f"dated addendum or correction-log heading: {line.strip()}"))


def check_l22(root: Path, findings: list) -> None:
    schemas_dir = root / "data" / "schemas"
    if schemas_dir.exists():
        for schema_path in sorted(schemas_dir.glob("*.json")):
            schema = load_json(schema_path)
            if not isinstance(schema, dict) or "x-completeness" not in schema:
                findings.append(finding("L-22", "drift", schema_path, root, "schema carries no x-completeness declaration"))
                continue
            status = schema.get("x-completeness", {}).get("status")
            asset_name = None
            for key, value in ASSET_SCHEMA_MAP.items():
                if value == schema_path.name:
                    asset_name = key
            if asset_name:
                asset = root / "assets" / asset_name
                data = load_json(asset) if asset.exists() else None
                props = schema.get("properties", {}) if isinstance(schema, dict) else {}
                if isinstance(data, dict) and "completeness_status" in props and data.get("completeness_status") != status:
                    findings.append(finding("L-22", "drift", asset, root, "object-shaped canonical JSON does not carry its schema declared completeness status in file"))
    # In-file declaration is required only where the file's schema admits a
    # completeness_status property. A schema with additionalProperties false
    # and no such property carries its declaration in x-completeness alone;
    # requiring an undeclared key there would convict the schema itself.
    assets_dir = root / "assets"
    if assets_dir.exists():
        for asset in sorted(assets_dir.rglob("*.json")):
            data = load_json(asset)
            schema_path = schema_for_asset(asset, root)
            if not isinstance(data, dict) or schema_path is None:
                continue
            schema = load_json(schema_path)
            props = schema.get("properties", {}) if isinstance(schema, dict) else {}
            if "completeness_status" in props and "completeness_status" not in data:
                if not any(f["path"] == str(asset.relative_to(root)) and f["lint_id"] == "L-22" for f in findings):
                    findings.append(finding("L-22", "drift", asset, root, "object-shaped canonical JSON carries no in-file completeness status"))


def check_l23(root: Path, findings: list) -> None:
    vocabs = vocabularies(root)
    if not vocabs:
        return
    for path in iter_files(root, {".md"}) or []:
        rel = path.relative_to(root)
        if rel.parts and rel.parts[0] in {"archive", "enums"}:
            continue
        if "loop" in rel.parts and "skills" in rel.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for name, values in vocabs.items():
            if len(values) < 3:
                continue
            forms = [", ".join(values), "`, `".join(values), "\n".join(f"- {v}" for v in values)]
            if any(form in text for form in forms):
                findings.append(finding("L-23", "restated_canonical_value", path, root, f"vocabulary {name} reproduced verbatim as a list in prose"))


def check_l24(root: Path, findings: list) -> None:
    scope_files: list[Path] = []
    for rel in [
        "loop/config.example.json",
        "loop/config.json",
        "loop/schedule_inventory.md",
        "bindings/gemini/schedule-config.json",
    ]:
        candidate = root / rel
        if candidate.exists():
            scope_files.append(candidate)
    for base in ["docs", "checklists"]:
        directory = root / base
        if directory.exists():
            for p in iter_files(directory, TEXT_SUFFIXES) or []:
                if p.relative_to(root).parts[:2] == ("docs", "lanes"):
                    continue  # imported predecessor content: scrub class, not this scan
                scope_files.append(p)
    url_re = re.compile(r"https?://[^\s\"')\]]+")
    abs_re = re.compile(r"(?<![\w/])/(?:home|Users|tmp)/[^\s\"')\]]+|[A-Za-z]:\\[^\s\"'*]+(?:\\[^\s\"'*]+)*")
    for path in sorted(set(scope_files)):
        rel = path.relative_to(root) if path.is_relative_to(root) else path
        in_basis = False
        for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1):
            if isinstance(rel, Path) and rel.parts[:2] == ("docs", "decisions"):
                if re.match(r"^##\s+", line):
                    in_basis = line.strip().lower().startswith("## basis")
                if in_basis:
                    continue
            for url in url_re.findall(line):
                if any(url.startswith(allowed) for allowed in ALLOWED_URLS):
                    continue
                if "json-schema.org" in url:
                    continue
                findings.append(finding("L-24", "drift", path, root, f"out-of-repo URL pointer at line {lineno}: {url}"))
            for match in abs_re.findall(line):
                findings.append(finding("L-24", "drift", path, root, f"absolute path outside repo at line {lineno}: {match}"))


def check_l25(root: Path, findings: list) -> None:
    for path in iter_files(root, {".json"}) or []:
        rel = path.relative_to(root)
        if rel.parts and rel.parts[0] == "skills":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        stripped = text.strip()
        if not stripped or stripped in ("[]", "{}"):
            continue
        if len(stripped.splitlines()) != 1:
            continue
        if load_json(path) is None:
            continue
        findings.append(finding("L-25", "drift", path, root, "JSON file parses but stands on a single line; the printed form is required (canonical-form rule (j))"))


def check_l27(root: Path, findings: list) -> None:
    tasks_dir = root / "tasks"
    if not tasks_dir.exists():
        return
    patterns = [
        (re.compile(r"\b[0-9a-f]{64}\b"), "hash in a canonical task file"),
        (re.compile(r"schedule_id"), "schedule_id string in a canonical task file"),
        (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b"), "harness identifier in a canonical task file"),
        (re.compile(r":\d{2}\b"), "minute-mark spacing in a canonical task file"),
        (re.compile(r"minute_marks"), "spacing marks in a canonical task file"),
    ]
    for path in sorted(tasks_dir.rglob("TASK.md")):
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern, message in patterns:
            if pattern.search(text):
                findings.append(finding("L-27", "drift", path, root, message))


def check_l03s(root: Path, findings: list, include_fixtures: bool = False) -> None:
    aux_terms = ("auxiliary", "bot", "drone", "fauna", "predecessor", "superseded_term", "superseded-term", "never as the prime body", "negated", "negative test")
    prime_patterns = [
        re.compile(r"Prime Body is a quadruped", re.IGNORECASE),
        re.compile(r"quadruped Prime Body", re.IGNORECASE),
        re.compile(r"Prime Body[^\n]{0,30}quadruped form", re.IGNORECASE),
    ]
    spot_re = re.compile(r"\b(spot-class|spot scout|spot prime)\b", re.IGNORECASE)
    quad_re = re.compile(r"\bquadruped\b", re.IGNORECASE)
    skip_files = {
        Path("assets/protagonist.json"),
        Path("checklists/drift-checks.md"),
        Path("checklists/founding-gate.md"),
        Path("docs/canonical-form.md"),
        Path("ledger/founding/FOUNDING-BASELINE-2026-12-27.md"),
        Path("ledger/founding/RECONCILIATION-SUMMARY-2026-12-28.md"),
    }
    for path in iter_files(root, {".md", ".txt", ".json"}) or []:
        rel = path.relative_to(root)
        if not include_fixtures and is_negative_fixture_path(rel):
            continue
        if rel.parts[:2] == ("docs", "decisions") or rel in skip_files:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        hit = False
        reason = "superseded term quadruped applied to the Prime Body (mechanical subset of L-03)"
        if any(p.search(text) for p in prime_patterns):
            hit = True
        else:
            for line in text.splitlines():
                low = line.lower()
                if any(a in low for a in aux_terms):
                    continue
                if spot_re.search(line):
                    hit = True
                    reason = "unscoped Spot-class/Spot scout/Spot prime reference (violates ADR-002 bipedal humanoid Prime Body)"
                    break
                if quad_re.search(line) and "player" in low:
                    hit = True
                    reason = "unscoped quadruped reference paired with player (violates ADR-002 bipedal humanoid Prime Body)"
                    break
        if hit:
            findings.append(finding("L-03S", "superseded_value_present", path, root, reason))


def check_l16s(root: Path, findings: list, include_fixtures: bool = False) -> None:
    candidates: list[Path] = []
    dims = root / "assets" / "dimensions"
    if dims.exists():
        candidates.extend(sorted(dims.glob("*.json")))
    for path in iter_files(root, {".json"}) or []:
        rel = path.relative_to(root)
        if not include_fixtures and is_negative_fixture_path(rel):
            continue
        if "fixture" in path.name and "dimension" in path.name:
            candidates.append(path)
    for path in sorted(set(candidates)):
        data = load_json(path)
        if not isinstance(data, dict):
            continue
        axes = data.get("axes")
        challenge = data.get("challenge")
        records = challenge.get("records") if isinstance(challenge, dict) else None
        if isinstance(axes, list) and axes and (not isinstance(challenge, dict) or not challenge or not records):
            findings.append(finding("L-16S", "unchallenged_dimension", path, root, "class has axes or additions and its challenge block carries no records (mechanical subset of L-16)"))


def check_l29(root: Path, findings: list) -> None:
    # Verb parity: the code-ward leg of reference resolution, ported from
    # the starter's reference-resolution scanner (c605907) into this
    # repo's Python gate form. A target declares verb surfaces in
    # tools/gate/data/reference-resolution.json: the tool, the files or
    # roots whose mandates are read, a mandate pattern whose first
    # capture group is the verb, and a verb pattern whose first capture
    # group is a verb the tool's source defines. A mandated verb with
    # no definition in the tool's source is convicted at its mandate
    # site; an unreadable declared tool fails closed. With no data
    # file the leg stands idle, as in the starter form.
    data_path = root / "tools" / "gate" / "data" / "reference-resolution.json"
    if not data_path.exists():
        return
    data = load_json(data_path)
    if not isinstance(data, dict):
        findings.append(finding("L-29", "unresolvable_reference", data_path, root, "verb-parity data file does not parse; the leg fails closed"))
        return
    for surface in data.get("verb_surfaces", []):
        tool_rel = surface.get("tool", "")
        tool_path = root / tool_rel
        try:
            tool_text = tool_path.read_text(encoding="utf-8")
        except OSError:
            findings.append(finding("L-29", "unresolvable_reference", tool_path, root, "declared verb-surface tool could not be read; the leg fails closed"))
            continue
        verb_re = re.compile(surface["verb_pattern"])
        defined = {match.group(1) for match in verb_re.finditer(tool_text)}
        mandate_re = re.compile(surface["mandate_pattern"])
        mandate_files: list[Path] = [root / rel for rel in surface.get("files", [])]
        for rel_root in surface.get("roots", []):
            mandate_files.extend(iter_files(root / rel_root, {".md", ".json", ".txt"}) or [])
        for path in sorted(set(mandate_files)):
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for lineno, line in enumerate(text.splitlines(), start=1):
                for match in mandate_re.finditer(line):
                    if match.group(1) not in defined:
                        findings.append(finding("L-29", "unresolvable_reference", path, root, f"verb \"{match.group(1)}\" is mandated for {tool_rel} at line {lineno}, whose source defines no such verb"))


def check_l30(root: Path, findings: list) -> None:
    # Value parity: the value-ward leg of reference resolution, ported
    # from the starter's reference-resolution scanner (48b5420) into this
    # repo's Python gate form, beside the verb-parity leg L-29. A target
    # declares value-parity surfaces in the same data file
    # (tools/gate/data/reference-resolution.json): the files or roots
    # naming dispatch filter values, a pattern whose first capture group
    # is a named value, the register file, and the register field the
    # values select by. A named value matching no row of the register
    # under the declared field is convicted at its site; an unreadable
    # or unparseable declared register fails closed. With no data file
    # the leg stands idle, as in the starter form; an unparseable data
    # file stands convicted under L-29's fail-closed finding.
    data_path = root / "tools" / "gate" / "data" / "reference-resolution.json"
    if not data_path.exists():
        return
    data = load_json(data_path)
    if not isinstance(data, dict):
        return
    for parity in data.get("value_parity", []):
        register_rel = parity.get("register", "")
        register_path = root / register_rel
        try:
            register_text = register_path.read_text(encoding="utf-8")
        except OSError:
            findings.append(finding("L-30", "unresolvable_reference", register_path, root, "declared value-parity register could not be read; the leg fails closed"))
            continue
        field = parity.get("field", "")
        try:
            stripped = register_text.strip()
            if stripped.startswith("["):
                rows = json.loads(stripped)
            else:
                rows = [json.loads(line) for line in stripped.splitlines() if line.strip()]
        except Exception:
            findings.append(finding("L-30", "unresolvable_reference", register_path, root, "declared value-parity register does not parse as JSON rows; the leg fails closed"))
            continue
        populated: set[str] = set()
        for row in rows:
            if isinstance(row, dict):
                value = row.get(field)
                if value is not None and value != "":
                    populated.add(str(value))
        value_re = re.compile(parity["pattern"])
        surface_files: list[Path] = [root / rel for rel in parity.get("files", [])]
        for rel_root in parity.get("roots", []):
            surface_files.extend(iter_files(root / rel_root, {".md", ".json", ".txt"}) or [])
        for path in sorted(set(surface_files)):
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            seen: set[str] = set()
            for lineno, line in enumerate(text.splitlines(), start=1):
                for match in value_re.finditer(line):
                    value = match.group(1)
                    if value in seen:
                        continue
                    seen.add(value)
                    if value not in populated:
                        findings.append(finding("L-30", "unresolvable_reference", path, root, f"value \"{value}\" is named on the dispatch surface at line {lineno} and matches no row of {register_rel} under field \"{field}\""))


def check_l31(root: Path, findings: list) -> None:
    # Register population: ported from the starter's gate catalog
    # scanner register-population (48b5420) into this repo's Python gate
    # form. A target declares registers in
    # tools/gate/data/register-population.json: the register file, the
    # selection key, and the minimum populated share (default full
    # population). A declared key populated under its declared share of
    # the register's rows is convicted on the register; an unreadable
    # declared register or an unparseable data file fails closed. With
    # no data file the leg stands idle, as in the catalog form.
    data_path = root / "tools" / "gate" / "data" / "register-population.json"
    if not data_path.exists():
        return
    data = load_json(data_path)
    if not isinstance(data, dict):
        findings.append(finding("L-31", "drift", data_path, root, "register-population data file does not parse; the leg fails closed"))
        return
    for reg in data.get("registers", []):
        register_rel = reg.get("file", "")
        register_path = root / register_rel
        try:
            register_text = register_path.read_text(encoding="utf-8")
        except OSError:
            findings.append(finding("L-31", "drift", register_path, root, "declared register could not be read; the leg fails closed"))
            continue
        try:
            stripped = register_text.strip()
            if stripped.startswith("["):
                rows = json.loads(stripped)
            else:
                rows = [json.loads(line) for line in stripped.splitlines() if line.strip()]
        except Exception:
            findings.append(finding("L-31", "drift", register_path, root, "declared register does not parse as JSON rows; the leg fails closed"))
            continue
        key = reg.get("key", "")
        populated = sum(
            1
            for row in rows
            if isinstance(row, dict) and row.get(key) is not None and row.get(key) != ""
        )
        min_share = reg.get("min_share", 1)
        share = populated / len(rows) if rows else 0
        if share < min_share:
            findings.append(finding("L-31", "drift", register_path, root, f"selection key \"{key}\" is populated on {populated} of {len(rows)} rows (share {share:.3f}), under the declared minimum {min_share}"))


def check_l32(root: Path, findings: list) -> None:
    # Manufactured waits: a pause or awaiting-owner state an agent attaches
    # to builder work or to a ticket, with no owner instruction behind it.
    # The checker's face (tools/gate/check_no_pause_enums.py) states its
    # governed operative surfaces and its scope distinctions: the
    # founding-gate token standing alone as a state value is vocabulary,
    # not an order, while the same token embedded in operative instruction
    # text is a pause order on a struck gate and is convicted (ADR-019);
    # directives quoted in evidence prose are not operative states. An
    # unloadable checker fails closed.
    from importlib.util import module_from_spec, spec_from_file_location
    mod_path = Path(__file__).resolve().parent / "check_no_pause_enums.py"
    spec = spec_from_file_location("check_no_pause_enums", mod_path)
    if spec is None or spec.loader is None:
        findings.append(finding("L-32", "manufactured_pause_enum", mod_path, root, "check_no_pause_enums.py failed to load; fails closed"))
        return
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    for item in mod.scan_registers(root):
        findings.append(item)


def check_l33(root: Path, findings: list) -> None:
    # Anti-boilerplate hard reject triggers (placeholder stubs, restated criteria, formula-as-story).
    from importlib.util import module_from_spec, spec_from_file_location
    mod_path = Path(__file__).resolve().parent / "check_anti_boilerplate.py"
    spec = spec_from_file_location("check_anti_boilerplate", mod_path)
    if spec is None or spec.loader is None:
        findings.append(finding("L-33", "placeholder_stub", mod_path, root, "check_anti_boilerplate.py failed to load; fails closed"))
        return
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    for item in mod.scan_anti_boilerplate(root):
        findings.append(item)


LANE_SECTION_DECL_RES = [
    re.compile(r"^\s*#{0,6}\s*\**Section\s+(\d+(?:\.\d+)?)\b"),
    re.compile(r"^\s*#{1,6}\s*\**(\d+(?:\\?\.\d+)?)\\?\.\s"),
    re.compile(r"^\s*#{1,6}\s*\**(\d+(?:\\?\.\d+)?)\s+\**[A-Z(]"),
    re.compile(r"^\s*#{1,6}\s*\**Sec\.?\s+(\d+(?:\.\d+)?)\b"),
    re.compile(r"^(\d+(?:\.\d+)?)\s+[A-Z][A-Za-z]"),
    re.compile(r"^(\d+(?:\.\d+)?)\.\s+[A-Z]"),
    re.compile(r"^End of Section\s+(\d+(?:\.\d+)?)\b"),
]
LANE_REF_RE = re.compile(r"LANE-([A-Z]+)\s+Sec(?:tion)?\s+(\d+(?:\.\d+)?)")


def lane_sections(path: Path) -> set[str]:
    """Section numbers a lane file declares, across the header forms the
    lane files carry: markdown numbered headers (bold and escaped-dot
    forms included), plain `Section N:` lines, bare numbered header
    lines, and `End of Section N.` closers."""
    secs: set[str] = set()
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        for pattern in LANE_SECTION_DECL_RES:
            match = pattern.match(line)
            if match:
                secs.add(match.group(1).replace("\\", ""))
                break
    return secs


def check_l34(root: Path, findings: list) -> None:
    # Stale cross-reference: a `LANE-<X> Sec(tion) N[.M]` citation whose
    # cited section is absent from the target lane file's declared
    # sections. A top-level N resolves when N or any N.M stands declared;
    # a subsection N.M resolves only when declared exactly, so a section
    # renumber with no reference updates (the DROP1252-EB2-01 class) is
    # convicted at each citing site. The same-lane bare `Sec` form stands
    # outside this check's claim, as the register row states.
    lanes_dir = root / "docs" / "lanes"
    if not lanes_dir.exists():
        return
    lanes: dict[str, set[str]] = {}
    for path in sorted(lanes_dir.glob("LANE-*.md")):
        match = re.match(r"LANE-([A-Z]+)-", path.name)
        if match:
            lanes[match.group(1)] = lane_sections(path)

    def resolves(lane: str, sec: str) -> bool:
        declared = lanes.get(lane, set())
        if sec in declared:
            return True
        if "." not in sec:
            return any(s.startswith(sec + ".") for s in declared)
        return False

    for base in ["docs", "checklists", "tasks", "loop"]:
        directory = root / base
        if not directory.exists():
            continue
        for path in iter_files(directory, {".md"}) or []:
            if "archive" in path.relative_to(root).parts:
                continue
            for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1):
                for match in LANE_REF_RE.finditer(line):
                    lane, sec = match.group(1), match.group(2)
                    if lane in lanes and not resolves(lane, sec):
                        findings.append(finding("L-34", "unresolvable_reference", path, root, f"cross-reference \"{match.group(0)}\" at line {lineno} cites a section not declared in the LANE-{lane} file"))


def check_l35(root: Path, findings: list) -> None:
    # Slice-pin parity: every slice_sha256 pin in a pin-carrying
    # regression case file recomputes as the SHA-256 of the raw bytes of
    # the slice file its case names (the RC-SLICE-01 class). A case file
    # that does not parse fails closed; a named slice file that does not
    # exist is convicted at the case.
    def walk(node: Any):
        if isinstance(node, dict):
            if "slice_sha256" in node and "slice_path" in node:
                yield node
            for value in node.values():
                yield from walk(value)
        elif isinstance(node, list):
            for item in node:
                yield from walk(item)

    for rel in [
        "tests/regression_cases_offline.json",
        "tests/regression_cases_live_only.json",
        "docs/instances/regression_cases.json",
    ]:
        path = root / rel
        if not path.exists():
            continue
        data = load_json(path)
        if data is None:
            findings.append(finding("L-35", "drift", path, root, "pin-carrying regression case file does not parse; the leg fails closed"))
            continue
        for case in walk(data):
            slice_path = root / str(case["slice_path"])
            case_id = case.get("id") or case.get("case_id") or "?"
            if not slice_path.exists():
                findings.append(finding("L-35", "drift", path, root, f"case {case_id} names slice file {case['slice_path']}, which does not exist"))
                continue
            actual = hashlib.sha256(slice_path.read_bytes()).hexdigest()
            if actual != case["slice_sha256"]:
                findings.append(finding("L-35", "drift", path, root, f"case {case_id} pins slice_sha256 {str(case['slice_sha256'])[:8]} but {case['slice_path']} recomputes to {actual[:8]}"))


def check_l36(root: Path, findings: list) -> None:
    # Ledger enum parity (the L-30 value-parity pattern): every state
    # and status value in ledger/defects.jsonl belongs to the sets
    # declared in tools/gate/data/ledger-enums.json, which govern
    # ledger/ledger.py's rows (the tool declares no set of its own; its
    # read is state-first, `row.get("state") or row.get("status")`).
    # A row carrying the legacy status key at all is convicted: the
    # mirror was dropped from the rows and state governs exclusively
    # (ADR-014). The data file's disagreement exemption list stands
    # empty. With no data file the leg stands idle; an unparseable data
    # file or register fails closed.
    data_path = root / "tools" / "gate" / "data" / "ledger-enums.json"
    if not data_path.exists():
        return
    data = load_json(data_path)
    if not isinstance(data, dict):
        findings.append(finding("L-36", "drift", data_path, root, "ledger-enums data file does not parse; the leg fails closed"))
        return
    register = root / data.get("register", "ledger/defects.jsonl")
    if not register.exists():
        findings.append(finding("L-36", "drift", register, root, "declared ledger register could not be read; the leg fails closed"))
        return
    states = set(data.get("states", []))
    priorities = set(data.get("priorities", []))
    severities = set(data.get("severities", []))
    expected_severity = {
        "P0": "blocking",
        "P1": "blocking",
        "P2": "non_blocking",
        "P3": "non_blocking",
        "unrated": "unrated",
    }
    for lineno, line in enumerate(register.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except Exception:
            findings.append(finding("L-36", "drift", register, root, f"ledger row on line {lineno} does not parse; the leg fails closed"))
            continue
        if not isinstance(row, dict):
            continue
        row_id = row.get("id", f"line {lineno}")
        if "state" in row and row["state"] not in states:
            findings.append(finding("L-36", "drift", register, root, f"row {row_id} carries state \"{row['state']}\", outside the declared state set"))
        if "status" in row:
            findings.append(finding("L-36", "drift", register, root, f"row {row_id} carries legacy key \"status\"; state governs exclusively (ADR-014)"))
        priority = row.get("priority")
        severity = row.get("severity")
        if priority not in priorities:
            findings.append(finding("L-36", "drift", register, root, f"row {row_id} carries missing or out-of-enum priority {priority!r}"))
        if severity not in severities:
            findings.append(finding("L-36", "drift", register, root, f"row {row_id} carries missing or out-of-enum severity {severity!r}"))
        if priority in expected_severity and severity in severities and severity != expected_severity[priority]:
            findings.append(
                finding(
                    "L-36",
                    "drift",
                    register,
                    root,
                    f"row {row_id} has priority/severity mismatch: priority={priority!r} requires severity={expected_severity[priority]!r}, got {severity!r}",
                )
            )


DRIVE_TOKEN_RE = re.compile(r"[A-Za-z0-9_-]{28,}")
URL_RE = re.compile(r"https?://\S+")


def drive_like(token: str) -> bool:
    if re.fullmatch(r"[0-9a-fA-F]{40}", token) or re.fullmatch(r"[0-9a-fA-F]{64}", token):
        return False
    return (
        any(c.isupper() for c in token)
        and any(c.islower() for c in token)
        and sum(c.isdigit() for c in token) >= 2
        and ("-" in token or "_" in token)
    )


def check_l37(root: Path, findings: list) -> None:
    # Drive-identifier scan: no tracked text surface in scope carries a
    # Drive document identifier (the GAP-row precedent: a 30-plus
    # character identifier in a ledger row's source field). The pattern
    # requires 28+ token characters with mixed case, at least two
    # digits, and a hyphen or underscore; pure-hex 40/64 tokens (commit
    # and content hashes) and URLs stand outside it.
    targets: list[Path] = []
    ledger = root / "ledger" / "defects.jsonl"
    if ledger.exists():
        targets.append(ledger)
    docs = root / "docs"
    if docs.exists():
        targets.extend(iter_files(docs, {".md"}) or [])
    for path in sorted(set(targets)):
        for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1):
            for token in DRIVE_TOKEN_RE.findall(URL_RE.sub("", line)):
                if drive_like(token):
                    findings.append(finding("L-37", "drift", path, root, f"Drive-identifier-shaped token at line {lineno}: {token}"))


def check_l38(root: Path, findings: list) -> None:
    # Banned dash scan: em dash (U+2014) and en dash (U+2013) in prose
    # lines of docs/lanes/*.md, code fences excluded. No earlier check
    # covered the lane docs (the slice and dialogue checkers cover their
    # own surfaces only); lane prose kept arriving with dashes and being
    # cured by hand in the sync-down runs.
    lanes_dir = root / "docs" / "lanes"
    if not lanes_dir.exists():
        return
    for path in sorted(lanes_dir.glob("*.md")):
        in_fence = False
        for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for char, name in [("\u2014", "em dash"), ("\u2013", "en dash")]:
                if char in line:
                    findings.append(finding("L-38", "drift", path, root, f"banned {name} in prose at line {lineno}"))




def check_l39(root: Path, findings: list) -> None:
    """GAP-BOTW-13: BOTW/Mushoku invariants + XL_S4_01_SPEC parity vs slice_04."""
    sim_path = root / "sim" / "dt_sim_validator.py"
    if not sim_path.exists():
        findings.append(finding("L-39", "drift", sim_path, root, "sim/dt_sim_validator.py missing; L-39 fails closed"))
        return
    from importlib.util import module_from_spec, spec_from_file_location
    spec = spec_from_file_location("dt_sim_validator_l39", sim_path)
    if spec is None or spec.loader is None:
        findings.append(finding("L-39", "drift", sim_path, root, "failed to load sim/dt_sim_validator.py"))
        return
    mod = module_from_spec(spec)
    sys.modules["dt_sim_validator_l39"] = mod
    try:
        spec.loader.exec_module(mod)
    except Exception as exc:
        findings.append(finding("L-39", "drift", sim_path, root, f"dt_sim_validator failed to import: {exc}"))
        return

    res = mod.check_botw_mushoku_invariants(root)
    for err in res.get("errors", []):
        findings.append(finding("L-39", "drift", sim_path, root, err))

    # Verify XL_S4_01_SPEC parity vs slice_04
    ssot_path = root / "sim" / "dormant_thread_ssot.py"
    s4_path = root / "data" / "slices" / "slice_04_pioneer_origin_mana_compute.json"
    if not ssot_path.exists() or not s4_path.exists():
        findings.append(finding("L-39", "drift", s4_path, root, "XL_S4_01_SPEC parity target missing"))
        return
    ssot_spec = spec_from_file_location("dt_ssot_l39", ssot_path)
    if ssot_spec is None or ssot_spec.loader is None:
        findings.append(finding("L-39", "drift", ssot_path, root, "failed to load dormant_thread_ssot.py"))
        return
    ssot = module_from_spec(ssot_spec)
    sys.modules["dt_ssot_l39"] = ssot
    ssot_spec.loader.exec_module(ssot)
    xl = ssot.XL_S4_01_SPEC

    try:
        s4_data = json.loads(s4_path.read_text(encoding="utf-8"))
    except Exception as exc:
        findings.append(finding("L-39", "drift", s4_path, root, f"slice_04 JSON parse failed: {exc}"))
        return

    raw_s4 = s4_path.read_text(encoding="utf-8")
    if '"xl_s4_01_placeholder"' in raw_s4:
        findings.append(finding("L-39", "drift", s4_path, root, "retired key xl_s4_01_placeholder present in slice_04"))
    if '"xl_s4_01_spec"' not in raw_s4:
        findings.append(finding("L-39", "drift", s4_path, root, "canonical key xl_s4_01_spec missing in slice_04"))

    xl_entry = None
    for row in s4_data.get("cross_lane_checks", []):
        if row.get("check_id") == "XL-S4-01":
            xl_entry = row
            break
    if xl_entry is None:
        findings.append(finding("L-39", "drift", s4_path, root, "XL-S4-01 cross_lane_checks entry missing in slice_04"))
        return
    if xl_entry.get("status") != "specified":
        findings.append(finding("L-39", "drift", s4_path, root, f"XL-S4-01 status must be 'specified', got {xl_entry.get('status')!r}"))
    sv = xl_entry.get("specified_values", {})
    expected = {
        "nominal_e4_bps": xl.nominal_e4_bps,
        "hardcore_e4_bps": xl.hardcore_e4_bps,
        "passive_cool_bps": xl.passive_cool_bps,
        "shunt_throttle_at_bps": xl.shunt_throttle_at_bps,
        "shunt_throttle_net_bps": xl.shunt_throttle_net_bps,
    }
    for k, exp_v in expected.items():
        if sv.get(k) != exp_v:
            findings.append(finding("L-39", "drift", s4_path, root, f"XL-S4-01 {k} mismatch: slice_04={sv.get(k)!r}, ssot={exp_v!r}"))


_AUTHOR_SPLICE_NAMES = (
    "Brandon Sanderson",
    "Patrick Rothfuss",
    "George R. R. Martin",
    "J. R. R. Tolkien",
    "Ursula K. Le Guin",
    "Susanna Clarke",
    "Joe Abercrombie",
    "Robin Hobb",
    "Steven Erikson",
    "Robert Jordan",
    "Rifujin na Magonote",
    "Kanehito Yamada",
    "Tsukasa Abe",
)

_AUTHOR_SPLICE_RE = re.compile(
    r"\b(?:" + "|".join(re.escape(n) for n in _AUTHOR_SPLICE_NAMES) + r")\b",
    re.IGNORECASE,
)


def check_author_splice(root: Path, findings: list) -> None:
    """GAP-FRIR-13: flag real-world author name splices, non-canonical TOWN-06 name, and charcoal camp."""
    lanes_dir = root / "docs" / "lanes"
    if not lanes_dir.exists():
        return
    for path in sorted(lanes_dir.glob("*.md")):
        for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1):
            m = _AUTHOR_SPLICE_RE.search(line)
            if m:
                findings.append(finding("L-40", "drift", path, root, f"author-splice token '{m.group(0)}' at line {lineno}"))
            if "Apothecary and Healer Grove Village" in line:
                findings.append(finding("L-40", "drift", path, root, f"non-canonical TOWN-06 display name at line {lineno}"))
            if "charcoal camp" in line.lower():
                findings.append(finding("L-40", "drift", path, root, f"retired 'charcoal camp' splice at line {lineno}"))


_MIDFILE_EOF_RE = re.compile(
    r"(?:^\s*(?:EOF|END OF FILE)\s*$|mid-file\s+EOF\s+sentinel|premature\s+(?:mid-file\s+)?EOF|to\s+EOF\b)",
    re.IGNORECASE,
)

_MONOLITHIC_EVIL_RE = re.compile(
    r"\b(?:monolithic[\s_-]+evil|monolithically\s+evil)\b",
    re.IGNORECASE,
)

_MONOLITHIC_EVIL_GUARDRAIL_CONTEXT_RE = re.compile(
    r"(?:no\s+polity|never|not\s+be|prohibit|anti-monolithic|guardrail|cannot|may\s+not)",
    re.IGNORECASE,
)


def check_l40(root: Path, findings: list) -> None:
    """GAP-FRIR-13 & GAP-FRIR-14: mid-file EOF sentinels, duplicate H2/H3, anti-monolithic-evil, author-splice."""
    lanes_dir = root / "docs" / "lanes"
    if not lanes_dir.exists():
        return
    for path in sorted(lanes_dir.glob("*.md")):
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        total = len(lines)
        seen_headings: dict[str, list[int]] = {}
        in_fence = False
        for lineno, line in enumerate(lines, start=1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            # (a) mid-file EOF / END OF FILE sentinels
            if lineno < total and _MIDFILE_EOF_RE.search(line):
                findings.append(finding("L-40", "drift", path, root, f"mid-file EOF sentinel at line {lineno}"))
            # (b) duplicate H2/H3 headings
            hm = re.match(r"^(#{2,3})\s+(.+?)\s*$", line)
            if hm:
                key = hm.group(2).strip().lower()
                seen_headings.setdefault(key, []).append(lineno)
            # (c) anti-monolithic-evil faction guardrail (ignore technical 'monolithic delta' / 'monolithic cargo carrier')
            if _MONOLITHIC_EVIL_RE.search(line) and not _MONOLITHIC_EVIL_GUARDRAIL_CONTEXT_RE.search(line):
                findings.append(finding("L-40", "drift", path, root, f"monolithic-evil faction framing at line {lineno}"))
        for key, idxs in seen_headings.items():
            if len(idxs) > 1:
                findings.append(finding("L-40", "drift", path, root, f"duplicate H2/H3 heading '{key}' at lines {idxs}"))
    # (d) author-splice helper
    check_author_splice(root, findings)

def check_code_enforcement(
    root: Path,
    findings: list,
    include_fixtures: bool = False,
    unchecked: list[str] | None = None,
    ce01_base: str | None = None,
    ce01_head: str = "HEAD",
    ce01_role: str = "producer",
    ce01_producer_session_id: str | None = None,
    ce01_verifier_session_id: str | None = None,
    ce01_anchor_ref: str | None = None,
    ce01_anchor_valid: bool = False,
    ce01_integrate_only: bool = False,
) -> None:
    """Invoke code-enforcement checks CE-01 (when git range available), CE-02..CE-06, CE-09, and CE-15."""
    from importlib.util import module_from_spec, spec_from_file_location
    mod_path = Path(__file__).resolve().parent / "check_code_enforcement.py"
    spec = spec_from_file_location("check_code_enforcement", mod_path)
    if spec is None or spec.loader is None:
        findings.append(finding("CE-02", "drift", mod_path, root, "check_code_enforcement.py failed to load; fails closed"))
        return
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    for item in mod.check_ce02_lane_sections(root, subsection_blocking=True):
        findings.append(item)
    for item in mod.check_ce03_leaks(root, include_fixtures=include_fixtures):
        findings.append(item)
    for item in mod.check_ce04_banned_separators(root):
        findings.append(item)
    for item in mod.check_ce05_ledger_parity(root):
        findings.append(item)
    for item in mod.check_ce06_producer_verifier_split(root):
        findings.append(item)
    for item in mod.check_ce09_morphology(root, include_fixtures=include_fixtures):
        findings.append(item)
    for item in mod.check_ce15_no_tracked_bytecode(root):
        findings.append(item)
    if (root / ".git").exists():
        resolved_base = ce01_base
        if not resolved_base:
            probe = subprocess.run(
                ["git", "-C", str(root), "rev-parse", "--verify", "HEAD~1"],
                capture_output=True,
                text=True,
                check=False,
            )
            if probe.returncode == 0:
                resolved_base = probe.stdout.strip()
        if resolved_base:
            for item in mod.check_ce01_diff(
                root,
                resolved_base,
                ce01_head,
                role=ce01_role,
                producer_session_id=ce01_producer_session_id,
                verifier_session_id=ce01_verifier_session_id,
                anchor_valid=ce01_anchor_valid,
                anchor_ref=ce01_anchor_ref,
                integrate_only=ce01_integrate_only,
            ):
                findings.append(item)
        elif unchecked is not None:
            unchecked.append("CE-01 (single-commit root; no HEAD~1 and no --ce01-base)")
    elif unchecked is not None:
        unchecked.append("CE-01 (no .git directory)")


def check_subprocesses(
    root: Path,
    findings: list,
    max_orphaned: int = 17,
    max_overridden: int = 8,
) -> None:
    """Run blocking subprocess gates: GATE-GRAPH, GATE-SSOT, GATE-HEADLESS."""
    graph_script = root / "graph" / "validate_graph.py"
    storyline_json = root / "graph" / "storyline.json"
    if graph_script.is_file() and storyline_json.is_file():
        res = subprocess.run(
            [sys.executable, str(graph_script), "--graph", str(storyline_json)],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            msg = (res.stderr or res.stdout).strip().splitlines()
            detail = msg[-1] if msg else f"exit code {res.returncode}"
            findings.append(finding("GATE-GRAPH", "drift", graph_script, root, f"validate_graph failed (rc={res.returncode}): {detail}"))

    ssot_script = root / "sim" / "dormant_thread_ssot.py"
    if ssot_script.is_file():
        res = subprocess.run(
            [sys.executable, str(ssot_script)],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            msg = (res.stderr or res.stdout).strip().splitlines()
            detail = msg[-1] if msg else f"exit code {res.returncode}"
            findings.append(finding("GATE-SSOT", "drift", ssot_script, root, f"dormant_thread_ssot failed (rc={res.returncode}): {detail}"))

    headless_script = root / "tools" / "gate" / "run_all_headless_checks.py"
    if headless_script.is_file():
        res = subprocess.run(
            [sys.executable, str(headless_script)],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            msg = (res.stderr or res.stdout).strip().splitlines()
            detail = msg[-1] if msg else f"exit code {res.returncode}"
            findings.append(finding("GATE-HEADLESS", "drift", headless_script, root, f"run_all_headless_checks failed (rc={res.returncode}): {detail}"))

def run_gate(
    root: Path,
    include_fixtures: bool = False,
    ce01_base: str | None = None,
    ce01_head: str = "HEAD",
    ce01_role: str = "producer",
    ce01_producer_session_id: str | None = None,
    ce01_verifier_session_id: str | None = None,
    ce01_anchor_ref: str | None = None,
    ce01_anchor_valid: bool = False,
    ce01_integrate_only: bool = False,
    max_orphaned: int = 17,
    max_overridden: int = 8,
) -> dict[str, Any]:
    root = root.resolve()
    findings: list[dict[str, Any]] = []
    unchecked: list[str] = []
    check_l08(root, findings)
    check_l09_l10(root, findings, unchecked)
    check_l11(root, findings)
    check_l14(root, findings)
    check_l22(root, findings)
    check_l23(root, findings)
    check_l24(root, findings)
    check_l25(root, findings)
    check_l03s(root, findings, include_fixtures=include_fixtures)
    check_l16s(root, findings, include_fixtures=include_fixtures)
    check_l27(root, findings)
    check_l29(root, findings)
    check_l30(root, findings)
    check_l31(root, findings)
    check_l32(root, findings)
    check_l33(root, findings)
    check_l34(root, findings)
    check_l35(root, findings)
    check_l36(root, findings)
    check_l37(root, findings)
    check_l38(root, findings)
    check_l39(root, findings)
    check_l40(root, findings)
    check_code_enforcement(
        root,
        findings,
        include_fixtures=include_fixtures,
        unchecked=unchecked,
        ce01_base=ce01_base,
        ce01_head=ce01_head,
        ce01_role=ce01_role,
        ce01_producer_session_id=ce01_producer_session_id,
        ce01_verifier_session_id=ce01_verifier_session_id,
        ce01_anchor_ref=ce01_anchor_ref,
        ce01_anchor_valid=ce01_anchor_valid,
        ce01_integrate_only=ce01_integrate_only,
    )
    check_subprocesses(root, findings, max_orphaned=max_orphaned, max_overridden=max_overridden)
    findings.sort(key=lambda f: (f["lint_id"], f["path"], f["message"]))
    return {
        "gate_version": VERSION,
        "root": str(root),
        "findings": findings,
        "blocking_count": sum(1 for f in findings if f["blocking"]),
        "declared_not_implemented": DECLARED_NOT_IMPLEMENTED,
        "declared_unchecked": sorted(set(unchecked)),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Gate runner")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--include-fixtures", action="store_true", help="Include negative fixtures under tests/fixtures in L-03S and L-16S scans")
    parser.add_argument("--ce01-base", default=None, help="Base git ref for CE-01 diff check")
    parser.add_argument("--ce01-head", default="HEAD", help="Head git ref for CE-01 diff check")
    parser.add_argument("--ce01-role", choices=["producer", "verifier"], default="producer", help="Actor role for CE-01 authorized-verifier-closure check")
    parser.add_argument("--ce01-producer-session-id", default=None, help="Producer session ID for CE-01 verifier closure check")
    parser.add_argument("--ce01-verifier-session-id", default=None, help="Verifier session ID for CE-01 verifier closure check")
    parser.add_argument("--ce01-anchor-ref", default=None, help="Anchor path/ref for CE-01 verifier closure check")
    parser.add_argument("--ce01-anchor-valid", action="store_true", help="Mark anchor valid for CE-01 verifier closure check")
    parser.add_argument("--ce01-integrate-only", action="store_true", help="Allow seq-only/no-transition integration delta under CE-01")
    parser.add_argument("--max-orphaned", type=int, default=17, help="Max allowed orphaned instance entries (GATE-INST ratchet)")
    parser.add_argument("--max-overridden", type=int, default=8, help="Max allowed overridden instance entries (GATE-INST ratchet)")
    args = parser.parse_args(argv)
    result = run_gate(
        args.root,
        include_fixtures=args.include_fixtures,
        ce01_base=args.ce01_base,
        ce01_head=args.ce01_head,
        ce01_role=args.ce01_role,
        ce01_producer_session_id=args.ce01_producer_session_id,
        ce01_verifier_session_id=args.ce01_verifier_session_id,
        ce01_anchor_ref=args.ce01_anchor_ref,
        ce01_anchor_valid=args.ce01_anchor_valid,
        ce01_integrate_only=args.ce01_integrate_only,
        max_orphaned=args.max_orphaned,
        max_overridden=args.max_overridden,
    )
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        for item in result["findings"]:
            loc = f":{item['location']}" if item.get("location") else ""
            print(f"{item['lint_id']} {item['finding_class']} {item['path']}{loc}: {item['message']}")
        for item in result["declared_not_implemented"]:
            print(f"{item['lint_id']} declared-not-implemented: {item['reason']}")
        for item in result["declared_unchecked"]:
            print(f"declared-unchecked: {item}")
        print(f"blocking findings: {result['blocking_count']}")
    return 1 if result["blocking_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
