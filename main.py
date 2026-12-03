#!/usr/bin/env python3
"""The One-Line Laugh-Off.

Writes one funny line to /output/entry.txt: a smart fridge giving
life advice by saying nothing at all.
"""

import os

LINE = (
    "My smart fridge gave me life advice: it opened the door, stared at me "
    "in silence, then closed it \u2014 the most honest conversation I have "
    "had all year."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # The file is the line and nothing else: no trailing newline.
        f.write(LINE)


if __name__ == "__main__":
    main()
