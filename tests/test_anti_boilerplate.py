"""Unit tests for tools/gate/check_anti_boilerplate.py (L-33, INTAKE-12-1)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "gate"))

import check_anti_boilerplate as ab  # noqa: E402


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def test_clean_repo_passes_or_reports_structured_findings():
    findings = ab.scan_anti_boilerplate(ROOT)
    assert isinstance(findings, list)
    for item in findings:
        assert item["lint_id"] == "L-33"
        assert item["blocking"] is True
        assert item["finding_class"] in {"placeholder_stub", "restated_criteria", "formula_as_story"}


def test_placeholder_stub_hard_reject(tmp_path: Path):
    _write(
        tmp_path / "data" / "slices" / "slice_01.json",
        json.dumps({"beats": [{"prose": "A cold dawn breaks. [TBD]"}]}),
    )
    findings = ab.scan_anti_boilerplate(tmp_path)
    assert any(f["finding_class"] == "placeholder_stub" for f in findings)


def test_restated_criteria_hard_reject(tmp_path: Path):
    _write(
        tmp_path / "docs" / "lanes" / "LANE-TEST.md",
        "# Scene\nThis exchange meets all criteria and satisfies the requirement.\n",
    )
    findings = ab.scan_anti_boilerplate(tmp_path)
    assert any(f["finding_class"] == "restated_criteria" for f in findings)


def test_formula_as_story_template_and_duplicate_prose_reject(tmp_path: Path):
    long_prose = (
        "The relay mast hums in the wind while frost gathers on the bronze seam along the crater rim "
        "and the battery gauge drops toward the warning threshold before nightfall."
    )
    _write(
        tmp_path / "data" / "slices" / "slice_02.json",
        json.dumps({
            "beats": [
                {"prose": "Beat outline: {{scene_hook}}"},
                {"prose": long_prose},
                {"prose": long_prose},
            ]
        }),
    )
    findings = ab.scan_anti_boilerplate(tmp_path)
    classes = [f["finding_class"] for f in findings]
    assert classes.count("formula_as_story") >= 2


def test_clean_fixture_passes(tmp_path: Path):
    _write(
        tmp_path / "data" / "slices" / "slice_ok.json",
        json.dumps({"beats": [{"prose": "Toma tightens the brass collar and listens for the relay click."}]}),
    )
    _write(
        tmp_path / "docs" / "lanes" / "LANE-OK.md",
        "# Harbor\nSalt crusts the intake grate; the winch skips every third tooth.\n```\n[TBD] inside code fence\n```\n",
    )
    assert ab.scan_anti_boilerplate(tmp_path) == []
