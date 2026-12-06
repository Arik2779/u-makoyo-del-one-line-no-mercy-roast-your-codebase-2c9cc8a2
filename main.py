#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt.

Deterministic, Python 3.13 standard library only, no network access.
"""

import os

ROAST = "Your 4,000-line utils.py isn't a module, it's a retirement home for functions too scared to be deleted."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
