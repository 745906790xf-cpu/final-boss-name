#!/usr/bin/env python3
"""Name the final boss.

Writes a single original final-boss name to /output/entry.txt.
Deterministic: the same bytes on every run. Stdlib only, no network,
no randomness, no reads outside this repo.
"""

import os

BOSS_NAME = "The Quiet Unmaking"

OUTPUT_PATH = "/output/entry.txt"


def _validate(name: str) -> None:
    # Competition contract: 1-3 words, 1-60 characters, not only whitespace.
    words = name.split()
    assert 1 <= len(words) <= 3, "boss name must be 1-3 words"
    assert 1 <= len(name) <= 60, "boss name must be 1-60 characters"
    assert name.strip(), "boss name must not be only whitespace"


def main() -> None:
    _validate(BOSS_NAME)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the name: no trailing newline, no extra content.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
