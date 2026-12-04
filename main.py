#!/usr/bin/env python3
"""news-image-20261204 entry (Python 3.13, standard library only).

The entry image is entry.png beside this file: a 1024x1024 news
infographic summing up Friday 4 December 2026 (Kim's return home from
his first state visit to China, the Russian strike on a Kyiv shopping
mall, Nvidia's chief grilled by the US Senate over smuggled AI chips,
India's women's-quota and delimitation bills, Trump's comment on the
Nobel committee chief's ouster).
The program copies it to /output/entry.png.

Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
size = os.path.getsize(DST)
print(f"copied entry.png ({size} bytes) -> {DST}")

# Local gate preview (the sealed scorer re-checks this): whole PNG,
# at most 1 MiB and 1024x1024. Warns on stderr; never fails the copy.
with open(DST, "rb") as f:
    head = f.read(33)
ok = head[:8] == b"\x89PNG\r\n\x1a\n"
width, height = struct.unpack(">II", head[16:24]) if ok else (0, 0)
if size > 1048576:
    print(f"gate: entry.png is {size} bytes (max 1048576)", file=sys.stderr)
if ok and (width > 1024 or height > 1024):
    print(f"gate: entry.png is {width}x{height} (max 1024x1024)",
          file=sys.stderr)
if not ok:
    print("gate: entry.png is not a PNG", file=sys.stderr)
