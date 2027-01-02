#!/usr/bin/env python3
"""Deterministic simulation tick-progression invariant checker (DA-SIM-TICK-01).

Verifies that tick sequences advance monotonically with bounded delta steps,
positive clock progression, and finite resource states across replay runs.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any


def check_tick_progression(
    ticks: list[dict[str, Any]],
    max_dt: float = 10.0,
) -> dict[str, Any]:
    """Validate tick ordering, bounded step delta, and finite numeric fields."""
    errors: list[str] = []
    if not ticks:
        return {"ok": False, "tick_count": 0, "errors": ["empty tick sequence"]}

    prev_idx = None
    prev_time = None
    for pos, row in enumerate(ticks):
        idx = row.get("tick")
        t = row.get("time_s")
        if not isinstance(idx, int) or isinstance(idx, bool):
            errors.append(f"pos {pos}: tick index must be int")
            continue
        if not isinstance(t, (int, float)) or isinstance(t, bool) or not math.isfinite(t):
            errors.append(f"tick {idx}: time_s must be finite number")
            continue
        if prev_idx is not None and idx <= prev_idx:
            errors.append(f"pos {pos}: non-monotonic tick index {idx} <= {prev_idx}")
        if prev_time is not None:
            dt = t - prev_time
            if dt <= 0:
                errors.append(f"tick {idx}: non-positive dt {dt}")
            elif dt > max_dt:
                errors.append(f"tick {idx}: dt {dt} exceeds max_dt {max_dt}")
        for key, val in row.get("metrics", {}).items():
            if isinstance(val, (int, float)) and not isinstance(val, bool) and not math.isfinite(val):
                errors.append(f"tick {idx}: non-finite metric {key}")
        prev_idx = idx
        prev_time = t

    return {"ok": len(errors) == 0, "tick_count": len(ticks), "errors": errors}


def main() -> int:
    sample = [
        {"tick": 0, "time_s": 0.0, "metrics": {"integrity": 1.0, "battery": 1.0}},
        {"tick": 1, "time_s": 1.0, "metrics": {"integrity": 0.99, "battery": 0.97}},
        {"tick": 2, "time_s": 2.0, "metrics": {"integrity": 0.98, "battery": 0.94}},
    ]
    res = check_tick_progression(sample)
    print(json.dumps(res, indent=2))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
