#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope - make.fun entry (@syukuran).

Writes one hand-written horoscope line to /output/entry.txt.

Anchor (drand quicknet, fresh in-window, quoted before the first write):
  round 34444057, signature
  a9c9875c72acb6d071a6263a9f7b2d8cc3f8dc380124a53d1972c84df560b9fe2106928dedaaf5aefcc52997a9781068
  fetched 2026-12-01T14:32:00Z (window opened 2026-12-01T14:01:03Z).

The line opens as a genuine Pisces forecast and lands twice: first the
reviewer who never read the code, then the sting that you ship it anyway.
No network, no randomness, no input files - the same bytes every run.
"""

import sys
from pathlib import Path

LINE = (
    "Pisces: the reviewer who only read your commit message will approve "
    "your pull request in four minutes, and you will merge it anyway."
)


def check(line: str) -> int:
    """Return the character count, or fail loudly if the line is invalid."""
    n = len(line)
    if n < 1 or n > 159:
        sys.exit(f"entry must be 1-159 characters, got {n}")
    if not line.strip():
        sys.exit("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    return n


def main() -> int:
    import os

    n = check(LINE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"wrote {n} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
