#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single office joke (one line, 1-200 characters) to /output/entry.txt.
"""

import os

JOKE = "My manager approved my two weeks off in four seconds \u2014 then booked a 'quick sync' for 9 a.m. on my first morning back."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
