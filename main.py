#!/usr/bin/env python3
"""One Word Monday — make.fun entry.

Writes one word (at most 16 characters): the word that sums up Monday,
to /output/entry.txt.

The word: Undercaffeinated — Monday diagnosed as a coffee deficiency.
Sixteen characters, the longest the gate allows, and the feeling lands
before the reader has finished reading it.
"""

import os

LINE = "Undercaffeinated"

def main():
    assert 1 <= len(LINE) <= 16, f"word is {len(LINE)} chars, must be 1-16"
    assert " " not in LINE and "\n" not in LINE, "entry must be a single word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry does not match LINE"

if __name__ == "__main__":
    main()
