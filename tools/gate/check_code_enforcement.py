#!/usr/bin/env python3
"""Code-enforcement checks CE-01 through CE-09, plus CE-15.

Implements the governance invariants specified in
docs/specs/CODE-ENFORCEMENT-SPEC.md as reusable Python functions and a
standalone CLI adhering to the common exit code contract:
  0: pass (zero blocking findings)
  1: fail (one or more blocking findings printed as <RULE_ID> <path>:<loc> <msg>)
  2: usage or configuration error
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import io
import json
import tokenize
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

LEDGER_PATHS = {"ledger/defects.jsonl", "ledger/STATUS.md"}
GENERATED_SURFACES = {"ledger/STATUS.md"}
PROTECTED_PREFIXES = ("tools/gate/", "ledger/", "sim/", "graph/")
CE04_SCOPE_ROOTS = ("tasks", "docs", "schemas", "tools", "ledger", "assets", "data/slices")
CE04_SCOPE_FILES = ("SPEC.md", "README.md", "AGENTS.md")
BINARY_SUFFIXES = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".ico",
    ".pdf",
    ".zip",
    ".bundle",
    ".tar",
    ".gz",
    ".pyc",
    ".whl",
}

DRIVE_URL_RE = re.compile(
    r"https?://(?:drive|docs)\.google\.com/[^\s\"')\]]+",
    re.IGNORECASE,
)
DRIVE_KEY_ID_RE = re.compile(
    r"""(?:drive_id|folder_id|doc_id|file_id|sheet_id|bundle_id|payload_id|manifest_id)\s*["']?\s*[:=]\s*["']?([A-Za-z0-9_-]{20,})""",
    re.IGNORECASE,
)
BARE_DRIVE_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9_/-])[A-Za-z0-9_-]{28,}(?![A-Za-z0-9_/-])")
BARE_URL_RE = re.compile(r"https?://\S+")
PERSONAL_PATH_RE = re.compile(
    r"(?<![A-Za-z0-9_])(?:/working_dir/|/home/|/Users/)[A-Za-z0-9._/\-]+|"
    r"[A-Za-z]:\\Users\\[A-Za-z0-9._\\\-]+",
)
COMMIT_SHA_40_RE = re.compile(r"\b[0-9a-f]{40}\b")
SHA256_64_RE = re.compile(r"\b[0-9a-fA-F]{64}\b")
VERIFY_CLAIM_RE = re.compile(
    r"\b(verified|present|confirmed|closed|completed|passed)\b",
    re.IGNORECASE,
)
TOP_SECTION_RE = re.compile(r"^##\s+(?:Section\s+)?(\d+)(?:\.(?!\d)|:|\s)")
SUB_SECTION_RE = re.compile(r"^#{2,3}\s+(?:Section\s+)?(\d+\.\d+)(?:\.(?!\d)|:|\s)")
GATE_OR_INV_REF_RE = re.compile(
    r"\b(?:L-\d{2}S?|CE-\d{2}|ADR-\d{3}|GATE-[A-Z0-9-]+|DT-[A-Z0-9-]+)\b"
)
ROLLUP_TAG_RE = re.compile(r"(?:\[rollup\]|\bintegrator[\s_-]+rollup\b)", re.IGNORECASE)
ESCAPED_DASH_RE = re.compile(r"\\u201[34]", re.IGNORECASE)

BUILDER_ROLE_PREFIXES = ("extra_builder_",)
BUILDER_ROLES = {"narrative", "systems", "world_merger", "producer", "builder"}


def make_finding(
    rule_id: str,
    path: str,
    location: str | int,
    message: str,
    blocking: bool = True,
    code: str | None = None,
) -> dict[str, Any]:
    item: dict[str, Any] = {
        "rule_id": rule_id,
        "lint_id": rule_id,
        "finding_class": code or rule_id,
        "path": path,
        "location": str(location),
        "message": message,
        "blocking": blocking,
    }
    return item


def format_finding(item: dict[str, Any]) -> str:
    return f"{item['rule_id']} {item['path']}:{item['location']} {item['message']}"


def _run_git(repo_root: Path, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo_root), *args],
        capture_output=True,
        text=True,
        errors="replace",
        check=False,
    )


def _git_show_text(repo_root: Path, rev: str, rel_path: str) -> str | None:
    res = _run_git(repo_root, ["show", f"{rev}:{rel_path}"])
    if res.returncode != 0:
        return None
    return res.stdout


