#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun bounty entry.

Writes one line, the note a neglected houseplant leaves for the person
who forgot to water it, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same line on every run. Python 3.13 stdlib only.
"""

import os
import sys

LINE = "No rush \u2014 I'll just keep dropping leaves until you remember the watering can exists."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
