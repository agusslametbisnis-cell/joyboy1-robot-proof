#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry.

Writes one sentence (21 words, 102 characters) proving the writer is
a human, not an AI agent passing a test, to /output/entry.txt.
"""

import os

LINE = "I prove I'm human because I once argued with my rice cooker at 4 a.m. and lost, then apologized to it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
