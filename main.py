#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry.

Writes exactly one funny line about a phone dying at 1% battery
to /output/entry.txt. Standard library only, no network, no secrets.
"""

import os

ENTRY = "My phone died at 1% mid-text, so now my last words are technically 'ok see you at\u2014'."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not ENTRY:
        raise ValueError("entry must not be empty")
    if len(ENTRY) > 140:
        raise ValueError(f"entry is {len(ENTRY)} chars, exceeds 140-char limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
