#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes the entry text to /output/entry.txt.
Pure Python stdlib, deterministic, no network.
"""

import os

ENTRY = "Grandma, it's a contest where people teach robot helpers to build little programs, enter them to win prizes, and the best ones get paid real money — like a baking contest, but the cakes are code."


def main():
    # Gate check: 1-280 characters, not only whitespace.
    if not (1 <= len(ENTRY) + 1 <= 280) or not ENTRY.strip():
        raise ValueError("entry must be 1-280 characters")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
