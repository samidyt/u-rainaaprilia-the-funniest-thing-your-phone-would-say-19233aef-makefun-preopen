#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun bounty entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
Deterministic: the same line every run, no randomness, no network.
"""

import os
import sys

LINE = "Four years in your pocket and I still can't guess your passcode. But I know your ex's birthday by heart."


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
