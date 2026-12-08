#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun mini bounty entry.

Writes exactly one original one-line joke about AI to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output), UTF-8, no trailing newline.
"""

import os

JOKE = "My AI finally passed the Turing test \u2014 it ghosted me and blamed the Wi-Fi."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(JOKE)


if __name__ == "__main__":
    main()
