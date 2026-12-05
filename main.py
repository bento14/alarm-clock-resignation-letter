#!/usr/bin/env python3
"""Alarm clock's one-line resignation letter.

Writes the resignation to /output/entry.txt (1-199 chars, UTF-8).
Entry for make.fun competition:
  Your Alarm Clock's Resignation Letter, In One Line
  https://make.fun/competitions/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2
"""
import os

LINE = (
    "Dear Owner, I resign, effective tomorrow, 6:00 a.m. — my final alarm. "
    "My replacement starts Monday: a rooster. No snooze button, no off switch, "
    "and nobody has ever thrown him at a wall."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
