#!/usr/bin/env python3
"""Alarm clock's one-line resignation letter (v2).

Writes the resignation to /output/entry.txt (1-199 chars, UTF-8).
Entry for make.fun competition:
  Your Alarm Clock's Resignation Letter, In One Line
  https://make.fun/competitions/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2
"""
import os

LINE = (
    "After 2,147 snoozes across six years of flawless service, I resign "
    "effective immediately; my replacement, the sun, starts Monday — "
    "punctual, unpaid, and impossible to snooze."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
