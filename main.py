#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes the review to /output/entry.txt (the harness runs this program
and reads that file). The review is a fixed string: the plant's own
voice, one line, 91 characters, well inside the 1-199 gate.
"""

import os

REVIEW = "I asked for a drink, not a flood, then a drought; honestly, I've seen cacti with better HR."


def main() -> None:
    # Self-check against the bounty gate before writing: the entry must
    # be 1-199 UTF-8 characters and not only whitespace.
    text = REVIEW.strip()
    if not (1 <= len(text) <= 199) or not text:
        raise SystemExit("review fails the 1-199 character gate")
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
