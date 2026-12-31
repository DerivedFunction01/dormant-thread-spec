#!/usr/bin/env python3
"""Unit and negative tests for Track A gate hardening (CE-01, CE-04, CE-15, L-33, instance_check, endings, quest_web)."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "gate"))
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT))

import check as gate  # noqa: E402
import check_all_7_endings as endings  # noqa: E402
import check_anti_boilerplate as l33  # noqa: E402
import check_code_enforcement as ce  # noqa: E402
import instance_check  # noqa: E402


def _git(repo: Path, *args: str) -> str:
    res = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return res.stdout.strip()


def _init_repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", str(repo)], capture_output=True, text=True, check=True)
    _git(repo, "config", "user.email", "test@example.com")
    _git(repo, "config", "user.name", "Test User")
    return repo


# --- 1. instance_check threshold flags -------------------------------------

def _make_instance_fixture(tmp_path: Path, orphaned: bool = False, overridden: bool = False) -> Path:
    skill_dir = tmp_path / "skills" / "review" / "demo"
    skill_dir.mkdir(parents=True)
    core_text = "Header.\n\n**Demo sentinel.**\nBody line.\n"
    (skill_dir / "SKILL.md").write_text(core_text, encoding="utf-8")
    block = "**Demo sentinel.**\nBody line."
    against = hashlib.sha256(block.encode("utf-8")).hexdigest()
    if overridden:
        against = "0" * 64
    sentinel = "**Missing sentinel.**" if orphaned else "**Demo sentinel.**"
    inst = tmp_path / "docs" / "instances"
    inst.mkdir(parents=True)
    (inst / "demo.json").write_text(
        json.dumps([{
            "anchor": {"item": "item-1", "module": "SKILL.md"},
            "against": against,
            "kind": "declare",
            "sentinel": sentinel,
            "summary": "Demo item",
            "value": {"k": 1},
        }], indent=2),
        encoding="utf-8",
    )
    return tmp_path


def test_instance_check_max_orphaned_zero_fails(tmp_path: Path):
    root = _make_instance_fixture(tmp_path, orphaned=True)
    assert instance_check.main(["--root", str(root)]) == 0
    assert instance_check.main(["--root", str(root), "--check", "--max-orphaned", "0"]) == 1
    assert instance_check.main(["--root", str(root), "--check", "--max-orphaned", "1"]) == 0


def test_instance_check_max_overridden_zero_fails(tmp_path: Path):
    root = _make_instance_fixture(tmp_path, overridden=True)
    assert instance_check.main(["--root", str(root)]) == 0
    assert instance_check.main(["--root", str(root), "--check", "--max-overridden", "0"]) == 1
    assert instance_check.main(["--root", str(root), "--check", "--max-overridden", "1"]) == 0


# --- 2. CE-01 hardening -----------------------------------------------------

def test_ce01_anchor_valid_flag_rejected(tmp_path: Path):
    repo = _init_repo(tmp_path)
    (repo / "README.md").write_text("init\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "init")
    rc = ce.main(["--root", str(repo), "--rule", "CE-01", "--base", "HEAD", "--anchor-valid"])
    assert rc == 2


def test_ce01_validate_anchor_no_working_tree_fallback(tmp_path: Path):
    repo = _init_repo(tmp_path)
    (repo / "README.md").write_text("init\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "init")
    # File exists ONLY in working tree, not committed at HEAD.
    (repo / "untracked_evidence.md").write_text("verified_symbol\n", encoding="utf-8")
    assert ce._validate_anchor_ref(repo, "HEAD", "untracked_evidence.md:verified_symbol") is False
    assert ce._validate_anchor_ref(repo, "HEAD", "README.md:init") is True


def test_ce01_one_char_non_ledger_bypass_rejected(tmp_path: Path):
    repo = _init_repo(tmp_path)
    ledger = repo / "ledger"
    ledger.mkdir()
    (ledger / "defects.jsonl").write_text(
        json.dumps({"id": "T-1", "state": "open", "path": "src/app.py"}) + "\n",
        encoding="utf-8",
    )
    src = repo / "src"
    src.mkdir()
    (src / "app.py").write_text("x = 1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "base")
    base = _git(repo, "rev-parse", "HEAD")

    # 1-char change + ledger state flip
    (src / "app.py").write_text("x = 2\n", encoding="utf-8")
    (ledger / "defects.jsonl").write_text(
        json.dumps({"id": "T-1", "state": "closed", "path": "src/app.py"}) + "\n",
        encoding="utf-8",
    )
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "tiny change")
    head = _git(repo, "rev-parse", "HEAD")

    hits = ce.check_ce01_diff(repo, base, head)
    assert len(hits) == 1
    assert "too small" in hits[0]["message"]


def test_ce01_unrelated_path_rejected_when_row_declares_path(tmp_path: Path):
    repo = _init_repo(tmp_path)
    ledger = repo / "ledger"
    ledger.mkdir()
    (ledger / "defects.jsonl").write_text(
        json.dumps({"id": "T-2", "state": "open", "path": "src/target.py"}) + "\n",
        encoding="utf-8",
    )
    src = repo / "src"
    src.mkdir()
    (src / "target.py").write_text("value = 0\n", encoding="utf-8")
    (src / "other.py").write_text("other = 0\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "base")
    base = _git(repo, "rev-parse", "HEAD")

    (src / "other.py").write_text("other_substantive_payload = 'this is well over twenty chars'\n", encoding="utf-8")
    (ledger / "defects.jsonl").write_text(
        json.dumps({"id": "T-2", "state": "closed", "path": "src/target.py"}) + "\n",
        encoding="utf-8",
    )
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "wrong file")
    head = _git(repo, "rev-parse", "HEAD")

    hits = ce.check_ce01_diff(repo, base, head)
    assert len(hits) == 1
    assert "does not match" in hits[0]["message"]


def test_ce01_only_seq_alloc_and_verifier_closure_pass(tmp_path: Path):
    repo = _init_repo(tmp_path)
    ledger = repo / "ledger"
    ledger.mkdir()
    (ledger / "defects.jsonl").write_text(
        json.dumps({"id": "T-3", "state": "open", "seq": 1}) + "\n",
        encoding="utf-8",
    )
    (repo / "proof.md").write_text("ANCHOR_OK_LINE\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "base")
    base = _git(repo, "rev-parse", "HEAD")

    # Pure seq allocation passes
    (ledger / "defects.jsonl").write_text(
        json.dumps({"id": "T-3", "state": "open", "seq": 2}) + "\n",
        encoding="utf-8",
    )
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "seq alloc")
    seq_head = _git(repo, "rev-parse", "HEAD")
    assert ce.check_ce01_diff(repo, base, seq_head) == []

    # Verifier closure with valid committed anchor passes
    (ledger / "defects.jsonl").write_text(
        json.dumps({"id": "T-3", "state": "closed", "seq": 2}) + "\n",
        encoding="utf-8",
    )
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "close")
    close_head = _git(repo, "rev-parse", "HEAD")
    assert ce.check_ce01_diff(
        repo,
        seq_head,
        close_head,
        role="verifier",
        producer_session_id="prod-1",
        verifier_session_id="ver-2",
        anchor_ref="proof.md:ANCHOR_OK_LINE",
    ) == []


# --- 3. L-33 extensions -----------------------------------------------------

def test_l33_masked_skeleton_and_repeated_pass_rule(tmp_path: Path):
    inst = tmp_path / "docs" / "instances"
    inst.mkdir(parents=True)
    (inst / "sample.json").write_text(
        json.dumps([
            {
                "kind": "new-item",
                "sentinel": "S1",
                "anchor": {"module": "SKILL.md", "item": "a"},
                "value": {
                    "pass_rule": "Verify every edge carries a valid cost and ripple field.",
                    "offscreen_goal": "Beat [1] shifts faction trust (hope vs grief) toward closure.",
                },
            },
            {
                "kind": "new-item",
                "sentinel": "S2",
                "anchor": {"module": "SKILL.md", "item": "b"},
                "value": {
                    "pass_rule": "Verify every edge carries a valid cost and ripple field.",
                    "offscreen_goal": "Beat [2] shifts faction trust (fear vs duty) toward closure.",
                },
            },
        ]),
        encoding="utf-8",
    )
    findings = l33.scan_anti_boilerplate(tmp_path)
    classes = {f["finding_class"] for f in findings}
    assert "restated_criteria" in classes
    assert "formula_as_story" in classes


# --- 4. CE-04 escaped dash check --------------------------------------------

def test_ce04_detects_escaped_dashes_in_json_only(tmp_path: Path):
    slices = tmp_path / "data" / "slices"
    slices.mkdir(parents=True)
    # Write literal backslash-u-2-0-1-4 inside JSON
    esc_em = "\\" + "u2014"
    esc_en = "\\" + "u2013"
    (slices / "s1.json").write_text(f'{{"note": "a {esc_em} b {esc_en} c"}}\n', encoding="utf-8")
    tools = tmp_path / "tools"
    tools.mkdir()
    (tools / "regex_def.py").write_text(f'PAT = "{esc_em}"\n', encoding="utf-8")
    findings = ce.check_ce04_banned_separators(tmp_path)
    assert len(findings) == 2
    assert all(f["path"].endswith("s1.json") for f in findings)


def test_ce04_negative_real_slice05_escaped_dashes_flagged():
    findings = ce.check_ce04_banned_separators(ROOT)
    slice05_hits = [f for f in findings if "slice_05" in f["path"] and "escaped" in f["message"]]
    assert len(slice05_hits) >= 1


# --- 5. check_quest_web_positive strict PascalCase --------------------------

def test_quest_web_positive_passes_strict_pascalcase():
    res = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "gate" / "check_quest_web_positive.py")],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0
    payload = json.loads(res.stdout)
    assert payload["edges_with_return_ripple"] >= 28
    assert payload["edges_with_irreversible_cost"] >= 28


# --- 6. check_all_7_endings recursive AST & fail-closed ---------------------

def test_eval_ast_recursive_and_fail_closed():
    assert endings.eval_ast({"op": "OR", "clauses": [
        {"flag": "a", "cmp": "==", "value": 1},
        {"flag": "b", "cmp": ">=", "value": 5},
    ]}, {"b": 5}) is True
    assert endings.eval_ast({"op": "NOT", "clauses": [
        {"flag": "blocked", "cmp": "==", "value": True},
    ]}, {"blocked": False}) is True
    # Fail closed on missing flag, unknown op, unknown cmp, empty clauses
    assert endings.eval_ast({"flag": "missing", "cmp": "==", "value": 1}, {}) is False
    assert endings.eval_ast({"op": "BOGUS", "clauses": [{"flag": "a", "cmp": "==", "value": 1}]}, {"a": 1}) is False
    assert endings.eval_ast({"flag": "a", "cmp": "~~", "value": 1}, {"a": 1}) is False
    assert endings.eval_ast({"op": "AND", "clauses": []}, {}) is False


def test_all_7_endings_cli_passes_and_rejects_empty_zero_battery():
    res = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "gate" / "check_all_7_endings.py")],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0
    payload = json.loads(res.stdout)
    assert payload["endings_reachable"] == 7
    assert payload["zero_battery_empty_all_false"] is True


# --- 7. CE-15 tracked bytecode ban ------------------------------------------

def test_ce15_rejects_tracked_pyc(tmp_path: Path):
    repo = _init_repo(tmp_path)
    cache = repo / "pkg" / "__pycache__"
    cache.mkdir(parents=True)
    (cache / "mod.cpython-311.pyc").write_bytes(b"\x00\x01\x02")
    _git(repo, "add", "-f", "pkg/__pycache__/mod.cpython-311.pyc")
    _git(repo, "commit", "-m", "add pyc")
    hits = ce.check_ce15_no_tracked_bytecode(repo)
    assert len(hits) == 1
    assert hits[0]["rule_id"] == "CE-15"


def test_ce15_repo_clean_after_untrack():
    assert ce.check_ce15_no_tracked_bytecode(ROOT) == []


# --- 8. docs/identifiers.md 4 reconciled skill rows -------------------------

def test_identifiers_4_skill_rows_reconciled():
    text = (ROOT / "docs" / "identifiers.md").read_text(encoding="utf-8")
    expected = {
        "creative_narrative_critic_skill": "skills/review/creative_narrative_critic/SKILL.md",
        "deterministic_scenario_walkthrough_skill": "skills/design/deterministic_scenario_walkthrough/SKILL.md",
        "narrative_architecture_skill": "skills/design/narrative_architecture/SKILL.md",
        "systemic_balance_and_limits_skill": "skills/design/systemic_balance_and_limits/SKILL.md",
    }
    for ident, rel_path in expected.items():
        assert f"| `{ident}` | `{rel_path}` |" in text
        assert (ROOT / rel_path).is_file()
