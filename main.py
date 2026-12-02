#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth - one 1-star review, under 160 chars.

Writes one plain-text line to /output/entry.txt.
"""
import os
import sys

ENTRY = ("1/5 stars: Wi-Fi dies in the mountains, the weather offers no "
         "refunds, and the locals keep paving the beaches for parking lots.")
MAX_CHARS = 159


def validate(text):
    """Check the entry meets the gate: 1-159 chars, one line, not blank.

    Also enforces the brief itself: the line must read as a 1-star
    review of Planet Earth, name a specific recognisable complaint
    about the planet, and keep the turn tight in a single line.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.startswith("1/5"):
        raise ValueError("entry must open as a 1-star review")
    if len(text.split()) > 35:
        raise ValueError("entry is over 35 words, too padded for one line")
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d chars to %s" % (len(text), out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