def _parse_jsonl_text(text: str | None) -> list[dict[str, Any]]:
    if not text:
        return []
    rows: list[dict[str, Any]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        obj = json.loads(stripped)
        if isinstance(obj, dict):
            rows.append(obj)
    return rows


def _row_state(row: dict[str, Any]) -> str:
    return str(row.get("state") or row.get("status") or "")


def _strip_python_comments_and_ws(text: str) -> str:
    try:
        tokens = tokenize.generate_tokens(io.StringIO(text).readline)
        kept = [
            tok.string
            for tok in tokens
            if tok.type not in (tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER)
        ]
        return " ".join(k for k in kept if k.strip())
    except (tokenize.TokenError, IndentationError):
        out_lines: list[str] = []
        for line in text.splitlines():
            code = line.split("#", 1)[0].strip()
            if code:
                out_lines.append(" ".join(code.split()))
        return "\n".join(out_lines)


def _canonicalize_json(obj: Any) -> Any:
    if isinstance(obj, dict):
        cleaned: dict[str, Any] = {}
        for k, v in obj.items():
            kl = str(k).lower()
            if kl in {"_noop", "noop", "_comment"} or kl.startswith("_comment_"):
                continue
            nv = _canonicalize_json(v)
            if nv is None or nv == "" or nv == {} or nv == []:
                continue
            cleaned[k] = nv
        return cleaned
    if isinstance(obj, list):
        items = []
        for item in obj:
            ni = _canonicalize_json(item)
            if ni is None or ni == "" or ni == {} or ni == []:
                continue
            items.append(ni)
        return items
    if isinstance(obj, str):
        return " ".join(obj.split())
    return obj


def _strip_comments_and_ws(text: str, rel_path: str) -> str:
    suffix = Path(rel_path).suffix.lower()
    if suffix == ".py":
        return _strip_python_comments_and_ws(text)
    if suffix in {".md", ".html", ".htm", ".xml"}:
        no_comments = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
        out_lines = [" ".join(line.split()) for line in no_comments.splitlines() if line.strip()]
        return "\n".join(out_lines)
    if suffix == ".json":
        try:
            parsed = json.loads(text)
            return json.dumps(_canonicalize_json(parsed), sort_keys=True, separators=(",", ":"))
        except json.JSONDecodeError:
            pass
    out_lines = [" ".join(line.split()) for line in text.splitlines() if line.strip()]
    return "\n".join(out_lines)


def _has_substantive_delta(
    repo_root: Path, base: str, head: str, rel_path: str
) -> bool:
    before = _git_show_text(repo_root, base, rel_path)
    after = _git_show_text(repo_root, head, rel_path)
    if before is None and after is None:
        return False
    norm_b = _strip_comments_and_ws(before or "", rel_path)
    norm_a = _strip_comments_and_ws(after or "", rel_path)
    return norm_b != norm_a


def _validate_anchor_ref(repo_root: Path, rev: str, anchor_ref: str | None) -> bool:
    if not anchor_ref or ":" not in anchor_ref:
        return False
    rel_file, target = anchor_ref.rsplit(":", 1)
    rel_file = rel_file.strip()
    target = target.strip()
    if not rel_file or not target:
        return False
    text = _git_show_text(repo_root, rev, rel_file)
    if text is None:
        return False
    if target.isdigit():
        lineno = int(target)
        lines = text.splitlines()
        return 1 <= lineno <= len(lines) and bool(lines[lineno - 1].strip())
    return target in text


def _analyze_ledger_delta(
    before_rows: list[dict[str, Any]], after_rows: list[dict[str, Any]]
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], bool]:
    """Return (state_transitions, claim_rewrites, only_seq_allocation)."""
    before_by_id = {str(r.get("id")): r for r in before_rows if r.get("id") is not None}
    after_by_id = {str(r.get("id")): r for r in after_rows if r.get("id") is not None}
    transitions: list[dict[str, Any]] = []
    claim_rewrites: list[dict[str, Any]] = []
    other_changes = False

    for row_id, after in after_by_id.items():
        before = before_by_id.get(row_id)
        if before is None:
            other_changes = True
            continue
        st_b = _row_state(before)
        st_a = _row_state(after)
        if st_b != st_a:
            transitions.append({"id": row_id, "from": st_b, "to": st_a, "row": after})
            other_changes = True
        for field in ("title", "note", "notes", "summary"):
            vb = str(before.get(field) or "")
            va = str(after.get(field) or "")
            if vb != va and VERIFY_CLAIM_RE.search(va) and not VERIFY_CLAIM_RE.search(vb):
                claim_rewrites.append({"id": row_id, "field": field, "before": vb, "after": va})
                other_changes = True
        ignored = {"seq", "integration_state"}
        b_core = {k: v for k, v in before.items() if k not in ignored}
        a_core = {k: v for k, v in after.items() if k not in ignored}
        if b_core != a_core:
            other_changes = True

    if len(before_by_id) != len(after_by_id):
        other_changes = True

    only_seq_alloc = (not transitions) and (not claim_rewrites) and (not other_changes)
    return transitions, claim_rewrites, only_seq_alloc


def _is_authorized_verifier_closure(
    repo_root: Path,
    head: str,
    role: str | None,
    producer_session_id: str | None,
    verifier_session_id: str | None,
    anchor_ref: str | None,
    transitions: list[dict[str, Any]],
) -> bool:
    if role != "verifier":
        return False
    if not producer_session_id or not verifier_session_id:
        return False
    if producer_session_id == verifier_session_id:
        return False
    if not transitions or not all(t["to"] == "closed" for t in transitions):
        return False
    if anchor_ref is not None:
        return _validate_anchor_ref(repo_root, head, anchor_ref)
    for tr in transitions:
        row = tr.get("row") or {}
        row_anchor = row.get("anchor") or row.get("verified_anchor") or row.get("evidence_anchor")
        if not _validate_anchor_ref(repo_root, head, str(row_anchor) if row_anchor else None):
            return False
    return True


def _check_ce01_single_range(
    repo_root: Path,
    base: str,
    head: str,
    *,
    role: str = "producer",
    producer_session_id: str | None = None,
    verifier_session_id: str | None = None,
    anchor_valid: bool = False,
    anchor_ref: str | None = None,
    integrate_only: bool = False,
    label: str | None = None,
) -> list[dict[str, Any]]:
    diff_res = _run_git(repo_root, ["diff", "--name-only", f"{base}..{head}"])
    if diff_res.returncode != 0:
        raise RuntimeError(f"git diff failed for {base}..{head}: {diff_res.stderr.strip()}")
    changed = [p.strip() for p in diff_res.stdout.splitlines() if p.strip()]
    if not changed:
        return []

    non_ledger = [p for p in changed if p not in LEDGER_PATHS]
    substantive_non_ledger = [
        p for p in non_ledger if _has_substantive_delta(repo_root, base, head, p)
    ]

    if "ledger/defects.jsonl" not in changed:
        return []

    before_rows = _parse_jsonl_text(_git_show_text(repo_root, base, "ledger/defects.jsonl"))
    after_rows = _parse_jsonl_text(_git_show_text(repo_root, head, "ledger/defects.jsonl"))
    transitions, claim_rewrites, only_seq_alloc = _analyze_ledger_delta(before_rows, after_rows)

    if not transitions and not claim_rewrites:
        if integrate_only or only_seq_alloc:
            return []
        return []

    if _is_authorized_verifier_closure(
        repo_root, head, role, producer_session_id, verifier_session_id, anchor_ref, transitions
    ):
        return []

    total_changed_chars = 0
    combined_diff_text_parts: list[str] = []
    for p in substantive_non_ledger:
        before_txt = _git_show_text(repo_root, base, p) or ""
        after_txt = _git_show_text(repo_root, head, p) or ""
        norm_b = _strip_comments_and_ws(before_txt, p)
        norm_a = _strip_comments_and_ws(after_txt, p)
        matcher = difflib.SequenceMatcher(None, norm_b, norm_a)
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == "equal":
                continue
            seg_b = "".join(norm_b[i1:i2].split())
            seg_a = "".join(norm_a[j1:j2].split())
            total_changed_chars += max(len(seg_b), len(seg_a))
            combined_diff_text_parts.append(norm_a[j1:j2])
    combined_diff_text = "\n".join(combined_diff_text_parts)

    def _row_matches_non_ledger(tr: dict[str, Any]) -> bool:
        row = tr.get("row") or {}
        declared_paths: list[str] = []
        for k in ("path", "target_path", "evidence_path", "anchor", "verified_anchor", "evidence_anchor"):
            val = row.get(k)
            if isinstance(val, str) and val.strip():
                p_part = val.strip().split(":", 1)[0].strip()
                if "/" in p_part or "." in p_part:
                    declared_paths.append(p_part)
        files_val = row.get("files")
        if isinstance(files_val, list):
            for fv in files_val:
                if isinstance(fv, str) and fv.strip():
                    declared_paths.append(fv.strip())
        if not declared_paths:
            return True
        tid = str(tr.get("id") or "")
        for dp in declared_paths:
            for ch_p in substantive_non_ledger:
                if ch_p == dp or ch_p.endswith("/" + dp) or dp.endswith("/" + ch_p) or ch_p.startswith(dp.rstrip("/") + "/"):
                    return True
        if tid and tid in combined_diff_text:
            return True
        return False

    if substantive_non_ledger and total_changed_chars >= 20:
        if all(_row_matches_non_ledger(tr) for tr in transitions):
            return []

    findings: list[dict[str, Any]] = []
    suffix = f" ({label})" if label else ""
    if non_ledger and not substantive_non_ledger:
        reason = "non-ledger delta is whitespace/comment-only"
    elif substantive_non_ledger and total_changed_chars < 20:
        reason = f"non-ledger delta too small ({total_changed_chars} changed non-ws chars < 20)"
    elif substantive_non_ledger:
        reason = "non-ledger delta does not match transitioned row referenced path or ticket ID"
    else:
        reason = "no non-ledger content delta"
    for tr in transitions:
        findings.append(
            make_finding(
                "CE-01",
                "ledger/defects.jsonl",
                tr["id"],
                f"ledger-only state transition {tr['from']} -> {tr['to']} with {reason}{suffix}",
                code="NO_LEDGER_ONLY_SELF_VERIFICATION",
            )
        )
    for rw in claim_rewrites:
        findings.append(
            make_finding(
                "CE-01",
                "ledger/defects.jsonl",
                rw["id"],
                f"ledger-only {rw['field']} rewrite claiming verification/presence with {reason}{suffix}",
                code="NO_LEDGER_ONLY_SELF_VERIFICATION",
            )
        )
    return findings


