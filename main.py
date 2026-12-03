#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label — a single plain-text line, at most 25 words —
to /output/entry.txt. The line is fixed and deterministic.
"""

import os

LABEL = "WARNING: Will spend three hours researching a $12 purchase and thirty seconds on a life-changing decision."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL)


if __name__ == "__main__":
    main()
