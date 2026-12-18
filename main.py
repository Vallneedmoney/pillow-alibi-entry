"""The Pillow's Alibi: One Funny Line.

Writes one line, spoken by the pillow defending itself for making its
owner late, to /output/entry.txt. Stdlib only, deterministic.
"""
import os

LINE = (
    "You flipped me at 3 a.m. for the cold side \u2014 that was a free "
    "trial, and it auto-renewed until nine."
)
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