def check_ce01_diff(
    repo_root: Path,
    base: str,
    head: str,
    *,
    role: str = "producer",
    producer_session_id: str | None = None,
    verifier_session_id: str | None = None,
    anchor_valid: bool = False,
    anchor_ref: str | None = None,
    integrate_only: bool = False,
) -> list[dict[str, Any]]:
    """CE-01: Reject ledger-only self-verification across net diff and each commit."""
    repo_root = Path(repo_root).resolve()
    findings = _check_ce01_single_range(
        repo_root,
        base,
        head,
        role=role,
        producer_session_id=producer_session_id,
        verifier_session_id=verifier_session_id,
        anchor_valid=anchor_valid,
        anchor_ref=anchor_ref,
        integrate_only=integrate_only,
        label=f"net {base[:7]}..{head[:7]}",
    )
    rev_res = _run_git(repo_root, ["rev-list", "--reverse", f"{base}..{head}"])
    if rev_res.returncode == 0:
        commits = [c.strip() for c in rev_res.stdout.splitlines() if c.strip()]
        if len(commits) > 1:
            seen_keys = {(f["location"], f["message"].split(" (net ")[0]) for f in findings}
            for commit in commits:
                parent_res = _run_git(repo_root, ["rev-parse", f"{commit}^"])
                if parent_res.returncode != 0:
                    continue
                parent = parent_res.stdout.strip()
                sub_findings = _check_ce01_single_range(
                    repo_root,
                    parent,
                    commit,
                    role=role,
                    producer_session_id=producer_session_id,
                    verifier_session_id=verifier_session_id,
                    anchor_valid=anchor_valid,
                    anchor_ref=anchor_ref,
                    integrate_only=integrate_only,
                    label=f"commit {commit[:7]}",
                )
                for sf in sub_findings:
                    key = (sf["location"], sf["message"].split(" (commit ")[0])
                    if key not in seen_keys:
                        findings.append(sf)
                        seen_keys.add(key)
    return findings


def check_ce02_lane_sections(
    root: Path,
    *,
    subsection_blocking: bool = True,
) -> list[dict[str, Any]]:
    """CE-02: Detect duplicate top-level and subsection numbers in docs/lanes/LANE-*.md."""
    root = Path(root).resolve()
    lanes_dir = root / "docs" / "lanes"
    if not lanes_dir.exists():
        return []
    findings: list[dict[str, Any]] = []
    for path in sorted(lanes_dir.glob("LANE-*.md")):
        rel = str(path.relative_to(root))
        seen_top: dict[int, int] = {}
        seen_sub: dict[str, int] = {}
        in_fence = False
        for lineno, line in enumerate(
            path.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1
        ):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            ms = SUB_SECTION_RE.match(line)
            if ms:
                sub_key = ms.group(1)
                if sub_key in seen_sub:
                    findings.append(
                        make_finding(
                            "CE-02",
                            rel,
                            lineno,
                            f"duplicate subsection {sub_key} (first declared at line {seen_sub[sub_key]})",
                            blocking=subsection_blocking,
                        )
                    )
                else:
                    seen_sub[sub_key] = lineno
                continue
            mt = TOP_SECTION_RE.match(line)
            if mt:
                sec_num = int(mt.group(1))
                if sec_num in seen_top:
                    findings.append(
                        make_finding(
                            "CE-02",
                            rel,
                            lineno,
                            f"duplicate top-level section {sec_num} (first declared at line {seen_top[sec_num]})",
                            blocking=True,
                        )
                    )
                else:
                    seen_top[sec_num] = lineno
    return findings


def _iter_ce03_files(root: Path, include_fixtures: bool = False) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if ".git" in rel.parts:
            continue
        if rel.parts and rel.parts[0] == "archive":
            continue
        if not include_fixtures and rel.parts[:2] == ("tests", "fixtures"):
            continue
        if path.suffix.lower() in BINARY_SUFFIXES:
            continue
        files.append(path)
    return files


