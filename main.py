#!/usr/bin/env python3
"""Publish the 4 December 2026 world-news image.

The artwork itself is a fixed file, ``entry.png``, shipped next to this
program.  This script does one small job: it copies that file, byte for
byte, into the directory named by ``MAKEFUN_OUTPUT_DIR`` (``/output`` when
the variable is not set) and then prints a quick sanity report about the
copy -- its size, its PNG signature, and the width and height stored in
its IHDR chunk -- so a reader can see at a glance that the output is a
real, well-formed image.
"""

import os
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def read_png_dimensions(blob: bytes) -> tuple[int, int] | None:
    """Return (width, height) from the IHDR chunk, or None if absent."""
    if not blob.startswith(PNG_MAGIC):
        return None
    # IHDR chunk: 4-byte length, 4-byte type, then 13 bytes of data whose
    # first eight bytes are width and height, big-endian.
    if len(blob) < 33 or blob[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1

    payload = source.read_bytes()
    if not payload:
        print(f"error: {source} is empty", file=sys.stderr)
        return 1
    if not payload.startswith(PNG_MAGIC):
        print(f"error: {source} is not a PNG file", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(payload)
    print(f"wrote {target} ({len(payload)} bytes)")

    # Read the copy back and confirm it is exactly what we wrote.
    written = target.read_bytes()
    if written != payload:
        print(f"error: {target} does not match {source}", file=sys.stderr)
        return 1
    print("copy verified: output bytes match the source")

    dims = read_png_dimensions(payload)
    signature_ok = payload.startswith(PNG_MAGIC)

    print(f"PNG signature: {'ok' if signature_ok else 'BAD'}")
    if dims is None:
        print("dimensions: unreadable (no valid IHDR chunk)", file=sys.stderr)
    else:
        print(f"dimensions: {dims[0]}x{dims[1]}")

    oversized = len(payload) > MAX_BYTES
    too_wide = dims is not None and (dims[0] > MAX_SIDE or dims[1] > MAX_SIDE)
    if oversized:
        print(
            f"warning: file is {len(payload)} bytes, over the "
            f"{MAX_BYTES}-byte limit",
            file=sys.stderr,
        )
    if too_wide:
        print(
            f"warning: dimensions {dims[0]}x{dims[1]} exceed the "
            f"{MAX_SIDE}px limit",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
