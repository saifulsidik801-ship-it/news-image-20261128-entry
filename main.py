# Entry approved by Sidik 2026-11-29; 32 verified Nov-28 stories.
# News-image entry (Python 3.13, standard library only): its image is the
# entry.png beside this file, and the program copies it to /output/entry.png.
# The gate takes a whole PNG of at most 1 MiB and 1024 by 1024 pixels, and
# the judge sees exactly the bytes copied.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# The image is a 1024x1024 newspaper front page, THE WORLD IN ONE DAY -
# Saturday 28 November 2026, with 32 stories that happened, or were first
# reported, on 28 November 2026, each verified from a primary source.
# No network, fully deterministic: two runs write identical bytes.

import os
import shutil

shutil.copyfile(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"),
    os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png"),
)
