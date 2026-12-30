#!/usr/bin/env python3
"""PROP-CHK-08 locked-rulings compliance probe (INTAKE-11-9)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def load_text(rel: str) -> str:
    p = ROOT / rel
    return p.read_text(encoding="utf-8").lower() if p.exists() else ""

def main() -> int:
    protag = load_text("assets/protagonist.json")
    consts = load_text("assets/constants.json")
    ssot = load_text("sim/dormant_thread_ssot.py")
    graph = load_text("graph/storyline.json")
    corpus = "\n".join([protag, consts, ssot, graph])

    checks = {
        "humanoid_two_arm_body": ("arm" in protag or "arm" in consts or "humanoid" in protag or "two_arm" in ssot),
        "mana_immunity_option3": ("mana" in corpus and ("immun" in corpus or "option_3" in corpus or "option 3" in corpus)),
        "mana_pack_tradeoff": ("pack" in corpus and "mana" in corpus),
        "non_lethal_bypass": ("non_lethal" in corpus or "non-lethal" in corpus or "bypass" in corpus),
        "slam_rsi_loops": ("slam" in corpus or "rsi" in corpus),
    }
    passed = sum(1 for v in checks.values() if v)
    ok = passed >= 4
    print(json.dumps({
        "rulings_checked": len(checks),
        "rulings_present": passed,
        "results": checks,
        "status": "PASS" if ok else "FAIL",
    }, indent=2))
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
