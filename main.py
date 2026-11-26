#!/usr/bin/env python3
"""The Printer Finally Answers — writes one line to entry.txt under
MAKEFUN_OUTPUT_DIR.

Stdlib only. Deterministic: the same line every run.
"""

import os
from pathlib import Path

# Draft flaw: a Monday joke is a recycled complaint in a human voice,
# with none of the machine's flat, sheet-counting logic.
# Revision fix: translate the cryptic error code the way only the
# printer would — a weary tally of pages, and of being hit.
line = "Error 49 isn't cryptic: it means I've printed 48,213 pages for people who hit me when I ask for a break."


def main() -> None:
    assert line.strip(), "entry must not be blank"
    assert 1 <= len(line) <= 240, f"entry is {len(line)} chars, gate is 1-240"
    assert "\n" not in line and "\r" not in line, "entry must be one line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
