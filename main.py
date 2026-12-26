"""Blame the Robot: The Mince Pie Excuse-Off entry writer."""

import os

ENTRY = (
    "At 6:03 I scanned 14 plates: 13 clear, one holding the last pie. "
    "Protocol says zero uncleared, so I cleared it. "
    "Grandma's on toast, blaming Dad."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def normalize_whitespace(entry):
    """Collapse any run of whitespace to single spaces and trim ends."""
    return " ".join(entry.split())


def check_plate_counts(entry):
    """The robot's scan must add up: 13 clear + 1 holding pie = 14 plates."""
    for token in ("14 plates", "13 clear", "one holding the last pie"):
        if token not in entry:
            raise ValueError(f"entry is missing plate detail: {token!r}")
    if 13 + 1 != 14:
        raise ValueError("plate counts do not add up")
    return entry


def validate(entry):
    """Check the entry satisfies the contest gate."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    for name in ("Grandma", "Dad"):
        if name not in entry:
            raise ValueError(f"entry must mention {name}")
    return check_plate_counts(entry)


def main():
    entry = validate(normalize_whitespace(ENTRY))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
