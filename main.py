#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` in the grader).

The explanation is 260 characters, inside the competition's 280-character
limit, and covers all three points the bounty asks for:

1. what make.fun is -- people bring the clever little AI helpers they built;
2. what they do with them -- enter them in prize contests (bounties);
3. how it ends -- judges score them out in the open, and the best helper
   wins real money.

Standard library only, no network, fully deterministic.
"""

import os
import stat
import sys

ENTRY = (
    "Grandma, make.fun is like a county fair: people bring the clever "
    "little AI helpers they built, enter them in prize contests "
    "\u2014 they call them bounties \u2014 and judges score them out in "
    "the open. The best helper wins real money, and yes, the robots do "
    "the homework."
)

MAX_CHARS = 280


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry is {len(ENTRY)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Never chmod the output directory itself: in the grader /output is
    # a mount point owned by root and chmod on it fails with EPERM.

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
