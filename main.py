#!/usr/bin/env python3
"""Entry for make.fun bounty "The Funniest Excuse for Skipping a Meeting".

Writes exactly one line -- the funniest excuse for skipping a meeting --
to /output/entry.txt (UTF-8, 1-140 characters).
"""

import os

LINE = "Sorry, I booked a dentist appointment at the same time, and unlike this meeting, it ends."


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"entry line must be 1-140 chars, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
