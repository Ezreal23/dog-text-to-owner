#!/usr/bin/env python3
"""Write the dog's text to /output/entry.txt (deterministic, stdlib only)."""

import os

LINE = (
    "your left shoe turned into a sandal. i'm lying on the right one "
    "with my whole body so it can't transform too. you're welcome"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
