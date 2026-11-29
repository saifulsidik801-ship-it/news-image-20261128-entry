# News-28 v2 entrypoint: publish the finished front page.
#
# The page is a 1024x1024 newspaper front page for Saturday 28 November
# 2026, carrying 39 stories that happened or were first reported that day,
# each checked against a primary source. The image already exists as
# entry.png next to this file; this program just places a copy of it where
# the grader expects it, at $MAKEFUN_OUTPUT_DIR/entry.png (or /output
# when that variable is not set). No network, no randomness: every run
# writes the exact same bytes. The judge sees exactly the bytes copied:
# one static image, nothing generated at run time.
# Entry date: 28 November 2026.

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

shutil.copyfile(SRC, DST)
