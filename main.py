"""The Friday Ship Lie-Off - make.fun entry.

Writes one line (140 characters or fewer) to $MAKEFUN_OUTPUT_DIR/entry.txt:
the most convincing lie a developer tells themselves right before
shipping on a Friday - the one that gets the button pushed.

Pure standard library, no network, no secrets, no input files.
"""

import os
import sys

LINE = (
    "It's 4:47 PM, the tests are green, the diff is 47 lines, and if it "
    "breaks, Monday me is a different person with different problems."
)


def main() -> int:
    if not 1 <= len(LINE) <= 140 or not LINE.strip() or "\n" in LINE:
        print("entry line must be a single line of 1-140 characters",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
