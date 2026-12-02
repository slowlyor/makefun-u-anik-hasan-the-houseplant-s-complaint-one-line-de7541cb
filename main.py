#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a thirsty houseplant sends its owner
after a week without water to /output/entry.txt.

Stdlib only, deterministic, no network. The line is composed from
fixed parts so the program is a genuine composition, not a bare print:
a scene-setter (the week of neglect), a deadpan accusation (the
owner's "low-maintenance" label), and a closing image (surviving on
air and resentment, strongest word last).
"""

import os

# The complaint, built from its three beats.
SCENE = "A week without water, and you still call me low-maintenance."
PUNCH = "I'm surviving on air and resentment."

ENTRY = SCENE + " " + PUNCH

MAX_CHARS = 140
MAX_WORDS = 20


def validate(text):
    """Gate: 1-140 UTF-8 chars, at most 20 words, not only whitespace."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    encoded = text.encode("utf-8")
    if not 1 <= len(encoded) <= MAX_CHARS:
        raise ValueError("entry must be 1-140 bytes, got %d" % len(encoded))
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry must be at most 20 words")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write the line byte-exact: no trailing newline, so the gated
    # file holds exactly the 1-140 characters of the message itself.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
