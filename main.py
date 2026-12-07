#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That — one line of plain text.

Writes the winning line (111 chars) to /output/entry.txt. The cat is called
Router because every night at 3am he sprints across the house like a reboot,
and nothing was ever plugged in — a real reason (the 3am zoomies every cat
owner knows) with a turn at the end, short and honest rather than invented.
"""

import os
import sys

ENTRY = (
    "Router \u2014 because every night at 3am he sprints across the house like "
    "a reboot, and nothing was ever plugged in."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-140")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if not entry.startswith("Router"):
        raise ValueError("entry must lead with the cat's name")
    if "3am" not in entry or "reboot" not in entry:
        raise ValueError("entry must carry the real reason behind the name")
    non_ascii = sorted({ch for ch in entry if ord(ch) > 127})
    if non_ascii != ["\u2014"]:
        raise ValueError(f"entry has unexpected non-ASCII chars: {non_ascii!r}")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
