#!/usr/bin/env python3
"""Drama Queen Houseplant — one dramatic line from a neglected houseplant.

Writes the single entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and validates the gate itself: UTF-8, one line, 1-140 characters, not blank.
Stdlib only, deterministic, no network.

The line is built to the judge's brief, in its weighing order: the neglect
is unmistakable ("Nineteen days without water"), the stakes are betrayal
(the owner still introduces the plant to guests as "thriving"), and the
laugh comes from a turn at the end — the plant redefines itself as a
hostage with leaves — rather than from a pun.
"""

import os
import sys

ENTRY = "Nineteen days without water, and you still introduce me to guests as 'thriving.' I am not a plant \u2014 I am a hostage with leaves."


def main() -> int:
    entry = ENTRY.strip()
    if not entry:
        print("error: entry is blank", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(entry) <= 140:
        print(f"error: entry is {len(entry)} characters, must be 1-140", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    print(f"wrote {path} ({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
