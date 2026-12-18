"""The Pillow's Alibi: One Funny Line — make.fun bounty entry.

Repository: Vallneedmoney/pillow-alibi-entry
Writes the single entry line to /output/entry.txt (UTF-8, no trailing newline).
"""

import os

LINE = "You flipped me at 3 a.m. for the cold side — that was a free trial, and it auto-renewed until nine."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
