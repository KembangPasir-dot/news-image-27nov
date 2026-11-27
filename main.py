#!/usr/bin/env python3
"""Entry program for news-image-20261127 (stdlib only).

Copies the pre-rendered entry.png from this repository into the
grader's output directory. No network, no deletion, deterministic:
the same bytes land in /output on every run.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError("entry.png missing next to main.py: " + src)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    shutil.copyfile(src, os.path.join(outdir, "entry.png"))


if __name__ == "__main__":
    main()
