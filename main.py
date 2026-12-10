#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single fixed letter to /output/entry.txt.
Python 3.13, stdlib only, deterministic, no network, no files outside
the repo, no environment secrets.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you panic-sold 0.4 SOL at $112 after one red "
    "candle, then watched it climb past $180 before breakfast?\n"
    "The loss wasn't the price. It was breaking your own rule: never "
    "decide at 2 a.m. Now you sleep on every sell, write the reason "
    "down first, and let morning judge it. Don't forget that night "
    "\u2014 one red candle, one shaky thumb, one regret before dawn. "
    "Patience costs less than panic.\n"
    "\n"
    "\u2014 You, still learning"
)

MIN_LENGTH = 1
MAX_LENGTH = 500
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    length = len(LETTER)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise SystemExit(
            f"letter length {length} is outside the allowed range "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    if not LETTER.strip():
        raise SystemExit("letter must not be only whitespace")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LETTER)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LETTER:
        raise SystemExit("read-back verification failed: written text differs")
    print(f"wrote {len(written)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
