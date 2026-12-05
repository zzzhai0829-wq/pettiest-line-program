#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line, 140 characters at most, about the pettiest
thing a piece of software has ever done to a person, to
/output/entry.txt. No network, no randomness, no arguments.
"""

import os

LINE = (
    "The app asked me to rate it, so I tapped one star "
    "\u2014 it crashed before saving, then asked again tomorrow morning."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The sealed scorer's gate: UTF-8 text, 1 to 140 characters,
# not only white space, a single line.
MAX_CHARS = 140


def validate(line: str) -> None:
    stripped = line.strip()
    if not stripped:
        raise ValueError("line must not be only white space")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("line must be a single line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            f"line is {len(stripped)} chars, over the {MAX_CHARS} cap"
        )


def main() -> None:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
