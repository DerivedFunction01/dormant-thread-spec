import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sim"))

from tick_progression_check import check_tick_progression


class TestTickProgressionCheck(unittest.TestCase):
    def test_valid_sequence(self):
        rows = [
            {"tick": 0, "time_s": 0.0, "metrics": {"hp": 100}},
            {"tick": 1, "time_s": 0.5, "metrics": {"hp": 99}},
            {"tick": 2, "time_s": 1.5, "metrics": {"hp": 98}},
        ]
        res = check_tick_progression(rows, max_dt=2.0)
        self.assertTrue(res["ok"])
        self.assertEqual(res["tick_count"], 3)

    def test_rejects_backwards_tick(self):
        rows = [
            {"tick": 2, "time_s": 1.0},
            {"tick": 2, "time_s": 2.0},
        ]
        res = check_tick_progression(rows)
        self.assertFalse(res["ok"])
        self.assertTrue(any("non-monotonic" in e for e in res["errors"]))

    def test_rejects_excessive_dt(self):
        rows = [
            {"tick": 0, "time_s": 0.0},
            {"tick": 1, "time_s": 25.0},
        ]
        res = check_tick_progression(rows, max_dt=10.0)
        self.assertFalse(res["ok"])
        self.assertTrue(any("exceeds max_dt" in e for e in res["errors"]))

    def test_rejects_non_finite_metric(self):
        rows = [
            {"tick": 0, "time_s": 0.0, "metrics": {"temp": float("nan")}},
        ]
        res = check_tick_progression(rows)
        self.assertFalse(res["ok"])
        self.assertTrue(any("non-finite" in e for e in res["errors"]))


if __name__ == "__main__":
    unittest.main()
