#!/usr/bin/env python3
"""Unified read-only runner for all Dormant Thread headless checks (zero mutations)."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKS = [
    ("validate_graph", [sys.executable, "graph/validate_graph.py"]),
    ("ssot", [sys.executable, "sim/dormant_thread_ssot.py"]),
    ("dt_sim_validator", [sys.executable, "sim/dt_sim_validator.py", "--check-exit-reachability-dir", "data/slices", "--regression-set", "tests/regression_cases_offline.json"]),
    ("ast_coverage", [sys.executable, "tools/gate/check_ast_coverage.py"]),
    ("strict_guards", [sys.executable, "tools/gate/check_strict_guards.py", "--fail-on-block"]),
    ("ending_axis_independence", [sys.executable, "tools/gate/check_ending_axis_independence.py"]),
    ("no_pause_enums_L32", [sys.executable, "tools/gate/check_no_pause_enums.py"]),
    ("all_7_endings", [sys.executable, "tools/gate/check_all_7_endings.py"]),
    ("persona_depth", [sys.executable, "tools/gate/check_persona_depth.py"]),
    ("storyline_craft", [sys.executable, "tools/gate/check_storyline_craft.py"]),
    ("slice_integrity", [sys.executable, "tools/gate/check_slice_integrity.py"]),
    ("quest_web_positive", [sys.executable, "tools/gate/check_quest_web_positive.py"]),
    ("locked_rulings", [sys.executable, "tools/gate/check_locked_rulings.py"]),
    ("multiturn_traversal", [sys.executable, "tools/gate/check_multiturn_traversal.py"]),
    ("entity_uniqueness", [sys.executable, "tools/gate/check_entity_uniqueness.py"]),
    ("dialogue_voice_subtext", [sys.executable, "tools/gate/check_dialogue_voice_subtext.py"]),
    ("emotional_moral_stakes", [sys.executable, "tools/gate/check_emotional_moral_stakes.py"]),
    ("foreshadowing_payoff", [sys.executable, "tools/gate/check_foreshadowing_payoff.py"]),
    ("env_storytelling", [sys.executable, "tools/gate/check_env_storytelling.py"]),
    ("epistemic_conflicts", [sys.executable, "tools/gate/check_epistemic_conflicts.py"]),
    ("ending_distinctness", [sys.executable, "tools/gate/check_ending_distinctness.py"]),
]

def main() -> int:
    results = []
    failed = 0
    for name, cmd in CHECKS:
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        ok = proc.returncode == 0
        if not ok:
            failed += 1
        results.append({"check": name, "exit_code": proc.returncode, "status": "PASS" if ok else "FAIL"})
    print(json.dumps({"total": len(CHECKS), "passed": len(CHECKS) - failed, "failed": failed, "results": results}, indent=2))
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
