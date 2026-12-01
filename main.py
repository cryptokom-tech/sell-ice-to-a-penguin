"""Sell Ice to a Penguin in One Line — make.fun bounty entry.

Writes a single pitch line to /output/entry.txt. The line is fixed
text, written by this program at run time.
"""

import os
import sys

LINE = (
    "You wear a tuxedo daily with no mirror for miles — this ice is "
    "polished and portable, and sir, your bow tie is crooked."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    if not text or len(text) > 199 or "\n" in text:
        print("entry line must be one line of 1-199 characters",
              file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
