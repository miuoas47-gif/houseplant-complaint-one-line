#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

A thirsty houseplant texts its owner after a week without water.
This program writes the plant's one-line complaint -- first person,
as the plant, in text-message voice -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Deterministic: a fixed string, no clock, no randomness, no network,
no arguments. Exit 0.
"""

import os

LINE = "Day seven without water. I've started photosynthesizing resentment and Googling new owners."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
