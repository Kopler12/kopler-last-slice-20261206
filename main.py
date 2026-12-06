#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single one-liner, spoken by the last slice of pizza left in the
box that nobody took, to /output/entry.txt. Deterministic: the line is
fixed, and a self-check enforces the competition gate (1-140 chars).
"""

import os

ENTRY = (
    "I've been in this box since 8 p.m. watching the lid close like a "
    "coffin \u2014 and the fridge light just came on to see if I'm still "
    "breathing."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-140")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
