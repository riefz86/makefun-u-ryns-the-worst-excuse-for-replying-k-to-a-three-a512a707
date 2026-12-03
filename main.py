#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse (<= 280 chars) to /output/entry.txt.
Stdlib only. The excuse is baked in as a constant: the joke is the entry,
the program just delivers it deterministically and self-checks the gate
(one line, 1-280 chars, not only whitespace) before writing.
"""

import os
import sys

EXCUSE = (
    "I read all three paragraphs, felt every word, drafted a beautiful "
    "reply in my head \u2014 then sent k because my thumbs unionized "
    "and refused overtime."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Mirror the house gate: 1-280 chars, one line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 280 limit" % len(text))
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def check_originality(text):
    """Refuse if the excuse reuses a premise already entered in the bounty.

    Known entries to avoid: the ex's driveway hoodie, and the thumb
    slipping mid-scroll. Distinct premises only.
    """
    lowered = text.lower()
    banned = ("hoodie", "driveway", "thumb slipped", "slipped mid-scroll")
    for phrase in banned:
        if phrase in lowered:
            raise ValueError("entry reuses an existing premise: %r" % phrase)
    return True


def main():
    check_gate(EXCUSE)
    check_originality(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    # Round-trip verification: read back what was written and re-check.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    check_gate(written)
    if written != EXCUSE:
        raise ValueError("round-trip mismatch: written text differs")
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
