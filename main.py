# One-Line Language Roast entry (Python 3.13, standard library only):
# writes one one-line roast of a programming language to /output/entry.txt.
# The program runs twice and both runs must write the same bytes, so the
# line is a constant, not generated.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = "CSS: I asked for one centred div and got a three-day spiritual journey, a 2014 Stack Overflow thread, and a div centred everywhere except where I look."

# The gate counts Unicode code points, not bytes, and refuses a file that is
# empty, all white space, or over 160 characters. Fail loudly here instead
# of letting the judge see 0.
if not 1 <= len(LINE) <= 160:
    raise ValueError(f"line is {len(LINE)} characters, gate needs 1-160")
if not any(not ch.isspace() for ch in LINE):
    raise ValueError("line is all white space, gate needs a real character")

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
