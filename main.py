#!/usr/bin/env python3
"""The Honest Excuse — writes the entry line to /output/entry.txt."""

import os

# Angle: honesty so specific it sounds like a lie. Nobody inventing an
# excuse would pick one this long, mundane, and self-incriminating --
# the file name, the six renames, and sending the wrong version to
# yourself are details only the truth bothers to include.
LINE = "I know this sounds made up, which is annoying, because if I were lying I'd have picked something shorter than 'I renamed final_v7_REAL.xlsx six times and still sent myself the wrong one.'"


def write_entry(line: str) -> None:
    """Write the entry with no trailing newline.

    Prefer /output/entry.txt (the kit's expected location); fall back
    to ./entry.txt in the current working directory if /output is not
    writable (e.g. running locally outside the judging sandbox).
    """
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line)


def main() -> None:
    # Kit constraints, checked before writing so a bad edit fails loudly
    # here instead of producing an invalid entry file.
    assert 1 <= len(LINE) <= 280, (
        f"entry must be 1-280 characters, got {len(LINE)}: {LINE!r}"
    )
    assert "\n" not in LINE and "\r" not in LINE, (
        "entry must be exactly one line (no newline characters)"
    )
    write_entry(LINE)


# Guard keeps import side-effect free: importing this module (e.g. by a
# checker reading LINE) must not write any file.
if __name__ == "__main__":
    main()
