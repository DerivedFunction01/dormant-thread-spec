#!/usr/bin/env python3
"""Unit and falsification tests for tools/gate/check_no_pause_enums.py (L-32)."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "tools" / "gate" / "check_no_pause_enums.py"


class TestNoPauseEnums(unittest.TestCase):
    def _run(self, root: Path, payload: Path | None = None) -> subprocess.CompletedProcess[str]:
        cmd = [sys.executable, str(SCRIPT), "--root", str(root), "--json"]
        if payload is not None:
            cmd.extend(["--payload", str(payload)])
        return subprocess.run(cmd, capture_output=True, text=True, check=False)

    def test_clean_repo_passes(self) -> None:
        proc = self._run(REPO_ROOT)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        out = json.loads(proc.stdout)
        self.assertEqual(out["status"], "PASS")
        self.assertEqual(out["findings_count"], 0)

    def test_injected_paused_gate_open_in_ledger_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ledger").mkdir()
            (root / "ledger" / "defects.jsonl").write_text(
                json.dumps({"id": "SYN-1", "status": "PAUSED_GATE_OPEN", "owner": "systems"}) + "\n",
                encoding="utf-8",
            )
            proc = self._run(root)
            self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
            out = json.loads(proc.stdout)
            self.assertEqual(out["status"], "FAIL")
            tokens = {f["token"] for f in out["findings"]}
            self.assertIn("PAUSED_GATE_OPEN", tokens)

    def test_injected_awaiting_owner_on_ticket_fails(self) -> None:
        # A pause or awaiting-owner state recorded against a ledger ticket,
        # with no owner instruction behind it, is the manufactured-wait
        # class this check exists to convict.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ledger").mkdir()
            (root / "ledger" / "defects.jsonl").write_text(
                json.dumps({"id": "SYN-2", "state": "AWAITING_OWNER", "title": "builder ticket"}) + "\n",
                encoding="utf-8",
            )
            proc = self._run(root)
            self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
            out = json.loads(proc.stdout)
            self.assertEqual(out["status"], "FAIL")
            tokens = {f["token"] for f in out["findings"]}
            self.assertIn("AWAITING_OWNER", tokens)

    def test_founding_gate_schedule_pause_is_not_a_conviction(self) -> None:
        # The founding-gate token standing alone as a state value is
        # vocabulary, not an instruction (ADR-019: the gate is struck and
        # the referent retired): quoted in a ticket's prose it is evidence,
        # and as a whole string value in a config it is a state value.
        # Neither form is an operative pause order.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ledger").mkdir()
            (root / "ledger" / "defects.jsonl").write_text(
                json.dumps({
                    "id": "SYN-3",
                    "state": "todo",
                    "title": "bootstrap directs PAUSED_AWAITING_FOUNDING_GATE while the gate stands open",
                }) + "\n",
                encoding="utf-8",
            )
            (root / "loop").mkdir()
            (root / "loop" / "config.json").write_text(
                json.dumps({"schedules": {"state": "PAUSED_AWAITING_FOUNDING_GATE"}}),
                encoding="utf-8",
            )
            proc = self._run(root)
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            out = json.loads(proc.stdout)
            self.assertEqual(out["findings_count"], 0)

    def test_founding_gate_pause_order_in_bindings_prompt_fails(self) -> None:
        # A bootstrap prompt that orders a pause on the founding gate is a
        # living pause order on a struck gate (ADR-019), not a state value:
        # the bindings surfaces are governed operative surfaces, and the
        # token's exemption covers only the token standing alone as a
        # whole string value.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg = root / "bindings" / "gemini"
            cfg.mkdir(parents=True)
            (cfg / "schedule-config.json").write_text(
                json.dumps({"schedules": [{"bootstrap_prompt": "read the task, stay PAUSED_AWAITING_FOUNDING_GATE while any founding gate item remains open, then work"}]}),
                encoding="utf-8",
            )
            proc = self._run(root)
            self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
            out = json.loads(proc.stdout)
            self.assertIn("PAUSED_AWAITING_FOUNDING_GATE", {f["token"] for f in out["findings"]})
            (cfg / "schedule-config.json").write_text(
                json.dumps({"schedules": [{"state": "PAUSED_AWAITING_FOUNDING_GATE"}]}),
                encoding="utf-8",
            )
            proc = self._run(root)
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_injected_hold_and_waiting_gate_in_loop_config_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "loop").mkdir()
            (root / "loop" / "config.json").write_text(
                json.dumps({"dispatch": {"mode": "HOLD_REVIEW", "gate_state": "WAITING_GATE_SIGN"}}),
                encoding="utf-8",
            )
            proc = self._run(root)
            self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
            out = json.loads(proc.stdout)
            tokens = {f["token"] for f in out["findings"]}
            self.assertIn("HOLD_REVIEW", tokens)
            self.assertIn("WAITING_GATE_SIGN", tokens)

    def test_injected_frozen_enum_in_assets_fails_but_climate_band_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dims = root / "assets" / "dimensions"
            dims.mkdir(parents=True)
            (dims / "worlds.json").write_text(
                json.dumps({
                    "class_id": "worlds",
                    "axes": [{"axis_id": "climate_band", "values": ["FROZEN", "TEMPERATE"]}],
                }),
                encoding="utf-8",
            )
            proc_clean = self._run(root)
            self.assertEqual(proc_clean.returncode, 0, proc_clean.stdout + proc_clean.stderr)

            (root / "assets" / "bad_state.json").write_text(
                json.dumps({"status": "FROZEN_SLICE"}),
                encoding="utf-8",
            )
            proc_bad = self._run(root)
            self.assertEqual(proc_bad.returncode, 1, proc_bad.stdout + proc_bad.stderr)
            out = json.loads(proc_bad.stdout)
            self.assertIn("FROZEN_SLICE", {f["token"] for f in out["findings"]})

    def test_injected_paused_fail_closed_in_payload_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            payload = root / "dormant-thread-core-payload.json"
            payload.write_text(
                json.dumps({"shared": {"rules": ["Return PAUSED_FAIL_CLOSED when gated."]}}),
                encoding="utf-8",
            )
            proc = self._run(root, payload=payload)
            self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
            out = json.loads(proc.stdout)
            self.assertIn("PAUSED_FAIL_CLOSED", {f["token"] for f in out["findings"]})


if __name__ == "__main__":
    unittest.main()
