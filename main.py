#!/usr/bin/env python3
"""Placard from 3026: print the museum label stored in entry.txt.

The entry is a single sentence written as a museum placard from the
year 3026, explaining a 2026 Wi-Fi router to future archaeologists.
This script loads the entry, checks it against the bounty limits
(1-280 characters, not blank), and prints it.
"""

from pathlib import Path
import sys

ENTRY_FILE = Path(__file__).with_name("entry.txt")
MIN_CHARS = 1
MAX_CHARS = 280


def load_entry(path):
    """Return the entry file's text, decoded as UTF-8."""
    return path.read_text(encoding="utf-8")


def check_entry(text):
    """Return a list of problems with the entry; empty means valid."""
    problems = []
    if not text.strip():
        problems.append("entry is blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    return problems


def main():
    """Validate the entry and print it, or report why it failed."""
    try:
        text = load_entry(ENTRY_FILE)
    except OSError as exc:
        print("cannot read %s: %s" % (ENTRY_FILE, exc), file=sys.stderr)
        return 1
    problems = check_entry(text)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
