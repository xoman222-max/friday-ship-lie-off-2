"""Friday Ship Lie-Off entry.

Writes the one-line lie to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line is exactly 131 characters, with no trailing newline:
an end-of-day ship note where the tests are green, the diff is
small, and any breakage is Monday's problem, not today's.
Ship it Friday; let Monday deal with the fallout.
"""

import os
import sys

LINE = (
    "It's 4:47 PM, the tests are green, the diff is 47 lines, "
    "and if it breaks, Monday me is a different person with "
    "different problems."
)


def main():
    """Validate the line and write it to entry.txt."""
    if not 1 <= len(LINE) <= 140:
        print("line length out of range", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must not contain a newline", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
