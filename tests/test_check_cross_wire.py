import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "tools" / "gate" / "check_cross_wire.py"


class TestCheckCrossWire(unittest.TestCase):
    def _write_fixture(self, root: Path, *, wire_fauna: bool, wire_discovery: bool) -> None:
        (root / "assets" / "coverage").mkdir(parents=True)
        (root / "data" / "slices").mkdir(parents=True)
        (root / "graph").mkdir(parents=True)

        bestiary = {
            "class_id": "bestiary",
            "cells": [
                {
                    "cell": {"biome": "TEMPERATE"},
                    "state": "covered",
                    "offscreen_goal": "Track fauna B-01 movement.",
                }
            ],
        }
        (root / "assets" / "coverage" / "bestiary.json").write_text(
            json.dumps(bestiary), encoding="utf-8"
        )

        slice_payload = {
            "slice_id": "SLICE_FIXTURE",
            "entities": ["B-01", "TECH-01"] if wire_fauna else ["TECH-01"],
        }
        (root / "data" / "slices" / "slice_01_act1_opening.json").write_text(
            json.dumps(slice_payload), encoding="utf-8"
        )

        graph = {
            "tech_tree_graph": {
                "nodes": [{"id": "TECH-01"}],
            }
        }
        (root / "graph" / "storyline.json").write_text(
            json.dumps(graph), encoding="utf-8"
        )

        disc = {
            "slots": [
                {
                    "id": "DISC-01",
                    "status": "authored" if wire_discovery else "empty",
                }
            ]
        }
        (root / "assets" / "coverage" / "discovery_slots.json").write_text(
            json.dumps(disc), encoding="utf-8"
        )

    def test_wired_fixture_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_fixture(root, wire_fauna=True, wire_discovery=True)
            proc = subprocess.run(
                [sys.executable, str(SCRIPT), "--root", str(root)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            self.assertEqual(proc.stdout.strip(), "")

    def test_unwired_fixture_fails_strict_and_reports_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_fixture(root, wire_fauna=False, wire_discovery=False)
            strict = subprocess.run(
                [sys.executable, str(SCRIPT), "--root", str(root)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(strict.returncode, 1)
            self.assertIn("XWIRE-FAUNA", strict.stdout)
            self.assertIn("B-01", strict.stdout)
            self.assertIn("XWIRE-DISCOVERY", strict.stdout)
            self.assertIn("DISC-01", strict.stdout)

            report = subprocess.run(
                [sys.executable, str(SCRIPT), "--root", str(root), "--report-only"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(report.returncode, 0)
            self.assertIn("XWIRE-FAUNA", report.stdout)

    def test_live_repo_report_only_runs_cleanly(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(REPO_ROOT), "--report-only"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)


if __name__ == "__main__":
    unittest.main()
