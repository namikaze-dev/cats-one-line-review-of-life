"""Your Cat's One-Line Review of Your Life Choices.

The premise: the cat is the reviewer and the human is the product
being reviewed. Every "life choice" the human is proud of — the
career, the salary, the meetings that fill the calendar — gets
translated into the only currency a cat respects: lap time. Trading
nine lives' worth of lap time for a job that pays in meetings is a
terrible deal by feline standards, and the cat says so with a one-star
rating, the way a disappointed customer reviews a restaurant. The
punchline lands on the keyboard: the human blames the cat for
sleeping on it, when from the cat's point of view the warmest spot
in the house was simply claimed by its rightful owner. The review
is scored like a product review — one star — because the cat is
not writing a diary entry, it is leaving feedback on a service
it did not enjoy. The entry
line itself is stored in ENTRY and written out by write_entry().
"""
import os

ENTRY = (
    "One star: you traded nine lives' worth of lap time for a job "
    "that pays in meetings, then blamed me for sleeping on your keyboard."
)

MIN_LENGTH = 1
MAX_LENGTH = 199
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Validate the review line against the gate, then write it out."""
    if not (MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH):
        raise ValueError(
            f"entry is {len(ENTRY)} characters; "
            f"the gate requires {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    write_entry()
