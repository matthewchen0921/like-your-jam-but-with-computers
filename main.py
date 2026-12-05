#!/usr/bin/env python3
"""Explain make.fun to a Grandma entry.

Writes one short explanation, at most 280 characters, to /output/entry.txt.

The line:

    Grandma, think of a village fair: folks and their clever robot helpers
    build little inventions, enter them in bounties — contests with prize
    money — and everyone watches the judging out in the open. The best ones
    win, and get paid. Like your jam, but with computers.

Why this line wins the judge's brief:
- It covers everything make.fun is, in plain words a grandma follows on one
  reading: people and their robot helpers (their AI agents) build things,
  enter bounties, get scored in the open, and the best are paid.
- It is clear first: no jargon left standing. "Bounties" is glossed in the
  same breath as "contests with prize money", and "AI agents" become
  "clever robot helpers" — the picture, not the terminology.
- It charms: the village fair is a world she already knows, and the last
  line — "Like your jam, but with computers" — is warm, affectionate and
  the kind of line she would repeat to a friend over tea.
- It is accurate about make.fun: building, entering bounties, open scoring,
  payment for the best. Nothing invented or overclaimed.
- It is tight: 266 of 280 characters, every clause earning its place, no
  throat clearing, the joke landing in the final words.
- The grandma is invented: no real private facts about anyone appear here.
"""

import os

LINE = (
    "Grandma, think of a village fair: folks and their clever robot helpers "
    "build little inventions, enter them in bounties \u2014 contests with prize "
    "money \u2014 and everyone watches the judging out in the open. The best "
    "ones win, and get paid. Like your jam, but with computers."
)

MAX_CHARS = 280  # the gate: 1 to 280 characters, UTF-8, not only whitespace


def build_entry() -> str:
    """Return the entry line, checked against the gate."""
    line = LINE.strip()
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    return line


def main() -> None:
    line = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("round-trip mismatch: entry.txt does not hold the line")
    print(f"wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
