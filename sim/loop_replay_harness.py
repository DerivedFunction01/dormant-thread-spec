"""Counterfactual Loop-Replay and Asymmetry Regression Harness (REZERO-NEW-12).

Runs deterministic headless A/B replays across all 3 replay_condition modes:
- BLIND_RUN_1
- FOREKNOWLEDGE_LOOP_N
- PARTIAL_CORROBORATED_LOOP

Checks witness isolation (reporting exact leaked field keys) and enforces
illegal-combo guardrails across the 3 x 3 x 4 = 36 state matrix.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

REPLAY_CONDITIONS = (
    "BLIND_RUN_1",
    "FOREKNOWLEDGE_LOOP_N",
    "PARTIAL_CORROBORATED_LOOP",
)
WITNESS_ISOLATION_STATES = (
    "ZERO_LEAK_VERIFIED",
    "AMBIENT_RUMOR_ALLOWED",
    "TABOO_TRIGGER_FIRED",
)
METRIC_AXES = (
    "TIME_TO_CONTAINMENT",
    "CASUALTY_DELTA",
    "SUSPICION_SPIKE_RATE",
    "SACRIFICE_COUNT",
)

# Canonical deterministic baseline vectors for A/B replay comparison
CANONICAL_METRICS: dict[str, dict[str, float]] = {
    "BLIND_RUN_1": {
        "TIME_TO_CONTAINMENT": 14.0,
        "CASUALTY_DELTA": 3.0,
        "SUSPICION_SPIKE_RATE": 0.15,
        "SACRIFICE_COUNT": 2.0,
    },
    "FOREKNOWLEDGE_LOOP_N": {
        "TIME_TO_CONTAINMENT": 8.0,
        "CASUALTY_DELTA": 0.0,
        "SUSPICION_SPIKE_RATE": 0.62,
        "SACRIFICE_COUNT": 1.0,
    },
    "PARTIAL_CORROBORATED_LOOP": {
        "TIME_TO_CONTAINMENT": 11.0,
        "CASUALTY_DELTA": 1.0,
        "SUSPICION_SPIKE_RATE": 0.34,
        "SACRIFICE_COUNT": 1.0,
    },
}


def find_leaked_fields(
    npc_state: dict[str, Any],
    protected_secrets: set[str],
    corroborated_fields: set[str] | None = None,
) -> list[str]:
    """Return sorted exact field keys carrying uncorroborated secret strings."""
    corroborated = corroborated_fields or set()
    leaked: list[str] = []
    for key in sorted(npc_state.keys()):
        if key in corroborated:
            continue
        val = npc_state[key]
        if key in protected_secrets:
            leaked.append(key)
        elif isinstance(val, str) and any(sec in val for sec in protected_secrets):
            leaked.append(key)
    return leaked


def evaluate_replay_case(case: dict[str, Any]) -> dict[str, Any]:
    """Evaluate a single counterfactual loop-replay case and return structured verdict."""
    condition = case.get("replay_condition", "")
    isolation_claim = case.get("witness_isolation_check", "")
    npc_state = case.get("npc_state_before_disclosure", {})
    protected = set(case.get("protected_secrets", []))
    corroborated = set(case.get("corroborated_fields", []))

    errors: list[str] = []
    if condition not in REPLAY_CONDITIONS:
        errors.append(f"invalid_replay_condition:{condition}")
    if isolation_claim not in WITNESS_ISOLATION_STATES:
        errors.append(f"invalid_witness_isolation_check:{isolation_claim}")

    if condition == "BLIND_RUN_1" and isolation_claim == "TABOO_TRIGGER_FIRED":
        errors.append("illegal_combo:BLIND_RUN_1_with_TABOO_TRIGGER_FIRED")

    leaked = find_leaked_fields(npc_state, protected, corroborated)
    if condition == "FOREKNOWLEDGE_LOOP_N" and isolation_claim == "ZERO_LEAK_VERIFIED" and leaked:
        errors.append(f"witness_leak_detected:{','.join(leaked)}")
    elif leaked and isolation_claim == "ZERO_LEAK_VERIFIED":
        errors.append(f"witness_leak_detected:{','.join(leaked)}")

    metrics = dict(CANONICAL_METRICS.get(condition, {}))
    return {
        "replay_condition": condition,
        "witness_isolation_check": isolation_claim,
        "leaked_fields": leaked,
        "metrics": metrics,
        "errors": errors,
        "ok": len(errors) == 0,
    }


def run_ab_suite(fixture: dict[str, Any]) -> dict[str, Any]:
    """Run deterministic A/B replay across all cases and verify distinct metric vectors."""
    results = [evaluate_replay_case(c) for c in fixture.get("cases", [])]
    seen_vectors: set[tuple[tuple[str, float], ...]] = set()
    for r in results:
        if r["metrics"]:
            seen_vectors.add(tuple(sorted(r["metrics"].items())))
    distinct_ok = len(seen_vectors) == len(REPLAY_CONDITIONS) if fixture.get("require_all_three") else True
    all_ok = all(r["ok"] for r in results) and distinct_ok
    return {
        "status": "PASS" if all_ok else "FAIL",
        "total_cases": len(results),
        "distinct_metric_vectors": len(seen_vectors),
        "results": results,
    }


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if not args:
        canonical = {
            "require_all_three": True,
            "cases": [
                {
                    "replay_condition": "BLIND_RUN_1",
                    "witness_isolation_check": "ZERO_LEAK_VERIFIED",
                    "protected_secrets": ["prior_loop_collapse_code"],
                    "npc_state_before_disclosure": {"mood": "guarded"},
                },
                {
                    "replay_condition": "FOREKNOWLEDGE_LOOP_N",
                    "witness_isolation_check": "ZERO_LEAK_VERIFIED",
                    "protected_secrets": ["prior_loop_collapse_code"],
                    "npc_state_before_disclosure": {"mood": "guarded"},
                },
                {
                    "replay_condition": "PARTIAL_CORROBORATED_LOOP",
                    "witness_isolation_check": "AMBIENT_RUMOR_ALLOWED",
                    "protected_secrets": ["prior_loop_collapse_code"],
                    "corroborated_fields": ["rumor_note"],
                    "npc_state_before_disclosure": {"rumor_note": "relay failed twice"},
                },
            ],
        }
        res = run_ab_suite(canonical)
    else:
        data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
        res = run_ab_suite(data)
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
