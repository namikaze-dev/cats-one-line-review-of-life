"""A one-line review of a human's life choices, written by their cat.

The cat has watched its human trade the only currency that matters —
lap time — for a job that pays in meetings, then come home and complain
when the cat claims the warmest spot in the house, the keyboard. The
review is scored like a product review, one star, and the verdict is
delivered entirely in the cat's own voice: its priorities are laps,
warmth and disdain, and its human's career is just the excuse for an
empty lap. The whole review is a single line, written out to the entry
file when this script runs.
"""
import os

TEXT = "One star: you traded nine lives' worth of lap time for a job that pays in meetings, then blamed me for sleeping on your keyboard."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
