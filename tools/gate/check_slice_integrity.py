#!/usr/bin/env python3
"""Read-only probe checking narrative slices and bible files for presence, byte counts, and zero banned separators."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGETS = sorted(list((ROOT / "data" / "slices").glob("*.md")) + list((ROOT / "data" / "slices").glob("*.json")) + list((ROOT / "docs" / "narrative_bible").glob("*.md")))
BANNED = [("\u2014", "em_dash"), ("\u2013", "en_dash"), ("\u00b7", "middot"), ("|", "pipe")]

def main() -> int:
    files = []
    banned_hits = []
    for p in TARGETS:
        txt = p.read_text(encoding="utf-8")
        rel = str(p.relative_to(ROOT))
        hits = [name for ch, name in BANNED if ch in txt]
        if hits:
            banned_hits.append({"file": rel, "banned": hits})
        files.append({"file": rel, "bytes": len(txt.encode("utf-8")), "banned_count": len(hits)})
    ok = len(files) >= 4 and len(banned_hits) == 0
    print(json.dumps({
        "files_checked": len(files),
        "total_bytes": sum(f["bytes"] for f in files),
        "banned_separator_files": banned_hits,
        "status": "PASS" if ok else "FAIL",
    }, indent=2))
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
