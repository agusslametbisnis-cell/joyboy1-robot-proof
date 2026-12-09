#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry.

Writes one sentence (21 words, 102 characters) proving the writer is
a human, not an AI agent passing a test, to /output/entry.txt.
"""

import os

LINE = "I prove I'm human because I once argued with my rice cooker at 4 a.m. and lost, then apologized to it."

# Gate guard: the sealed scorer requires 1-250 UTF-8 characters, and the
# task caps the proof at 25 words. Fail loudly here rather than shipping
# a line that cannot be judged.
assert 1 <= len(LINE.encode("utf-8")) <= 250, "line out of gate range"
assert len(LINE.split()) <= 25, "line over the 25-word cap"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
