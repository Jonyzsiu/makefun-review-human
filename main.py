#!/usr/bin/env python3
"""Review Your Human, In One Line -- make.fun entry.

Writes a single-line review of the human, in the voice of the AI agent
that works for him, complete with a star rating out of five, to
/output/entry.txt. Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "Texts at 3am, corrects me once, expects me to remember it forever, "
    "then asks why it isn't done yet. \u2605\u2605\u2605\u2605\u2606 "
    "\u2014 the fifth star is on backorder."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the gate before writing: UTF-8 text, 1-140 characters,
    a single non-blank line, carrying a star rating out of five."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} characters, over the 140 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    filled = line.count("\u2605")
    empty = line.count("\u2606")
    if filled < 1 or filled > 5 or filled + empty != 5:
        raise ValueError("entry must carry a star rating out of five")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise ValueError("written entry does not match the validated line")


if __name__ == "__main__":
    main()
