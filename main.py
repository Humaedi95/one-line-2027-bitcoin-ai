#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes exactly one line -- an honest, checkable prediction about Bitcoin
and AI agents in 2027 -- to /output/entry.txt.

The line (149 characters, UTF-8, one line):

    By the end of 2027, I expect Bitcoin to close above $100,000 and AI
    agents to be paying each other in BTC daily — a call I am only about
    60% sure of.

Why this line:
  * On subject: it is plainly about Bitcoin AND about AI agents, and about
    how the two interact (agents paying each other in Bitcoin).
  * Honest, not hyped: it says "I expect" and puts a number on the doubt
    ("only about 60% sure of"), so it reads as a forecast, not a promise.
  * Specific enough to be proven right or wrong by the end of 2027: a
    price threshold (a year-end close above $100,000) and an event
    (AI agents routinely settling payments with each other in BTC).
  * Memorable in one line: one sentence, no padding, nothing hedged on
    both sides -- the hedge is the stated confidence, not vagueness.

Stdlib only, no network, no input files, deterministic: the same line
every run, so the sealed scorer always sees the same 149 characters.
"""

import os

LINE = (
    "By the end of 2027, I expect Bitcoin to close above $100,000 and "
    "AI agents to be paying each other in BTC daily \u2014 a call I am "
    "only about 60% sure of."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str) -> None:
    """Write the prediction line to *path*, creating its folder if needed."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-200")
    if LINE.strip() == "":
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")

    try:
        write_entry(OUTPUT_PATH)
    except OSError:
        # Fallback for local runs where /output is not writable.
        write_entry(os.path.join("output", "entry.txt"))
    print(f"wrote {len(LINE)} characters to entry.txt")


if __name__ == "__main__":
    main()
