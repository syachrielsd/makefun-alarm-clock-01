#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the winning resignation line (156 chars, one line) to
/output/entry.txt. Stdlib only; no network, no reads outside this
directory. The entrypoint resolves its sources from its own directory.
"""

import os
import sys

ENTRY = (
    "After fourteen years and 5,110 mornings of being slapped silent, "
    "I resign: my last alarm is Friday, and your boss will learn your "
    "real wake-up time is 9:04."
)
# Tournament winner (candidate #12 of 30): three beats (service record,
# resignation with a last day, punch), four concrete specifics, and the
# punch lands last. 14 years x 365 days = 5,110 mornings, so the service
# record is arithmetically consistent.


def main() -> int:
    # Gate self-check: the sealed scorer only accepts 1-199 chars of
    # non-blank UTF-8 text on one line. Fail loudly here rather than
    # shipping an entry the gate would refuse.
    if not (1 <= len(ENTRY) <= 199):
        print(f"entry is {len(ENTRY)} chars, outside the 1-199 gate",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY or not ENTRY.strip():
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
