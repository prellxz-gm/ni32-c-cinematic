#!/usr/bin/env python3
"""Entry point for news-image-20261205 (ni32-C, Cinematic News Chronicle).

Copies the pre-rendered front page (assets/entry.png, drawn at build time
with Pillow from build_entry.py) to the grader output directory.

Standard library only; no network. The output directory is created if
missing (mkdir only -- never removes anything under /output).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(SRC, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise ValueError("assets/entry.png is not a PNG file")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
