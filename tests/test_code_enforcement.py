"""Unit tests for CE-01 through CE-08 (docs/specs/CODE-ENFORCEMENT-SPEC.md)."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "gate"))

import check_code_enforcement as ce  # noqa: E402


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
    _git(repo, "init")
    _git(repo, "config", "user.email", "test@example.com")
    _git(repo, "config", "user.name", "Test User")
    (repo / "ledger").mkdir()
    (repo / "docs" / "lanes").mkdir(parents=True)
    (repo / "tools" / "gate" / "data").mkdir(parents=True)
    (repo / "tools" / "gate" / "data" / "ledger-enums.json").write_text(
        json.dumps({"states": ["todo", "open", "implemented_unverified", "closed"]}),
        encoding="utf-8",
    )
    rows = [
        {"id": "T-01", "state": "todo", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    (repo / "docs" / "lanes" / "LANE-A-TEST.md").write_text(
        "## Section 1: Alpha\nInitial text.\n", encoding="utf-8"
    )
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "base")
    return repo


def _write_ledger(repo: Path, rows: list[dict]) -> str:
    content = "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows)
    ledger_path = repo / "ledger" / "defects.jsonl"
    ledger_path.write_text(content, encoding="utf-8")
    fp = hashlib.sha256(ledger_path.read_bytes()).hexdigest()
    (repo / "ledger" / "STATUS.md").write_text(
        ce._expected_status_md(rows, fp), encoding="utf-8"
    )
    return fp


def _commit_all(repo: Path, message: str) -> str:
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", message)
    return _git(repo, "rev-parse", "HEAD")


# --- CE-01 tests ---


def test_ce01_rejects_ledger_only_state_flip(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    rows = [
        {"id": "T-01", "state": "implemented_unverified", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    (repo / "ledger" / "defects.jsonl").write_text(
        "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows), encoding="utf-8"
    )
    head = _commit_all(repo, "ledger only flip")
    findings = ce.check_ce01_diff(repo, base, head)
    assert len(findings) == 1
    assert findings[0]["rule_id"] == "CE-01"
    assert findings[0]["location"] == "T-01"


def test_ce01_rejects_ledger_plus_status_only_flip(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    rows = [
        {"id": "T-01", "state": "implemented_unverified", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "ledger + status flip")
    findings = ce.check_ce01_diff(repo, base, head)
    assert len(findings) == 1
    assert findings[0]["rule_id"] == "CE-01"


def test_ce01_rejects_title_verified_rewrite_without_content_delta(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    rows = [
        {"id": "T-01", "state": "todo", "title": "First ticket verified"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "title claim only")
    findings = ce.check_ce01_diff(repo, base, head)
    assert len(findings) == 1
    assert "rewrite claiming verification" in findings[0]["message"]


def test_ce01_rejects_whitespace_only_non_ledger_bypass(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    lane = repo / "docs" / "lanes" / "LANE-A-TEST.md"
    lane.write_text(lane.read_text(encoding="utf-8") + "\n   \n", encoding="utf-8")
    rows = [
        {"id": "T-01", "state": "implemented_unverified", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "ws bypass attempt")
    findings = ce.check_ce01_diff(repo, base, head)
    assert len(findings) == 1
    assert "whitespace/comment-only" in findings[0]["message"]


def test_ce01_accepts_substantive_lane_delta_with_flip(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    lane = repo / "docs" / "lanes" / "LANE-A-TEST.md"
    lane.write_text(lane.read_text(encoding="utf-8") + "Added concrete specification details for T-01.\n", encoding="utf-8")
    rows = [
        {"id": "T-01", "state": "implemented_unverified", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "substantive flip")
    assert ce.check_ce01_diff(repo, base, head) == []


def test_ce01_accepts_authorized_verifier_closure(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    rows = [
        {"id": "T-01", "state": "closed", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "verifier closure")
    findings = ce.check_ce01_diff(
        repo,
        base,
        head,
        role="verifier",
        producer_session_id="sess-prod-1",
        verifier_session_id="sess-ver-2",
        anchor_ref="docs/lanes/LANE-A-TEST.md:1",
    )
    assert findings == []


def test_ce01_accepts_integrate_seq_allocation_only(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    rows = [
        {"id": "T-01", "state": "todo", "title": "First ticket", "seq": 1, "integration_state": "integrated"},
        {"id": "T-02", "state": "todo", "title": "Second ticket", "seq": 2, "integration_state": "integrated"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "integrate seq")
    assert ce.check_ce01_diff(repo, base, head, integrate_only=True) == []


# --- CE-02 tests ---


def test_ce02_unique_sections_pass(tmp_path: Path):
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "LANE-A-SAMPLE.md").write_text(
        "## Section 1: One\n## Section 2: Two\n## Section 3: Three\n", encoding="utf-8"
    )
    assert ce.check_ce02_lane_sections(tmp_path) == []


def test_ce02_duplicate_section_fails(tmp_path: Path):
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "LANE-A-SAMPLE.md").write_text(
        "## Section 32: First\n## Section 32: Second\n", encoding="utf-8"
    )
    findings = ce.check_ce02_lane_sections(tmp_path)
    assert len(findings) == 1
    assert findings[0]["rule_id"] == "CE-02"


def test_ce02_mixed_syntax_collision_fails(tmp_path: Path):
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "LANE-A-SAMPLE.md").write_text(
        "## 32. Foo\n## Section 32: Bar\n", encoding="utf-8"
    )
    findings = ce.check_ce02_lane_sections(tmp_path)
    assert len(findings) == 1
    assert "section 32" in findings[0]["message"]


def test_ce02_fenced_code_block_ignored(tmp_path: Path):
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "LANE-A-SAMPLE.md").write_text(
        "## Section 32: Real\n```md\n## Section 32: Example\n```\n", encoding="utf-8"
    )
    assert ce.check_ce02_lane_sections(tmp_path) == []


def test_ce02_duplicate_subsection_fails(tmp_path: Path):
    lanes = tmp_path / "docs" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "LANE-A-SAMPLE.md").write_text(
        "## Section 32: Real\n### 32.1 One\n### 32.1 Two\n", encoding="utf-8"
    )
    findings = ce.check_ce02_lane_sections(tmp_path)
    assert len(findings) == 1
    assert "subsection 32.1" in findings[0]["message"]


# --- CE-03 tests ---


def test_ce03_fails_on_hosted_doc_url(tmp_path: Path):
    t = tmp_path / "tasks"
    t.mkdir()
    (t / "SHARED-CONTRACT.md").write_text(
        "See https://" + "docs.google.com/document/d/" + "1AbCdEfGhIjKlMnOpQrStUvWxYz/edit\n",
        encoding="utf-8",
    )
    findings = ce.check_ce03_leaks(tmp_path)
    assert len(findings) == 1
    assert findings[0]["rule_id"] == "CE-03"


def test_ce03_fails_on_working_dir_absolute_path(tmp_path: Path):
    d = tmp_path / "docs"
    d.mkdir()
    (d / "note.md").write_text("Path: /" + "working_dir/session_1/file.txt\n", encoding="utf-8")
    findings = ce.check_ce03_leaks(tmp_path)
    assert len(findings) == 1
    assert "absolute path" in findings[0]["message"]


def test_ce03_passes_on_sha256_fingerprint(tmp_path: Path):
    l = tmp_path / "ledger"
    l.mkdir()
    fp = "a" * 64
    (l / "STATUS.md").write_text(f"Configuration fingerprint: {fp}\n", encoding="utf-8")
    assert ce.check_ce03_leaks(tmp_path) == []


def test_ce03_excludes_negative_fixtures_by_default(tmp_path: Path):
    fdir = tmp_path / "tests" / "fixtures"
    fdir.mkdir(parents=True)
    (fdir / "neg.md").write_text("Path: /" + "working_dir/temp/x\n", encoding="utf-8")
    assert ce.check_ce03_leaks(tmp_path, include_fixtures=False) == []
    assert len(ce.check_ce03_leaks(tmp_path, include_fixtures=True)) == 1


def test_ce03_fails_on_hardcoded_task_commit_sha(tmp_path: Path):
    t = tmp_path / "tasks" / "builder"
    t.mkdir(parents=True)
    sha40 = "0123456789abcdef0123456789abcdef01234567"
    (t / "TASK.md").write_text(f"Active SHA: {sha40}\n", encoding="utf-8")
    findings = ce.check_ce03_leaks(tmp_path)
    assert len(findings) == 1
    assert "40-char commit SHA" in findings[0]["message"]


# --- CE-04 tests ---


def test_ce04_fails_on_en_dash_and_em_dash(tmp_path: Path):
    d = tmp_path / "docs"
    d.mkdir()
    (d / "sample.md").write_text(
        f"alpha {chr(0x2013)} beta\ngamma {chr(0x2014)} delta\n", encoding="utf-8"
    )
    findings = ce.check_ce04_banned_separators(tmp_path)
    assert len(findings) == 2
    msgs = [f["message"] for f in findings]
    assert any("U+2013" in m and "line 1" in m and "column 7" in m for m in msgs)
    assert any("U+2014" in m and "line 2" in m and "column 7" in m for m in msgs)
    assert all(chr(0x2013) not in m and chr(0x2014) not in m for m in msgs)


def test_ce04_passes_on_ascii_hyphens(tmp_path: Path):
    d = tmp_path / "docs"
    d.mkdir()
    (d / "sample.md").write_text("alpha - beta -- gamma\n", encoding="utf-8")
    assert ce.check_ce04_banned_separators(tmp_path) == []


# --- CE-05 tests ---


def test_ce05_rejects_unknown_enum(tmp_path: Path):
    repo = _init_repo(tmp_path)
    rows = [{"id": "WT-abc123", "state": "paused_waiting", "title": "Bad enum"}]
    _write_ledger(repo, rows)
    findings = ce.check_ce05_ledger_parity(repo)
    assert any("paused_waiting" in f["message"] for f in findings)


def test_ce05_rejects_stale_status_fingerprint(tmp_path: Path):
    repo = _init_repo(tmp_path)
    (repo / "ledger" / "STATUS.md").write_text(
        "# Ledger status\n\nConfiguration fingerprint: deadbeef\n", encoding="utf-8"
    )
    findings = ce.check_ce05_ledger_parity(repo)
    assert any("fingerprint" in f["message"] for f in findings)


def test_ce05_rejects_builder_transition_to_closed():
    findings = ce.validate_ledger_transition(
        "closed", {"todo", "open", "implemented_unverified", "closed"}, actor_role="narrative"
    )
    assert len(findings) == 1
    assert findings[0]["rule_id"] == "CE-05"


def test_ce05_accepts_valid_wt_row_and_matching_status(tmp_path: Path):
    repo = _init_repo(tmp_path)
    rows = [{"id": "WT-abcdef123456", "state": "implemented_unverified", "title": "Worker ticket"}]
    _write_ledger(repo, rows)
    assert ce.check_ce05_ledger_parity(repo) == []


# --- CE-06 tests ---


def test_ce06_rejects_same_producer_and_verifier():
    findings = ce.validate_closure_actor("T-1", "sess-1", "sess-1", "verifier")
    assert len(findings) == 1
    assert "equals" in findings[0]["message"]


def test_ce06_rejects_empty_verifier_session():
    findings = ce.validate_closure_actor("T-1", "sess-1", "", "verifier")
    assert len(findings) == 1
    assert "missing verifier_session_id" in findings[0]["message"]


def test_ce06_rejects_builder_roles():
    for role in ("narrative", "systems", "world_merger", "extra_builder_1"):
        findings = ce.validate_closure_actor("T-1", "sess-1", "sess-2", role)
        assert any("must be 'verifier'" in f["message"] for f in findings)


def test_ce06_accepts_distinct_verifier_and_grandfather(tmp_path: Path):
    assert ce.validate_closure_actor("T-1", "sess-1", "sess-2", "verifier") == []
    repo = _init_repo(tmp_path)
    rows = [{"id": "LEGACY-01", "state": "closed", "title": "Old row"}]
    _write_ledger(repo, rows)
    assert ce.check_ce06_producer_verifier_split(repo, grandfather_ids={"LEGACY-01"}) == []


# --- CE-07 tests ---


def test_ce07_warn_and_fail_commit_lag_and_age(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    now = datetime(2026, 12, 31, 12, 0, 0, tzinfo=timezone.utc)
    # Add 30 commits -> soft warn
    for i in range(30):
        (repo / "docs" / "lanes" / "LANE-A-TEST.md").write_text(f"v{i}\n", encoding="utf-8")
        _commit_all(repo, f"c{i}")
    b_find, b_warn = ce.check_ce07_bundle_intake(
        repo,
        {
            "base_commit": base,
            "head_commit": base,
            "created_at_utc": (now - timedelta(hours=1)).isoformat(),
            "declared_areas": [],
        },
        now_utc=now,
    )
    assert b_find == []
    assert any("30 commits behind" in w["message"] for w in b_warn)

    # Add 25 more commits (total 55) -> STALE_BASE fail
    for i in range(30, 55):
        (repo / "docs" / "lanes" / "LANE-A-TEST.md").write_text(f"v{i}\n", encoding="utf-8")
        _commit_all(repo, f"c{i}")
    b_find, _ = ce.check_ce07_bundle_intake(
        repo,
        {
            "base_commit": base,
            "head_commit": base,
            "created_at_utc": (now - timedelta(hours=1)).isoformat(),
            "declared_areas": [],
        },
        now_utc=now,
    )
    assert any(f["finding_class"] == "STALE_BASE" for f in b_find)

    # 8-day-old bundle -> STALE_BASE fail
    tip = _git(repo, "rev-parse", "HEAD")
    b_find, _ = ce.check_ce07_bundle_intake(
        repo,
        {
            "base_commit": tip,
            "head_commit": tip,
            "created_at_utc": (now - timedelta(days=8)).isoformat(),
            "declared_areas": [],
        },
        now_utc=now,
    )
    assert any(f["finding_class"] == "STALE_BASE" for f in b_find)

    # Future clock skew > 10m -> CLOCK_SKEW fail
    b_find, _ = ce.check_ce07_bundle_intake(
        repo,
        {
            "base_commit": tip,
            "head_commit": tip,
            "created_at_utc": (now + timedelta(minutes=15)).isoformat(),
            "declared_areas": [],
        },
        now_utc=now,
    )
    assert any(f["finding_class"] == "CLOCK_SKEW" for f in b_find)


def test_ce07_rejects_omitted_protected_path(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    (repo / "tools" / "gate" / "check.py").write_text("# gate change\n", encoding="utf-8")
    head = _commit_all(repo, "touch gate")
    now = datetime(2026, 12, 31, 12, 0, 0, tzinfo=timezone.utc)
    b_find, _ = ce.check_ce07_bundle_intake(
        repo,
        {
            "base_commit": base,
            "head_commit": head,
            "created_at_utc": now.isoformat(),
            "declared_areas": ["docs/lanes"],
        },
        now_utc=now,
    )
    assert any(f["finding_class"] == "METADATA_MISMATCH" for f in b_find)


# --- CE-08 tests ---


def test_ce08_rejects_two_ticket_builder_commit(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    rows = [
        {"id": "T-01", "state": "implemented_unverified", "title": "First ticket"},
        {"id": "T-02", "state": "implemented_unverified", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "flip two tickets")
    findings = ce.check_ce08_one_ticket_per_builder(repo, base, head)
    assert any(
        f["rule_id"] == "CE-08" and "transitions 2 tickets" in f["message"]
        for f in findings
    )


def test_ce08_accepts_one_ticket_and_rollup_commits(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    rows1 = [
        {"id": "T-01", "state": "implemented_unverified", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows1)
    head1 = _commit_all(repo, "flip one ticket DT-T01")
    assert ce.check_ce08_one_ticket_per_builder(repo, base, head1) == []

    base2 = head1
    rows2 = [
        {"id": "T-01", "state": "implemented_unverified", "title": "First ticket"},
        {"id": "T-02", "state": "implemented_unverified", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows2)
    head2 = _commit_all(repo, "[rollup] integrate builder bundles")
    assert ce.check_ce08_one_ticket_per_builder(repo, base, head2) == []


def test_ce08_rejects_unjustified_cooldown_reedit(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    lane = repo / "docs" / "lanes" / "LANE-A-TEST.md"
    lane.write_text(lane.read_text(encoding="utf-8") + "Re-edit.\n", encoding="utf-8")
    head = _commit_all(repo, "reedit lane")
    findings = ce.check_ce08_one_ticket_per_builder(
        repo, base, head, cooldown_exception_reason="quick polish"
    )
    assert len(findings) == 1
    assert "cooldown" in findings[0]["location"]
    assert (
        ce.check_ce08_one_ticket_per_builder(
            repo, base, head, cooldown_exception_reason="fixing failing L-34"
        )
        == []
    )


# --- Adversarial Grader-Driven Tests ---


def test_ce01_rejects_inline_python_comment_bypass(tmp_path: Path):
    repo = _init_repo(tmp_path)
    py_file = repo / "sample_mod.py"
    py_file.write_text("VALUE = 1\n", encoding="utf-8")
    base = _commit_all(repo, "add py file")
    py_file.write_text("VALUE = 1  # inline comment bypass\n", encoding="utf-8")
    rows = [
        {"id": "T-01", "state": "implemented_unverified", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "inline comment bypass")
    findings = ce.check_ce01_diff(repo, base, head)
    assert len(findings) == 1
    assert "whitespace/comment-only" in findings[0]["message"]


def test_ce01_rejects_multiline_html_comment_bypass(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    lane = repo / "docs" / "lanes" / "LANE-A-TEST.md"
    lane.write_text(
        lane.read_text(encoding="utf-8") + "<!-- line one\nline two comment -->\n",
        encoding="utf-8",
    )
    rows = [
        {"id": "T-01", "state": "implemented_unverified", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "multiline html comment bypass")
    findings = ce.check_ce01_diff(repo, base, head)
    assert len(findings) == 1
    assert "whitespace/comment-only" in findings[0]["message"]


def test_ce01_rejects_empty_json_metadata_key_bypass(tmp_path: Path):
    repo = _init_repo(tmp_path)
    cfg = repo / "meta.json"
    cfg.write_text(json.dumps({"a": 1}), encoding="utf-8")
    base = _commit_all(repo, "add json")
    cfg.write_text(json.dumps({"a": 1, "_noop": "", "empty_list": [], "ws": "   "}), encoding="utf-8")
    rows = [
        {"id": "T-01", "state": "implemented_unverified", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "empty json bypass")
    findings = ce.check_ce01_diff(repo, base, head)
    assert len(findings) == 1
    assert "whitespace/comment-only" in findings[0]["message"]


def test_ce01_validates_verifier_anchor_directly(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    rows = [
        {"id": "T-01", "state": "closed", "title": "First ticket"},
        {"id": "T-02", "state": "todo", "title": "Second ticket"},
    ]
    _write_ledger(repo, rows)
    head = _commit_all(repo, "verifier closure check")
    # Even if caller passes anchor_valid=True, missing/invalid real anchor must fail
    bad = ce.check_ce01_diff(
        repo,
        base,
        head,
        role="verifier",
        producer_session_id="sess-prod-1",
        verifier_session_id="sess-ver-2",
        anchor_valid=True,
        anchor_ref="docs/lanes/NONEXISTENT.md:1",
    )
    assert len(bad) == 1
    # Valid symbol anchor passes
    good = ce.check_ce01_diff(
        repo,
        base,
        head,
        role="verifier",
        producer_session_id="sess-prod-1",
        verifier_session_id="sess-ver-2",
        anchor_ref="docs/lanes/LANE-A-TEST.md:Alpha",
    )
    assert good == []


def test_ce03_detects_40char_sha_alongside_64char_sha256(tmp_path: Path):
    t = tmp_path / "tasks" / "builder"
    t.mkdir(parents=True)
    sha64 = "a" * 64
    sha40 = "0123456789abcdef0123456789abcdef01234567"
    (t / "TASK.md").write_text(f"fp={sha64} commit={sha40}\n", encoding="utf-8")
    findings = ce.check_ce03_leaks(tmp_path)
    assert len(findings) == 1
    assert "40-char commit SHA" in findings[0]["message"]


def test_ce03_detects_expanded_key_ids_and_bare_drive_id(tmp_path: Path):
    d = tmp_path / "docs"
    d.mkdir()
    sample_id = "1AbCdEfGhIjKlMnOpQr_" + "StUvWxYz23"
    (d / "keys.md").write_text(
        f"file_id: {sample_id}\nbundle_id={sample_id}\nbare: {sample_id}\nnormal_word: example\n",
        encoding="utf-8",
    )
    findings = ce.check_ce03_leaks(tmp_path)
    assert any("file_id" in f["message"] or "drive/folder/doc ID" in f["message"] for f in findings)
    assert len(findings) >= 2
    # Clean prose + 64-char hex must pass
    clean = tmp_path / "clean"
    clean.mkdir()
    (clean / "ok.md").write_text("fingerprint " + "f" * 64 + " normal-doc-slug\n", encoding="utf-8")
    assert ce.check_ce03_leaks(clean) == []


def test_ce07_fails_when_declared_areas_omitted(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    now = datetime(2026, 12, 31, 12, 0, 0, tzinfo=timezone.utc)
    b_find, _ = ce.check_ce07_bundle_intake(
        repo,
        {
            "base_commit": base,
            "head_commit": base,
            "created_at_utc": now.isoformat(),
        },
        now_utc=now,
    )
    assert any(f["finding_class"] == "METADATA_MISMATCH" and "missing" in f["message"] for f in b_find)


def test_ce08_runs_cooldown_by_default_without_reason(tmp_path: Path):
    repo = _init_repo(tmp_path)
    base = _git(repo, "rev-parse", "HEAD")
    lane = repo / "docs" / "lanes" / "LANE-A-TEST.md"
    lane.write_text(lane.read_text(encoding="utf-8") + "Re-edit without ref.\n", encoding="utf-8")
    head = _commit_all(repo, "quick tweak")
    findings = ce.check_ce08_one_ticket_per_builder(repo, base, head)
    assert len(findings) == 1
    assert "cooldown" in findings[0]["location"]
    head_ref = _commit_all(repo, "fix CE-02 collision") if False else None
    lane.write_text(lane.read_text(encoding="utf-8") + "Fix with ref.\n", encoding="utf-8")
    head2 = _commit_all(repo, "fix failing CE-02")
    assert ce.check_ce08_one_ticket_per_builder(repo, head, head2) == []


# --- CE-09 tests ---


def _write_valid_protagonist(root: Path, *, arms=2, dof=6, form_factor="bipedal humanoid", arm_slots=None):
    (root / "assets").mkdir(parents=True, exist_ok=True)
    (root / "data" / "schemas").mkdir(parents=True, exist_ok=True)
    schema_src = ROOT / "data" / "schemas" / "protagonist.schema.json"
    (root / "data" / "schemas" / "protagonist.schema.json").write_text(
        schema_src.read_text(encoding="utf-8"), encoding="utf-8"
    )
    if arm_slots is None:
        arm_slots = {"slot_left": "empty", "slot_right": "empty", "handedness": "1H"}
    data = {
        "form_factor": form_factor,
        "dimensions": {
            "articulated_arms": arms,
            "degrees_of_freedom_per_arm": dof,
        },
        "arm_slots": arm_slots,
    }
    (root / "assets" / "protagonist.json").write_text(
        json.dumps(data, indent=2), encoding="utf-8"
    )


def test_ce09_flags_all_banned_patterns(tmp_path: Path):
    _write_valid_protagonist(tmp_path)
    docs = tmp_path / "docs"
    docs.mkdir()
    cases = [
        ("tier0.md", "Baseline chassis is TIER_0_SPOT_PRIME here.\n"),
        ("spot.md", "Derated Spot-class walker.\n"),
        ("quad.md", "The quadruped Prime Body climbs the ridge.\n"),
        ("fourleg.md", "Servo homing across 4-leg assembly.\n"),
        ("threeleg.md", "Limping 3-leg gait activates.\n"),
        ("foreleg.md", "Damaged fore-leg actuator.\n"),
        ("rearleg.md", "Damaged rear-leg joint.\n"),
    ]
    for fname, content in cases:
        sub = tmp_path / fname.replace(".md", "")
        sub.mkdir()
        _write_valid_protagonist(sub)
        (sub / "docs").mkdir()
        (sub / "docs" / fname).write_text(content, encoding="utf-8")
        findings = ce.check_ce09_morphology(sub)
        assert any(f["rule_id"] == "CE-09" and f["blocking"] for f in findings), f"Expected CE-09 hit for {fname}"


def test_ce09_allows_aux_bot_and_flags_superseded_pairs_echo(tmp_path: Path):
    _write_valid_protagonist(tmp_path)
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "aux_ok.md").write_text(
        "Cargo haul is assisted by an auxiliary quadruped haul-bot drone.\n"
        "A companion quadruped mule carries spare batteries.\n",
        encoding="utf-8",
    )
    findings = ce.check_ce09_morphology(tmp_path)
    assert findings == []

    # Echoing banned terms inside superseded_pairs in live assets MUST fail CE-09
    bad_echo = tmp_path / "echo_case"
    bad_echo.mkdir()
    _write_valid_protagonist(bad_echo)
    prot_file = bad_echo / "assets" / "protagonist.json"
    pdata = json.loads(prot_file.read_text(encoding="utf-8"))
    pdata["superseded_pairs"] = [
        {"superseded_term": "Spot-class quadruped", "scope": "prime_body", "canonical_term": "bipedal humanoid"}
    ]
    prot_file.write_text(json.dumps(pdata, indent=2), encoding="utf-8")
    echo_findings = ce.check_ce09_morphology(bad_echo)
    assert any(f["rule_id"] == "CE-09" and f["blocking"] for f in echo_findings)


def test_ce09_fails_on_wrong_or_missing_articulated_arms(tmp_path: Path):
    _write_valid_protagonist(tmp_path, arms=4)
    findings = ce.check_ce09_morphology(tmp_path)
    assert any("articulated_arms" in f["message"] for f in findings)

    bad_dir = tmp_path / "missing_arm_slots"
    bad_dir.mkdir()
    _write_valid_protagonist(bad_dir, arm_slots={"slot_left": "empty", "slot_right": "empty", "handedness": "3H"})
    findings2 = ce.check_ce09_morphology(bad_dir)
    assert any("handedness" in f["message"] for f in findings2)
