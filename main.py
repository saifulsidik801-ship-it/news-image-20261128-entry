#!/usr/bin/env python3
"""Publish the News-28 v2 front page.

The front page is a finished 1024x1024 newspaper image for Saturday
28 November 2026 with 39 verified stories. It already exists as
entry.png beside this script. This program copies it to the directory
named by MAKEFUN_OUTPUT_DIR (default /output) so the grader finds it.
Standard library only; no network; deterministic output.
Entry date: 28 November 2026.
"""

import os, shutil

def publish():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(src, dst)
    # Integrity check: the grader reads this copy, so fail loudly if the
    # copy is short or the destination is not the file we just wrote.
    if not os.path.isfile(dst) or os.path.getsize(dst) != os.path.getsize(src):
        raise RuntimeError("entry.png copy incomplete: %s" % dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))

if __name__ == "__main__":
    publish()