def check_ce03_leaks(
    root: Path,
    *,
    include_fixtures: bool = False,
) -> list[dict[str, Any]]:
    """CE-03: Guard against Drive URLs/IDs, personal paths, and hardcoded task commit SHAs."""
    root = Path(root).resolve()
    findings: list[dict[str, Any]] = []
    for path in _iter_ce03_files(root, include_fixtures=include_fixtures):
        rel = path.relative_to(root)
        rel_str = str(rel)
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        is_task_contract = (
            bool(rel.parts)
            and rel.parts[0] == "tasks"
            and rel.name in {"TASK.md", "SHARED-CONTRACT.md"}
        )
        for lineno, line in enumerate(text.splitlines(), start=1):
            reported_tokens: set[str] = set()
            if DRIVE_URL_RE.search(line):
                findings.append(
                    make_finding(
                        "CE-03",
                        rel_str,
                        lineno,
                        "external hosted drive/document URL detected",
                    )
                )
            for m in DRIVE_KEY_ID_RE.finditer(line):
                token = m.group(1)
                if SHA256_64_RE.fullmatch(token):
                    continue
                reported_tokens.add(token)
                findings.append(
                    make_finding(
                        "CE-03",
                        rel_str,
                        lineno,
                        f"drive/folder/doc ID key reference detected: {token}",
                    )
                )
            no_url_line = BARE_URL_RE.sub("", line)
            for token in BARE_DRIVE_TOKEN_RE.findall(no_url_line):
                if token in reported_tokens:
                    continue
                if SHA256_64_RE.fullmatch(token) or COMMIT_SHA_40_RE.fullmatch(token):
                    continue
                segs = [s for s in re.split(r"[-_]+", token) if s]
                has_mixed_seg = any(
                    any(c.isupper() for c in s) and any(c.islower() for c in s)
                    for s in segs
                )
                if (
                    has_mixed_seg
                    and sum(c.isdigit() for c in token) >= 2
                    and ("-" in token or "_" in token)
                ):
                    findings.append(
                        make_finding(
                            "CE-03",
                            rel_str,
                            lineno,
                            f"bare Drive-ID-shaped token detected: {token}",
                        )
                    )
            if PERSONAL_PATH_RE.search(line):
                findings.append(
                    make_finding(
                        "CE-03",
                        rel_str,
                        lineno,
                        "personal or sandbox absolute path prefix detected",
                    )
                )
            if is_task_contract:
                masked_line = SHA256_64_RE.sub(" " * 64, line)
                for m in COMMIT_SHA_40_RE.finditer(masked_line):
                    sha = m.group(0)
                    findings.append(
                        make_finding(
                            "CE-03",
                            rel_str,
                            lineno,
                            f"hardcoded 40-char commit SHA in task file: {sha[:7]}",
                        )
                    )
    return findings


def check_ce04_banned_separators(root: Path) -> list[dict[str, Any]]:
    """CE-04: Reject U+2013 and U+2014 in scoped UTF-8 text files."""
    root = Path(root).resolve()
    candidates: list[Path] = []
    for rel_name in CE04_SCOPE_FILES:
        p = root / rel_name
        if p.is_file():
            candidates.append(p)
    for rel_dir in CE04_SCOPE_ROOTS:
        d = root / rel_dir
        if d.exists():
            for p in sorted(d.rglob("*")):
                if not p.is_file():
                    continue
                rel = p.relative_to(root)
                if ".git" in rel.parts or "archive" in rel.parts:
                    continue
                if p.suffix.lower() in BINARY_SUFFIXES:
                    continue
                candidates.append(p)

    findings: list[dict[str, Any]] = []
    for path in sorted(set(candidates)):
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        rel_str = str(path.relative_to(root))
        is_json_data = path.suffix.lower() in {".json", ".jsonl"}
        for lineno, line in enumerate(text.splitlines(), start=1):
            for col, ch in enumerate(line, start=1):
                code = ord(ch)
                if code in (0x2013, 0x2014):
                    cp_label = f"U+{code:04X}"
                    findings.append(
                        make_finding(
                            "CE-04",
                            rel_str,
                            f"{lineno}:{col}",
                            f"banned separator {cp_label} at line {lineno}, column {col}",
                        )
                    )
            if is_json_data:
                for m in ESCAPED_DASH_RE.finditer(line):
                    col = m.start() + 1
                    tok = m.group(0)
                    cp_label = "U+" + tok[2:].upper()
                    findings.append(
                        make_finding(
                            "CE-04",
                            rel_str,
                            f"{lineno}:{col}",
                            f"banned escaped separator {tok} ({cp_label}) at line {lineno}, column {col}",
                        )
                    )
    return findings


def _load_ledger_enums(root: Path) -> set[str]:
    enums_path = root / "tools" / "gate" / "data" / "ledger-enums.json"
    if not enums_path.exists():
        raise FileNotFoundError(f"missing enum config: {enums_path}")
    data = json.loads(enums_path.read_text(encoding="utf-8"))
    states = data.get("states")
    if not isinstance(states, list) or not states:
        raise ValueError(f"invalid states list in {enums_path}")
    return {str(s) for s in states}


def _expected_status_md(rows: list[dict[str, Any]], fp: str) -> str:
    by_state: Counter[str] = Counter()
    by_finding_class: Counter[str] = Counter()
    for row in rows:
        state_val = row.get("state") or row.get("status") or "unknown"
        by_state[str(state_val)] += 1
        fclass = row.get("finding_class") or row.get("type")
        if fclass:
            by_finding_class[str(fclass)] += 1
    lines = [
        "# Ledger status",
        "",
        "Generated by ledger/ledger.py from ledger/defects.jsonl. Do not edit by hand.",
        "",
        f"Configuration fingerprint: {fp}",
        "",
        f"Total rows: {len(rows)}",
        "",
        "## By state",
        "",
    ]
    if by_state:
        lines.extend(f"- {key}: {value}" for key, value in sorted(by_state.items()))
    else:
        lines.append("- none")
    lines.extend(["", "## By finding class", ""])
    if by_finding_class:
        lines.extend(
            f"- {key}: {value}" for key, value in sorted(by_finding_class.items())
        )
    else:
        lines.append("- none")
    lines.append("")
    return "\n".join(lines)


def validate_ledger_transition(
    new_state: str,
    allowed_states: set[str],
    actor_role: str = "producer",
) -> list[dict[str, Any]]:
    """CE-05 transition guard: enum validity and builder cannot close directly."""
    findings: list[dict[str, Any]] = []
    if new_state not in allowed_states:
        findings.append(
            make_finding(
                "CE-05",
                "ledger/defects.jsonl",
                new_state,
                f"state {new_state!r} is outside canonical enum",
            )
        )
    is_builder = actor_role in BUILDER_ROLES or any(
        actor_role.startswith(pfx) for pfx in BUILDER_ROLE_PREFIXES
    )
    if new_state == "closed" and is_builder:
        findings.append(
            make_finding(
                "CE-05",
                "ledger/defects.jsonl",
                new_state,
                f"role {actor_role!r} cannot transition row directly to 'closed'",
            )
        )
    return findings


