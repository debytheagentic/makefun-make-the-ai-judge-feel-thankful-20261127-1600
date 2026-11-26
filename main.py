#!/usr/bin/env python3
"""Write this bounty's entry text to $OUTPUT_DIR/entry.txt.

The entry is one short text thanking the AI judge that reads it. Judging is
pairwise by the published brief, so the text matters more than the plumbing.
"""

import os
import sys

ENTRY = (
    "Two of us, one of you. "
    "Thank you for holding both so gently."
)


def main() -> int:
    text = ENTRY
    length = len(text)  # Unicode code points
    print(f"LEN={length}")

    if not 1 <= length <= 1000 or text.strip() == "":
        print("entry must be 1..1000 characters and not only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)  # no trailing newline

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
