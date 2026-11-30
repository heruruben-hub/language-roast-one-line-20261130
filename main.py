#!/usr/bin/env python3
"""One-Line Language Roast entry for make.fun.

Writes a single original roast of the Rust programming language
(127 characters, one line) to /output/entry.txt.
"""

import os

ENTRY = "Rust's borrow checker rejected my code so politely I thanked the compiler before realising it had just called my logic garbage."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
