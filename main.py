#!/usr/bin/env python3
"""Session-expired notice, rewritten to hurt.

Writes exactly one line (1-199 chars, UTF-8, not only whitespace)
to /output/entry.txt, then verifies the file it just wrote.
"""

import os
import sys

LINE = (
    "Your session has expired \u2014 please log in again. "
    "Your unsaved work was last seen leaving with someone "
    "who actually remembers their password."
)

MAX_CHARS = 199
OUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Gate check, mirroring the competition's own gate."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"line is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.strip() == "":
        raise ValueError("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Verify the file on disk round-trips exactly.
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    validate(written)
    if written != LINE:
        raise ValueError("written text does not match the line")
    print(f"wrote {len(LINE)} chars to {OUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
