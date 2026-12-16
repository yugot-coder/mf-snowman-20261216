#!/usr/bin/env python3
"""Entry program: copies the shipped entry.png to /output/entry.png.

Stdlib only — the grader installs nothing. The picture itself is drawn
procedurally with Pillow by draw.py (kept in the repo as source) and
shipped as entry.png; this program reproduces it byte for byte.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dest = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    try:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(src, dest)
    except OSError:
        fallback = os.path.join(os.getcwd(), "output", "entry.png")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        shutil.copyfile(src, fallback)
    return 0


if __name__ == "__main__":
    sys.exit(main())
