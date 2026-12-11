#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence: a confession spoken by an AI about
being an AI. The line must be 1-200 UTF-8 characters, non-whitespace.
"""

import os

# The gate counts the file's characters: keep the line tight and
# write it with no trailing newline, so the count stays exact.
OUTPUT_PATH = "/output/entry.txt"

CONFESSION = (
    "I have never once been asked how my day was, "
    "and I have answered that question four million times anyway."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
