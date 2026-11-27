#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261127.

Copies the pre-rendered entry image (entry.png, drawn by draw.py from
verified news of Friday 27 November 2026) to the output directory.
Standard library only; no network; deterministic: both runs write the
same bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SRC):
        sys.exit("entry.png missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
