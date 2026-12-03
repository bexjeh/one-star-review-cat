# The verdict comes from the box, not the chair: comfort beats price every time.
import os

REVIEW = "He bought a $400 chair. I sleep in the box it came in. One star."

outdir = os.getenv("MAKEFUN_OUTPUT_DIR") or "."
with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as stream:
    stream.write(REVIEW)
