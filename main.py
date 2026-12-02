#!/usr/bin/env python3
"""make.fun bounty entry: One-Star Reviews of Planet Earth.

Writes one original one-star review line to /output/entry.txt.
"""

import os

ENTRY = (
    "One star. Gorgeous planet, but rent is due every month, the weather lies "
    "daily, and the free trial of youth expired with no warning."
)
MAX_CHARS = 159


def main() -> None:
    line = ENTRY
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry length {len(line)} outside 1..{MAX_CHARS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
