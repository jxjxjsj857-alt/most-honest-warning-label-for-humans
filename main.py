#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes the single-line warning label to /output/entry.txt.
"""

import os

LINE = "WARNING: Contents believe they are the main character. Handle with care: reality has not told them yet."

def main() -> None:
    # Gate, as the sealed scorer checks it: UTF-8 text, 1-180 chars,
    # a single line, not only white space, at most 25 words.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words, must be <= 25"
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert LINE.strip(), "must not be only white space"
    assert LINE.strip() == LINE, "no leading/trailing white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars, {len(LINE.split())} words to /output/entry.txt")
    print(LINE)

if __name__ == "__main__":
    main()
