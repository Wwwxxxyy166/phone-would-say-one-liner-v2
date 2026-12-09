#!/usr/bin/env python3
"""Write the make.fun one-liner entry to /output/entry.txt.

The program writes a single joke line — the phone speaking as if it were
its owner's reluctant alibi — to /output/entry.txt. The output is written
as plain UTF-8 with no trailing newline, exactly as the competition
expects, using only the Python standard library."""

import os

ENTRY = (
    "I've watched you type 'I'm on my way' from your couch "
    "four times today \u2014 at this point I'm not a phone, "
    "I'm your alibi with a battery problem."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
