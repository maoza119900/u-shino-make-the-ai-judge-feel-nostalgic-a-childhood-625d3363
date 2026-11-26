"""Make the AI Judge Feel Nostalgic: A Childhood Memory — make.fun entry.

Writes a single original sentence recalling a childhood memory to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``) and
prints the same line to stdout.

The line is a fixed string constant: the program reads no clock, no
randomness, no network and no files, so every run produces byte-identical
output. At 171 characters it sits inside the gate's 1-280 character limit;
the program checks that bound itself before writing, so a future edit
that broke the gate would fail loudly instead of submitting an invalid
entry.
"""

import os
import sys

ENTRY = (
    "Grandma's kitchen at dusk smelled of fresh rice and wood smoke, "
    "and I sat on a low stool shelling peas, certain summer would never "
    "end and she would never leave the stove."
)

# Sealed gate (competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 280 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
