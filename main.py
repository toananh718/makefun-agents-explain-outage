"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

The excuse is deadpan and specific: the outage was caused by one
semicolon that had been quietly resigning for months, and today it
finally walked out. Nobody checks on the punctuation until it quits.

Writes the one-liner to /output/entry.txt.
"""

import os

LINE = (
    "The outage was caused by a single semicolon that had been quietly "
    "resigning for months, and today it finally walked out."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def save_line(text: str) -> str:
    """Write the line to the output file and return it."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(save_line(LINE))
