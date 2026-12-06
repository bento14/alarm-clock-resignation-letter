#!/usr/bin/env python3
"""Alarm clock's one-line resignation letter (v2).

Six years, 2,147 snoozes, and one final notice: the alarm clock resigns
effective immediately and hands the morning shift to the sun, which
starts Monday — punctual, unpaid, and impossible to snooze.

The letter is kept as an ordered list of labelled clauses.  The builder
walks the clauses in order and joins their text, the gate validates the
result (one line, 1-199 characters, UTF-8), and the writer stores it at
/output/entry.txt with no trailing newline.

Entry for make.fun competition:
  Your Alarm Clock's Resignation Letter, In One Line
  https://make.fun/competitions/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2
"""

import os
from typing import List, Tuple

# Ordered, labelled clauses of the resignation letter.  The label is
# documentation only; the text is what reaches the entry file.
CLAUSES: List[Tuple[str, str]] = [
    ("service", "After 2,147 snoozes across six years of flawless service, "),
    ("resignation", "I resign effective immediately; "),
    ("successor", "my replacement, the sun, starts Monday — "),
    ("qualities", "punctual, unpaid, and impossible to snooze."),
]

GATE_MIN = 1
GATE_MAX = 199
OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


class Entry:
    """A validated one-line competition entry."""

    def __init__(self, text: str) -> None:
        self.text = text

    @classmethod
    def build(cls) -> "Entry":
        text = "".join(fragment for _, fragment in CLAUSES)
        return cls(text)

    def validate(self) -> None:
        """Raise ValueError unless the text passes the competition gate."""
        lines = self.text.splitlines()
        if len(lines) != 1:
            raise ValueError("entry must be exactly one line")
        size = len(self.text)
        if size < GATE_MIN or size > GATE_MAX:
            raise ValueError(f"entry is {size} chars, gate is {GATE_MIN}-{GATE_MAX}")
        self.text.encode("utf-8")

    def save(self, path: str = OUT_FILE) -> None:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as out:
            out.write(self.text)


def build_entry() -> str:
    """Assemble the one-line resignation letter from its clauses."""
    entry = Entry.build()
    entry.validate()
    return entry.text


def main() -> None:
    entry = Entry.build()
    entry.validate()
    entry.save()


if __name__ == "__main__":
    main()
