#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up (final-round polish).

Brief: one line spoken by a houseplant that has quietly given up, written
to entry.txt in the output directory (UTF-8, one line, 1-160 characters).

Candidate lines drafted fresh in this session:
  1. "Eleven weeks since the March 3rd watering, and the cat's bowl gets
     refilled twice a day -- I've stopped leaning toward the window; the
     wall is fine."
  2. "You bought me on April 12th to make the flat look alive; the spider
     plant by the sink died in June and nobody has mentioned either of us
     since."
  3. "Day 47 of the holiday that ended on the 9th: keep the curtains
     closed, tell the fern I said nothing."

Chosen: candidate 1. It is the most specific (eleven weeks, March 3rd,
twice a day), the cat's bowl gives a fresh, instantly recognisable
contrast, and the last clause twists from neglect into resigned
acceptance. Candidate 2 was rejected as longer and flatter, its ending
explaining rather than landing. Candidate 3 was rejected as cryptic:
the holiday dates need unpacking the brief does not allow.
"""

import os

LINE = (
    "Eleven weeks since the March 3rd watering, and the cat's bowl gets "
    "refilled twice a day \u2014 I've stopped leaning toward the window; "
    "the wall is fine."
)


def checked_line():
    """Return the entry line, guaranteed to fit the brief's format."""
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    return LINE


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(checked_line() + "\n")


if __name__ == "__main__":
    main()
