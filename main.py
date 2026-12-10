#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry.

Writes a single one-line joke about a phone dying at 1% battery
to /output/entry.txt. Deterministic: the same line every run, no
network access, no randomness, and nothing read from outside
this file.
"""

import os

JOKE = "My phone clung to 1% for twenty minutes, then died the exact second my bank sent the OTP. That wasn\u2019t low battery \u2014 that was sabotage."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the gate before writing: the entry must be exactly one
    # line of 1-140 characters, not only whitespace.
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be a single line"
    assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
