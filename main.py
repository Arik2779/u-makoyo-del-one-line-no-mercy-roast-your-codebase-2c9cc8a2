#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt.

Deterministic, Python 3.13 standard library only, no network access.
"""

import os

ROAST = "Your 4,000-line utils.py isn't a module, it's a retirement home for functions too scared to be deleted."


def validate_roast(text: str) -> None:
    """Validate the roast line against the competition's hard gate.

    Rules (checked before anything is written):
    - must not be only whitespace;
    - must be exactly one line (no newline or carriage return inside);
    - stripped text must equal the original (no leading/trailing whitespace);
    - length must be 1-180 UTF-8 characters.

    Raises SystemExit with a clear message on the first failing rule.
    """
    if not text or not text.strip():
        raise SystemExit("invalid roast: text must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("invalid roast: text must be a single line (no newline inside)")
    if text.strip() != text:
        raise SystemExit("invalid roast: text must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 180:
        raise SystemExit(
            f"invalid roast: length must be 1-180 characters, got {len(text)}"
        )


def main() -> None:
    validate_roast(ROAST)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
