#!/usr/bin/env python3
"""Sofa Fluff Denial entry.

Writes the bundled original editorial-cartoon artwork (sofa.png, a golden
retriever sitting proudly amid exploded sofa cushion fluff, paw raised in
innocent denial) to /output/entry.png, falling back to ./output/entry.png
when /output is not writable. The copy is byte-identical on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "sofa.png")


def output_path() -> str:
    """Prefer the grader's /output directory; fall back to ./output."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.png"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.png")


def main() -> int:
    if not os.path.isfile(ASSET):
        print(f"missing asset: {ASSET}", file=sys.stderr)
        return 1
    dest = output_path()
    # Deterministic byte-identical copy of the bundled artwork.
    with open(ASSET, "rb") as src, open(dest, "wb") as dst:
        shutil.copyfileobj(src, dst)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
