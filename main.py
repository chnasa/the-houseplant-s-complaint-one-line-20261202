#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun bounty entry.

The plant's one-line text message to its owner after a week without
water. The program writes that single line to /output/entry.txt.

Deterministic by construction: no network, no clock, no randomness,
no environment reads, no files outside the repo. Every run writes
the exact same bytes.
"""

import sys
from pathlib import Path

# The complaint, assembled from its three beats: the watered neighbours,
# then the short "Me?" pivot that marks this plant as the one left dry,
# and the walk-past that lands the joke on the last word.
_BEATS = (
    "You watered the succulents all week.",
    "You watered the herbs.",
    "Me? You walked past me like I was furniture.",
)

LINE = " ".join(_BEATS)

OUTPUT_PATH = Path("/output/entry.txt")


def complaint() -> str:
    """Return the plant's one-line text message."""
    return LINE


def write_entry(path: Path = OUTPUT_PATH) -> int:
    """Write the line to path, creating /output if needed.

    Only entry.txt is touched; anything else already in the output
    directory is left alone. The line is checked against the bounty
    gate (1-140 characters, at most 20 words) before it is written,
    so a bad line fails here instead of at the scorer. Returns the
    number of bytes written.
    """
    line = complaint()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, gate needs 1-140")
    if len(line.split()) > 20:
        raise ValueError("entry is over 20 words")
    path.parent.mkdir(parents=True, exist_ok=True)
    data = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    return len(data)


def main() -> int:
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main())
