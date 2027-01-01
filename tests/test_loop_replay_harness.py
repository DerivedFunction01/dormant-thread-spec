import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from sim.loop_replay_harness import (
    CANONICAL_METRICS,
    evaluate_replay_case,
    run_ab_suite,
)


class TestLoopReplayHarness(unittest.TestCase):
    def test_canonical_cli_passes_zero_leaks(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "sim" / "loop_replay_harness.py")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["status"], "PASS")
        self.assertEqual(data["distinct_metric_vectors"], 3)

    def test_distinct_metric_vectors_across_all_conditions(self) -> None:
        vecs = {tuple(sorted(v.items())) for v in CANONICAL_METRICS.values()}
        self.assertEqual(len(vecs), 3)

    def test_injected_leak_fails_nonzero_with_exact_key(self) -> None:
        fixture = {
            "require_all_three": False,
            "cases": [
                {
                    "replay_condition": "FOREKNOWLEDGE_LOOP_N",
                    "witness_isolation_check": "ZERO_LEAK_VERIFIED",
                    "protected_secrets": ["prior_loop_collapse_code"],
                    "npc_state_before_disclosure": {
                        "mood": "suspicious",
                        "leaked_whisper": "heard prior_loop_collapse_code",
                    },
                }
            ],
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
            json.dump(fixture, tf)
            tpath = Path(tf.name)
        try:
            proc = subprocess.run(
                [sys.executable, str(ROOT / "sim" / "loop_replay_harness.py"), str(tpath)],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(proc.returncode, 0)
            data = json.loads(proc.stdout)
            self.assertEqual(data["status"], "FAIL")
            self.assertEqual(data["results"][0]["leaked_fields"], ["leaked_whisper"])
        finally:
            tpath.unlink(missing_ok=True)

    def test_blind_run_rejects_taboo_trigger(self) -> None:
        res = evaluate_replay_case(
            {
                "replay_condition": "BLIND_RUN_1",
                "witness_isolation_check": "TABOO_TRIGGER_FIRED",
                "npc_state_before_disclosure": {},
            }
        )
        self.assertFalse(res["ok"])
        self.assertIn("illegal_combo:BLIND_RUN_1_with_TABOO_TRIGGER_FIRED", res["errors"])


if __name__ == "__main__":
    unittest.main()
