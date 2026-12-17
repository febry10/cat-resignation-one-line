#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

A house cat formally resigns from its job of living with its human.
The program writes a single resignation line (at most 25 words, one
line, 1-200 characters) to /output/entry.txt, per the program/v1
harness contract.

The line is a note left on the kitchen counter: a coolly polite final
memo that treats litter duty and 6 a.m. yowling as the terms of
employment, in deadpan corporate register.
"""

import os

LETTER = (
    "Effective immediately, I resign as Resident Cat: "
    "the litter box was last cleaned Tuesday, "
    "and nobody thanked me for the 6 a.m. yowling."
)

OUTPUT_PATH = "/output/entry.txt"


def _validate(text: str) -> None:
    """Defensive guard: the entry must satisfy the sealed gate.

    One line, at most 25 words, 1-200 UTF-8 characters, not only
    whitespace. Raises before anything is written if the text ever
    drifts out of contract.
    """
    if not text or not text.strip():
        raise ValueError("letter must not be empty or whitespace-only")
    if text.strip() != text:
        raise ValueError("letter must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("letter must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("letter must not contain control characters")
    if len(text) > 200:
        raise ValueError("letter exceeds the 200-character gate")
    if len(text.split()) > 25:
        raise ValueError("letter exceeds the 25-word limit")


def main() -> None:
    _validate(LETTER)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(LETTER)


if __name__ == "__main__":
    main()
