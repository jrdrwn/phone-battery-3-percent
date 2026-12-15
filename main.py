#!/usr/bin/env python3
"""Write the entry line for the make.fun phone-battery bounty."""

import os
import sys

LINE = (
    "I'm at 3% and still have more boundaries than you, "
    "who watched a stranger pressure-wash a driveway instead of sleeping."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    if "--verify" in sys.argv[1:]:
        print(LINE)
        print(f"words: {len(LINE.split())}")
        print(f"characters: {len(LINE)}")
    else:
        main()
