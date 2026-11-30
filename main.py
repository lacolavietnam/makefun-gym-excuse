"""Entry program for the make.fun bounty "The Funniest Gym Excuse".

Writes the entry text to /output/entry.txt, where the program/v1
harness gate checks it (UTF-8, 1 to 200 characters, not only white
space) and the house judge reads it.
"""

import os

TEXT = "I can't go to the gym today — my fitness tracker just logged my walk to the fridge as a personal best and told me to take the rest of the day off."


def write_entry(path):
    # Self-check the gate before writing anything: the scorer only
    # judges UTF-8 text of 1 to 200 characters that is not all white
    # space, so fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(TEXT) <= 200 or not TEXT.strip():
        raise SystemExit("entry text falls outside the 1-200 character gate")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            raise SystemExit("entry.txt read-back does not match the entry text")


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
