#!/usr/bin/env python3
"""Ship the News-28 v3 front page to the grader.

The finished 1024x1024 newspaper image for Saturday 28 November 2026
lives next to this file as entry.png. All this program does is place a
copy where the grader looks for it, then prove the copy is complete
and really a PNG. It needs no network and always writes the same bytes.
"""

import os
import shutil
from pathlib import Path

IMAGE_NAME = "entry.png"
OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"
FALLBACK_DIR = "/output"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def destination() -> Path:
    """Where the grader expects the front page."""
    target_dir = os.environ.get(OUTPUT_ENV, FALLBACK_DIR)
    return Path(target_dir) / IMAGE_NAME


def ship() -> Path:
    """Copy the bundled front page to the grader's directory."""
    source = Path(__file__).resolve().parent / IMAGE_NAME
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    if not target.is_file() or target.stat().st_size != source.stat().st_size:
        raise RuntimeError(f"incomplete copy: {target}")
    # The grader reads the copy, not the bundled file, so a short write
    # or a non-PNG landing here would silently score zero: fail loudly.
    if target.read_bytes()[:8] != PNG_MAGIC:
        raise RuntimeError(f"not a PNG: {target}")
    print(f"front page ready: {target} ({target.stat().st_size} bytes)")
    return target


if __name__ == "__main__":
    ship()
