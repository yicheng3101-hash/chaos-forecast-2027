#!/usr/bin/env python3
"""Chaos Forecast 2027 entry: one line, at most 140 characters.

Writes the forecast line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only; no third-party imports.
"""

import os

LINE = "Feb 2027: 4,000 people queue for 12 warehouse shifts; the guard shouts, 'Numbers 1 to 12, the rest go home again.'"


def main():
    # Bounty rule: a single line, at most 140 characters.
    line = LINE.strip()
    if len(line) > 140:
        raise ValueError("entry line exceeds 140 characters: %d" % len(line))
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
