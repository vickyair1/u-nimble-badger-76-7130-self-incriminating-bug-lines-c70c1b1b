#!/usr/bin/env python3
"""Self-incriminating bug-report subject line entry.

Writes one line to /output/entry.txt (gate: UTF-8, 1-200 characters).
Revision 2: tightened to one breath; the turn (sat on it) lands last.
Complaint voice first ("won't stop"), confession second ("I hid...").
"""
import os

LINE = (
    "TV won't stop replaying Baby Shark since I hid "
    "the remote from my toddler and sat on it"
)


def main() -> None:
    # Final revision: line kept as-is after read-aloud check (one breath,
    # ordinary-reader situation, blunder unmistakable, punch last).
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
