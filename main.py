#!/usr/bin/env python3
"""Write Santa's one-line excuse for the wrong gift to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Ho ho\u2014sorry! Dasher sneezed at 30,000 feet, 400 gift labels blew off, "
    "and by chimney-light I grabbed the wrong box: enjoy Grandma's dentures!"
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
