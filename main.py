#!/usr/bin/env python3
"""One Word for Your Wi-Fi — make.fun entry.

Writes one word describing the entrant's Wi-Fi to /output/entry.txt,
where the sealed scorer reads it (1 to 20 characters, UTF-8).

The word: Introvert.

Why this word, against the judge's brief (in its order):
1. On-subject: it describes the Wi-Fi itself, as lived — a home network
   that hides in one room and will not come out to meet you.
2. Funny at once: the router as an introvert — it only works in its
   corner, avoids people, and shuts down at gatherings — lands
   without any explaining.
3. True: every home has the dead zone — the bedroom, the kitchen,
   the far corner — where the signal simply refuses to go.
4. A fresh angle on a familiar annoyance: the personification lane
   (ghosting, gaslighting) is crowded, but no one reached for the
   quiet one that will not leave its room.
5. One common word, instantly readable, no context needed.
"""

import os
import sys

ENTRY = "Introvert"

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    word = ENTRY.strip()
    if not word:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(word) > 20:
        print(f"entry is {len(word)} characters, over the 20 limit", file=sys.stderr)
        return 1
    if len(word.split()) != 1:
        print("entry must be exactly one word", file=sys.stderr)
        return 1
    if not word.isalpha():
        print(f"entry {word!r} must be letters only", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    # Read back: the grader runs this program twice and the two runs
    # must write identical bytes, so fail loudly if anything differs.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != word:
        print(f"read back {written!r}, expected {word!r}", file=sys.stderr)
        return 1
    print(f"wrote {len(word)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
