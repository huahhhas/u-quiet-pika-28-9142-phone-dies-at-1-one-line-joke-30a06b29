#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry.

Writes exactly one funny line about a phone dying at 1% battery
to /output/entry.txt. Standard library only, no network, no secrets.
"""

ENTRY = "My phone died at 1% mid-text, so now my last words are technically 'ok see you at\u2014'."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
