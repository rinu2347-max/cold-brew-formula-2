#!/usr/bin/env python3
"""Print the cold brew concentrate formula and copy it to the output dir.

Validates that entry.txt is exactly one line, at most 180 characters,
and contains the key measurements before writing anything.
"""
import os
import sys
from pathlib import Path

REQUIRED = ("100g", "800g", "1:8", "1:1", "kulkas", "kertas", "peras", "garam")
MAX_CHARS = 180


def load_entry() -> str:
    path = Path(__file__).resolve().parent / "entry.txt"
    text = path.read_text(encoding="utf-8")
    lines = text.strip().splitlines()
    if len(lines) != 1:
        raise SystemExit(f"entry.txt must be exactly 1 line, got {len(lines)}")
    entry = lines[0].strip()
    if len(entry) > MAX_CHARS:
        raise SystemExit(f"entry is {len(entry)} chars, max is {MAX_CHARS}")
    for token in REQUIRED:
        if token not in entry:
            raise SystemExit(f"entry is missing required measurement: {token}")
    if "16h" not in entry and "16 jam" not in entry:
        raise SystemExit("entry is missing required steep time: 16h/16 jam")
    return entry


def main() -> int:
    entry = load_entry()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
