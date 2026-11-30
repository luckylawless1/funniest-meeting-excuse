#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting - make.fun entry.

Emits exactly one excuse line to /output/entry.txt, the only file the
sealed gate scorer reads. Pure standard library, deterministic, offline.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

# The excuse: a cat on a keyboard is the oldest true detail in remote
# work; the twist is that the invite now legally belongs to the cat.
EXCUSE = (
    "I'll have to miss the meeting — my cat sat on my keyboard and "
    "accepted the invite herself, and apparently only she can decline it."
)

MAX_CHARS = 140


def render() -> str:
    """Return the entry text, checked against the gate before writing."""
    text = EXCUSE.strip()
    if not text:
        raise ValueError("entry would be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> int:
    text = render()
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
