#!/usr/bin/env python3
"""Enforceable voice, dialogue-sample, and motive-vs-subtext gap check (INTAKE-12-3)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = ("voice", "motive", "subtext", "dialogue", "player_verbs")
BANNED = ("\u2014", "\u00b7", " | ")

def main() -> int:
    slices = sorted((ROOT / "data" / "slices").glob("slice_*.json"))
    failures = []
    checked = 0
    for p in slices:
        d = json.loads(p.read_text(encoding="utf-8"))
        checked += 1
        missing = [k for k in REQUIRED if k not in d or not d[k]]
        if missing:
            failures.append({"file": p.name, "error": f"missing_keys:{missing}"})
            continue
        if str(d["motive"]).strip().lower() == str(d["subtext"]).strip().lower():
            failures.append({"file": p.name, "error": "motive_equals_subtext"})
        if ":" not in str(d["dialogue"]):
            failures.append({"file": p.name, "error": "dialogue_missing_speaker_tag"})
        if not isinstance(d["player_verbs"], list) or len(d["player_verbs"]) < 3:
            failures.append({"file": p.name, "error": "insufficient_player_verbs"})
        blob = " ".join(str(d[k]) for k in REQUIRED)
        for b in BANNED:
            if b in blob:
                failures.append({"file": p.name, "error": f"banned_separator:{repr(b)}"})

    ok = checked >= 6 and len(failures) == 0
    print(json.dumps({
        "slices_checked": checked,
        "required_keys": list(REQUIRED),
        "failures": failures,
        "status": "PASS" if ok else "FAIL",
    }, indent=2))
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