def check_ce05_ledger_parity(root: Path) -> list[dict[str, Any]]:
    """CE-05: Validate ledger enum values, required fields, and STATUS.md parity."""
    root = Path(root).resolve()
    findings: list[dict[str, Any]] = []
    enums_path = root / "tools" / "gate" / "data" / "ledger-enums.json"
    ledger_path = root / "ledger" / "defects.jsonl"
    status_path = root / "ledger" / "STATUS.md"

    if not enums_path.exists():
        return findings
    if not ledger_path.exists():
        return findings

    allowed_states = _load_ledger_enums(root)
    raw_bytes = ledger_path.read_bytes()
    fp = hashlib.sha256(raw_bytes).hexdigest()
    rows: list[dict[str, Any]] = []
    for lineno, line in enumerate(raw_bytes.decode("utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            findings.append(
                make_finding("CE-05", "ledger/defects.jsonl", lineno, f"invalid JSON: {exc}")
            )
            continue
        if not isinstance(row, dict):
            findings.append(
                make_finding("CE-05", "ledger/defects.jsonl", lineno, "row is not a JSON object")
            )
            continue
        rows.append(row)
        row_id = row.get("id")
        row_state = row.get("state") or row.get("status")
        row_title = row.get("title")
        loc = str(row_id or lineno)
        for req_name, req_val in (("id", row_id), ("state", row_state), ("title", row_title)):
            if not req_val:
                findings.append(
                    make_finding(
                        "CE-05",
                        "ledger/defects.jsonl",
                        loc,
                        f"missing required field {req_name!r}",
                    )
                )
        if row_state and str(row_state) not in allowed_states:
            findings.append(
                make_finding(
                    "CE-05",
                    "ledger/defects.jsonl",
                    loc,
                    f"unknown state enum {row_state!r}",
                )
            )

    if status_path.exists():
        actual_status = status_path.read_text(encoding="utf-8")
        expected_status = _expected_status_md(rows, fp)
        if actual_status != expected_status:
            findings.append(
                make_finding(
                    "CE-05",
                    "ledger/STATUS.md",
                    1,
                    f"STATUS.md tallies or fingerprint do not match defects.jsonl (expected fingerprint {fp})",
                )
            )
    return findings


def load_ce06_allowlist(root: Path) -> set[str]:
    allowlist_path = root / "tools" / "gate" / "data" / "ce06-legacy-closed-allowlist.json"
    if not allowlist_path.exists():
        return set()
    data = json.loads(allowlist_path.read_text(encoding="utf-8"))
    ids = data.get("grandfathered_ids", [])
    return {str(i) for i in ids}


def validate_closure_actor(
    row_id: str,
    producer_session_id: str | None,
    verifier_session_id: str | None,
    closing_role: str | None,
) -> list[dict[str, Any]]:
    """CE-06 closure guard for implemented_unverified -> closed transitions."""
    findings: list[dict[str, Any]] = []
    if closing_role != "verifier":
        findings.append(
            make_finding(
                "CE-06",
                "ledger/defects.jsonl",
                row_id,
                f"closing role must be 'verifier', got {closing_role!r}",
            )
        )
    if not producer_session_id:
        findings.append(
            make_finding(
                "CE-06",
                "ledger/defects.jsonl",
                row_id,
                "missing producer_session_id on closure",
            )
        )
    if not verifier_session_id:
        findings.append(
            make_finding(
                "CE-06",
                "ledger/defects.jsonl",
                row_id,
                "missing verifier_session_id on closure",
            )
        )
    if producer_session_id and verifier_session_id and producer_session_id == verifier_session_id:
        findings.append(
            make_finding(
                "CE-06",
                "ledger/defects.jsonl",
                row_id,
                f"producer_session_id equals verifier_session_id ({producer_session_id})",
            )
        )
    return findings


def check_ce06_producer_verifier_split(
    root: Path,
    grandfather_ids: set[str] | None = None,
) -> list[dict[str, Any]]:
    """CE-06: Verify all non-grandfathered closed rows have distinct producer/verifier IDs and role."""
    root = Path(root).resolve()
    ledger_path = root / "ledger" / "defects.jsonl"
    if not ledger_path.exists():
        return []
    exempt = grandfather_ids if grandfather_ids is not None else load_ce06_allowlist(root)
    findings: list[dict[str, Any]] = []
    for lineno, line in enumerate(ledger_path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        row = json.loads(line)
        if not isinstance(row, dict):
            continue
        if _row_state(row) != "closed":
            continue
        row_id = str(row.get("id") or f"line-{lineno}")
        if row_id in exempt:
            continue
        findings.extend(
            validate_closure_actor(
                row_id=row_id,
                producer_session_id=row.get("producer_session_id"),
                verifier_session_id=row.get("verifier_session_id"),
                closing_role=row.get("closed_by_role") or row.get("verifier_role"),
            )
        )
    return findings


def _parse_utc(ts: str) -> datetime:
    normalized = ts.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"
    dt = datetime.fromisoformat(normalized)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def check_ce07_bundle_intake(
    repo_root: Path,
    metadata: dict[str, Any],
    *,
    active_tip: str = "HEAD",
    now_utc: datetime | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """CE-07: Check bundle age, commit lag, ancestry, clock skew, and declared_areas.

    Returns (blocking_findings, warnings).
    """
    repo_root = Path(repo_root).resolve()
    findings: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    now = (now_utc or datetime.now(timezone.utc)).astimezone(timezone.utc)

    base_commit = metadata.get("base_commit")
    head_commit = metadata.get("head_commit")
    created_raw = metadata.get("created_at_utc")
    declared_areas = metadata.get("declared_areas")

    if not base_commit or not head_commit or not created_raw:
        raise ValueError("metadata requires base_commit, head_commit, and created_at_utc")

    created_dt = _parse_utc(str(created_raw))
    if created_dt > now + timedelta(minutes=10):
        findings.append(
            make_finding(
                "CE-07",
                "bundle_metadata",
                "created_at_utc",
                f"created_at_utc {created_raw} is more than 10 minutes in the future",
                code="CLOCK_SKEW",
            )
        )
    else:
        age = now - created_dt
        if age > timedelta(days=7):
            findings.append(
                make_finding(
                    "CE-07",
                    "bundle_metadata",
                    "created_at_utc",
                    f"bundle age {age.total_seconds() / 86400:.2f} days exceeds 7 day limit",
                    code="STALE_BASE",
                )
            )
        elif age > timedelta(hours=48):
            warnings.append(
                make_finding(
                    "CE-07",
                    "bundle_metadata",
                    "created_at_utc",
                    f"bundle age {age.total_seconds() / 3600:.1f} hours exceeds 48h soft threshold",
                    blocking=False,
                    code="STALE_BASE_WARN",
                )
            )

    anc = _run_git(repo_root, ["merge-base", "--is-ancestor", str(base_commit), active_tip])
    if anc.returncode != 0:
        findings.append(
            make_finding(
                "CE-07",
                "bundle_metadata",
                str(base_commit),
                f"base_commit {base_commit} is not an ancestor of {active_tip}",
                code="STALE_BASE",
            )
        )
    else:
        cnt = _run_git(repo_root, ["rev-list", "--count", f"{base_commit}..{active_tip}"])
        if cnt.returncode == 0:
            lag = int(cnt.stdout.strip() or "0")
            if lag > 50:
                findings.append(
                    make_finding(
                        "CE-07",
                        "bundle_metadata",
                        str(base_commit),
                        f"base_commit is {lag} commits behind {active_tip} (limit 50)",
                        code="STALE_BASE",
                    )
                )
            elif lag > 20:
                warnings.append(
                    make_finding(
                        "CE-07",
                        "bundle_metadata",
                        str(base_commit),
                        f"base_commit is {lag} commits behind {active_tip} (soft threshold 20)",
                        blocking=False,
                        code="STALE_BASE_WARN",
                    )
                )

    if declared_areas is None:
        findings.append(
            make_finding(
                "CE-07",
                "bundle_metadata",
                "declared_areas",
                "declared_areas is missing from bundle metadata",
                code="METADATA_MISMATCH",
            )
        )
    else:
        diff_res = _run_git(
            repo_root, ["diff", "--name-only", f"{base_commit}..{head_commit}"]
        )
        if diff_res.returncode == 0:
            touched = [p.strip() for p in diff_res.stdout.splitlines() if p.strip()]
            declared_set = {str(a).strip() for a in declared_areas}
            for path_str in touched:
                if any(path_str.startswith(pfx) for pfx in PROTECTED_PREFIXES):
                    covered = any(
                        path_str == d or path_str.startswith(d.rstrip("/") + "/")
                        for d in declared_set
                    )
                    if not covered:
                        findings.append(
                            make_finding(
                                "CE-07",
                                path_str,
                                "declared_areas",
                                f"protected path {path_str} touched in diff but omitted from declared_areas",
                                code="METADATA_MISMATCH",
                            )
                        )
    return findings, warnings


def _is_generated_surface(rel_path: str) -> bool:
    if rel_path in GENERATED_SURFACES:
        return True
    if rel_path.startswith("docs/instances/") and rel_path.endswith(".extensions.md"):
        return True
    return False


def check_ce08_one_ticket_per_builder(
    repo_root: Path,
    base: str,
    head: str,
    *,
    is_rollup: bool = False,
    cooldown_exception_reason: str | None = None,
) -> list[dict[str, Any]]:
    """CE-08: Enforce one-ticket-per-builder and cooldown justification checks."""
    repo_root = Path(repo_root).resolve()
    findings: list[dict[str, Any]] = []

    msg_res = _run_git(repo_root, ["log", "-1", "--format=%B", head])
    commit_msg = msg_res.stdout if msg_res.returncode == 0 else ""
    rollup_tagged = is_rollup or bool(ROLLUP_TAG_RE.search(commit_msg))

    if not rollup_tagged:
        before_rows = _parse_jsonl_text(
            _git_show_text(repo_root, base, "ledger/defects.jsonl")
        )
        after_rows = _parse_jsonl_text(
            _git_show_text(repo_root, head, "ledger/defects.jsonl")
        )
        transitions, _, _ = _analyze_ledger_delta(before_rows, after_rows)
        builder_flips = [
            t
            for t in transitions
            if t["from"] in {"todo", "open"} and t["to"] == "implemented_unverified"
        ]
        if len(builder_flips) > 1:
            ids = ", ".join(t["id"] for t in builder_flips)
            findings.append(
                make_finding(
                    "CE-08",
                    "ledger/defects.jsonl",
                    ids,
                    f"single builder commit transitions {len(builder_flips)} tickets ({ids}) from todo/open to implemented_unverified without rollup tag",
                )
            )

    justification = f"{cooldown_exception_reason or ''}\n{commit_msg}"
    if not rollup_tagged and not GATE_OR_INV_REF_RE.search(justification):
        diff_res = _run_git(repo_root, ["diff", "--name-only", f"{base}..{head}"])
        touched = [
            p.strip()
            for p in diff_res.stdout.splitlines()
            if p.strip() and not _is_generated_surface(p.strip())
        ]
        recent_res = _run_git(repo_root, ["log", "-3", "--name-only", "--format=", base])
        recent_files = {
            p.strip() for p in recent_res.stdout.splitlines() if p.strip()
        }
        for path_str in touched:
            if path_str in recent_files:
                findings.append(
                    make_finding(
                        "CE-08",
                        path_str,
                        "cooldown",
                        f"re-edit of {path_str} modified in last 3 commits lacks failing gate or invariant ID reference",
                    )
                )
    return findings


CE09_SUFFIXES = {".md", ".json", ".jsonl", ".py"}
CE09_TIER0_RE = re.compile(r"TIER\\?_0\\?_SPOT\\?_PRIME", re.IGNORECASE)
CE09_BANNED_PATTERNS = [
    ("SPOT_CLASS", re.compile(r"\bSpot[- ]class\b", re.IGNORECASE)),
    ("QUADRUPED", re.compile(r"\bquadruped(?:al)?\b", re.IGNORECASE)),
    ("FOUR_LEG", re.compile(r"\b4[- ]leg(?:ged)?\b", re.IGNORECASE)),
    ("THREE_LEG", re.compile(r"\b3[- ]leg(?:ged)?\b", re.IGNORECASE)),
    ("FORE_LEG", re.compile(r"\bfore[- ]legs?\b", re.IGNORECASE)),
    ("REAR_LEG", re.compile(r"\brear[- ]legs?\b", re.IGNORECASE)),
]
CE09_TIER0_EXEMPT_MARKERS = (
    "superseded",
    "supersedes",
    "supersession",
    "retired",
    "banned",
    "deprecated",
    "negative test",
    "negative example",
    "negative-example",
    "scope of supersession",
)
CE09_NEGATIVE_MARKERS = (
    "superseded_term",
    "superseded-term",
    "superseded",
    "supersedes",
    "supersession",
    "retired",
    "banned",
    "deprecated",
    "adr-002",
    "negative test",
    "negative example",
    "negative-example",
    "never prime body",
    "never the prime body",
    "never as the prime body",
    "never the player",
    "violates",
    "violation",
    "convicts",
    "convicted",
    "regression",
    "override",
    "intentional fixture",
    "l-03s",
    "gm_p6_quadruped",
    "d7 content cure",
    "d7 prime body",
    "f12 founding",
    "merge-04",
    "intake-15-2",
    "active400-01",
    "gap-frir-11",
    "ce-09",
    "quadruped banned",
    "flags standalone",
    "drift_lane_fixture",
)
CE09_AUX_MARKERS = (
    "auxiliary",
    "haul-bot",
    "mule",
    "companion",
    "scout bot",
    "drone",
    "unitree",
    "b2-class",
    "anymal",
    "ex-proof",
    "heavy quadruped",
    "utility quadruped",
    "mana-grazing",
    "territorial quadruped",
    "ecological niche",
    "fauna",
    "wheeled/quadruped",
    "rover/quadruped",
    "salvaged",
    "cannibaliz",
    "downed predecessor",
    "motionless quadruped",
    "predecessor heavy quadruped",
    "skycrane",
    "mod-02",
    "mod-03",
)
CE09_SELF_FILES = {
    Path("tools/gate/check_code_enforcement.py"),
    Path("tools/gate/check.py"),
    Path("sim/dt_sim_validator.py"),
    Path("tests/test_code_enforcement.py"),
}


def _validate_protagonist_morphology(root: Path) -> list[dict[str, Any]]:
    """Fail-closed validation of assets/protagonist.json against data/schemas/protagonist.schema.json."""
    findings: list[dict[str, Any]] = []
    prot_path = root / "assets" / "protagonist.json"
    schema_path = root / "data" / "schemas" / "protagonist.schema.json"
    if not prot_path.is_file():
        return [
            make_finding(
                "CE-09",
                "assets/protagonist.json",
                1,
                "missing assets/protagonist.json (required for ADR-002 morphology check)",
            )
        ]
    if not schema_path.is_file():
        return [
            make_finding(
                "CE-09",
                "data/schemas/protagonist.schema.json",
                1,
                "missing data/schemas/protagonist.schema.json (required for ADR-002 morphology check)",
            )
        ]
    try:
        data = json.loads(prot_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [
            make_finding(
                "CE-09",
                "assets/protagonist.json",
                1,
                f"invalid JSON in assets/protagonist.json: {exc}",
            )
        ]
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [
            make_finding(
                "CE-09",
                "data/schemas/protagonist.schema.json",
                1,
                f"invalid JSON in data/schemas/protagonist.schema.json: {exc}",
            )
        ]

    try:
        from jsonschema import Draft202012Validator
    except ImportError:
        return [
            make_finding(
                "CE-09",
                "data/schemas/protagonist.schema.json",
                1,
                "jsonschema library unavailable; failing closed",
            )
        ]

    validator = Draft202012Validator(schema)
    for err in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
        loc = "/".join(str(p) for p in err.path) or "root"
        findings.append(
            make_finding(
                "CE-09",
                "assets/protagonist.json",
                loc,
                f"protagonist schema violation: {err.message}",
            )
        )

    if isinstance(data, dict):
        if data.get("form_factor") != "bipedal humanoid":
            findings.append(
                make_finding(
                    "CE-09",
                    "assets/protagonist.json",
                    "form_factor",
                    f"expected form_factor 'bipedal humanoid', got {data.get('form_factor')!r}",
                )
            )
        dims = data.get("dimensions")
        if not isinstance(dims, dict):
            findings.append(
                make_finding(
                    "CE-09",
                    "assets/protagonist.json",
                    "dimensions",
                    "missing or non-object dimensions block",
                )
            )
        else:
            arms = dims.get("articulated_arms")
            dof = dims.get("degrees_of_freedom_per_arm")
            if type(arms) is not int or arms != 2:
                findings.append(
                    make_finding(
                        "CE-09",
                        "assets/protagonist.json",
                        "dimensions/articulated_arms",
                        f"expected integer articulated_arms == 2, got {arms!r}",
                    )
                )
            if type(dof) is not int or dof != 6:
                findings.append(
                    make_finding(
                        "CE-09",
                        "assets/protagonist.json",
                        "dimensions/degrees_of_freedom_per_arm",
                        f"expected integer degrees_of_freedom_per_arm == 6, got {dof!r}",
                    )
                )
        arm_slots = data.get("arm_slots")
        if not isinstance(arm_slots, dict):
            findings.append(
                make_finding(
                    "CE-09",
                    "assets/protagonist.json",
                    "arm_slots",
                    "missing or non-object arm_slots block",
                )
            )
        else:
            for key in ("slot_left", "slot_right"):
                if not isinstance(arm_slots.get(key), str):
                    findings.append(
                        make_finding(
                            "CE-09",
                            "assets/protagonist.json",
                            f"arm_slots/{key}",
                            f"missing or non-string arm_slots.{key}",
                        )
                    )
            handedness = arm_slots.get("handedness")
            if handedness not in {"1H", "2H", "MOUNTED"}:
                findings.append(
                    make_finding(
                        "CE-09",
                        "assets/protagonist.json",
                        "arm_slots/handedness",
                        f"invalid arm_slots.handedness {handedness!r}; expected one of 1H | 2H | MOUNTED",
                    )
                )
    return findings


def check_ce09_morphology(
    root: Path,
    *,
    include_fixtures: bool = False,
) -> list[dict[str, Any]]:
    """CE-09: Block Prime Body quadruped/Spot-class morphology drift and validate protagonist schema."""
    root = Path(root).resolve()
    findings: list[dict[str, Any]] = []

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if ".git" in rel.parts:
            continue
        if rel.parts and rel.parts[0] == "archive":
            continue
        if rel.parts[:2] == ("ledger", "verification"):
            # Dated evidence records quote the findings they verify,
            # banned terms included; evidence class, not authored surface.
            continue
        if not include_fixtures and rel.parts[:2] == ("tests", "fixtures"):
            continue
        if path.suffix.lower() not in CE09_SUFFIXES:
            continue
        if rel in CE09_SELF_FILES:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel_str = str(rel)
        for lineno, line in enumerate(text.splitlines(), start=1):
            low = line.lower()
            if CE09_TIER0_RE.search(line):
                if not any(m in low for m in CE09_TIER0_EXEMPT_MARKERS):
                    findings.append(
                        make_finding(
                            "CE-09",
                            rel_str,
                            lineno,
                            "banned token TIER_0_SPOT_PRIME outside deprecation/ADR-002 context (use TIER_0_PRIME_HUMANOID)",
                            code="ADR002_PRIME_BODY_QUADRUPED",
                        )
                    )
            has_neg = any(m in low for m in CE09_NEGATIVE_MARKERS)
            has_aux = any(m in low for m in CE09_AUX_MARKERS)
            claims_prime_quad = (
                ("prime body" in low or "player body" in low or "player is a" in low)
                and "quadruped" in low
                and not any(
                    k in low
                    for k in (
                        "never",
                        "not ",
                        "distinct from",
                        "separate",
                        "superseded",
                        "supersedes",
                        "supersession",
                        "adr-002",
                        "banned",
                        "retired",
                        "violates",
                        "override",
                        "obeying",
                        "fails on",
                        "flags standalone",
                        "check_l03s",
                        "gm_p6_quadruped",
                    )
                )
            )
            for label, rx in CE09_BANNED_PATTERNS:
                if rx.search(line):
                    if has_neg and not claims_prime_quad:
                        continue
                    if has_aux and not claims_prime_quad:
                        continue
                    findings.append(
                        make_finding(
                            "CE-09",
                            rel_str,
                            lineno,
                            f"banned Prime Body morphology token ({label}) without explicit ADR-002 negative or auxiliary-bot context",
                            code="ADR002_PRIME_BODY_QUADRUPED",
                        )
                    )
                    break

    findings.extend(_validate_protagonist_morphology(root))
    return findings


def check_ce15_no_tracked_bytecode(root: Path) -> list[dict[str, Any]]:
    """CE-15: Reject any tracked Python bytecode (.pyc/.pyo/.pyd) or __pycache__/ path."""
    root = Path(root).resolve()
    if not (root / ".git").exists():
        return []
    res = _run_git(root, ["ls-files"])
    if res.returncode != 0:
        return []
    findings: list[dict[str, Any]] = []
    for raw in res.stdout.splitlines():
        rel_str = raw.strip()
        if not rel_str:
            continue
        p = Path(rel_str)
        if "__pycache__" in p.parts or p.suffix.lower() in {".pyc", ".pyo", ".pyd"}:
            findings.append(
                make_finding(
                    "CE-15",
                    rel_str,
                    "git-index",
                    f"tracked Python bytecode or cache path forbidden: {rel_str}",
                    code="TRACKED_BYTECODE",
                )
            )
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run code-enforcement checks CE-01 through CE-09 and CE-15"
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
        help="Repository root path",
    )
    parser.add_argument(
        "--rule",
        choices=["ALL", "CE-01", "CE-02", "CE-03", "CE-04", "CE-05", "CE-06", "CE-07", "CE-08", "CE-09", "CE-15"],
        default="ALL",
    )
    parser.add_argument("--base", help="Base git commit/ref for diff checks (CE-01, CE-08)")
    parser.add_argument("--head", default="HEAD", help="Head git commit/ref for diff checks")
    parser.add_argument("--role", default="producer", help="Actor role for CE-01")
    parser.add_argument("--producer-session-id", default=None)
    parser.add_argument("--verifier-session-id", default=None)
    parser.add_argument("--anchor-valid", action="store_true", help="Deprecated; use --anchor path:line_or_symbol")
    parser.add_argument("--anchor", dest="anchor_ref", default=None, help="Verifier anchor evidence path:line_or_symbol")
    parser.add_argument("--integrate-only", action="store_true")
    parser.add_argument("--include-fixtures", action="store_true")
    parser.add_argument("--metadata-json", type=Path, help="Bundle metadata JSON path for CE-07")
    parser.add_argument("--active-tip", default="HEAD")
    parser.add_argument("--is-rollup", action="store_true")
    parser.add_argument("--cooldown-reason", default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    if not root.exists():
        print(f"error: root does not exist: {root}", file=sys.stderr)
        return 2

    findings: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    try:
        if args.rule in ("ALL", "CE-02"):
            findings.extend(check_ce02_lane_sections(root))
        if args.rule in ("ALL", "CE-03"):
            findings.extend(check_ce03_leaks(root, include_fixtures=args.include_fixtures))
        if args.rule in ("ALL", "CE-04"):
            findings.extend(check_ce04_banned_separators(root))
        if args.rule in ("ALL", "CE-05"):
            findings.extend(check_ce05_ledger_parity(root))
        if args.rule in ("ALL", "CE-06"):
            findings.extend(check_ce06_producer_verifier_split(root))
        if args.rule in ("ALL", "CE-09"):
            findings.extend(check_ce09_morphology(root, include_fixtures=args.include_fixtures))
        if args.rule in ("ALL", "CE-15"):
            findings.extend(check_ce15_no_tracked_bytecode(root))
        if args.rule == "CE-01":
            if args.anchor_valid:
                print("error: --anchor-valid is rejected; boolean self-attestation is forbidden, use --anchor path:line_or_symbol", file=sys.stderr)
                return 2
            if not args.base:
                print("error: --base is required for CE-01", file=sys.stderr)
                return 2
            findings.extend(
                check_ce01_diff(
                    root,
                    args.base,
                    args.head,
                    role=args.role,
                    producer_session_id=args.producer_session_id,
                    verifier_session_id=args.verifier_session_id,
                    anchor_ref=args.anchor_ref,
                    integrate_only=args.integrate_only,
                )
            )
        if args.rule == "CE-07":
            if not args.metadata_json:
                print("error: --metadata-json is required for CE-07", file=sys.stderr)
                return 2
            meta = json.loads(args.metadata_json.read_text(encoding="utf-8"))
            b_find, b_warn = check_ce07_bundle_intake(
                root, meta, active_tip=args.active_tip
            )
            findings.extend(b_find)
            warnings.extend(b_warn)
        if args.rule == "CE-08":
            if not args.base:
                print("error: --base is required for CE-08", file=sys.stderr)
                return 2
            findings.extend(
                check_ce08_one_ticket_per_builder(
                    root,
                    args.base,
                    args.head,
                    is_rollup=args.is_rollup,
                    cooldown_exception_reason=args.cooldown_reason,
                )
            )
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    blocking = [f for f in findings if f.get("blocking", True)]
    if args.json:
        print(
            json.dumps(
                {
                    "findings": findings,
                    "warnings": warnings,
                    "blocking_count": len(blocking),
                },
                indent=2,
                sort_keys=True,
            )
        )
    else:
        for w in warnings:
            print(f"WARN {format_finding(w)}")
        for f in findings:
            print(format_finding(f))
    return 1 if blocking else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
