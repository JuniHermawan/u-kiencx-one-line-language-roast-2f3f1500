#!/usr/bin/env python3
"""One-Line Language Roast: one line roasting a programming language.

Writes the chosen line to /output/entry.txt (OUTPUT_DIR env override
for local testing). Stdlib only, deterministic, no network.
"""

import os
import sys

LINE = "The Rust borrow checker rejected my code, my weekend, and my will to live — in that order, and it was right."


def main() -> int:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 chars"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
