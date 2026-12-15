#!/usr/bin/env python3
"""The Honest Excuse — writes the entry line to /output/entry.txt."""

import os

LINE = "I know this sounds made up, which is annoying, because if I were lying I'd have picked something shorter than 'I renamed final_v7_REAL.xlsx six times and still sent myself the wrong one.'"


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"entry must be 1-280 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be one line"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
