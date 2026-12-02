#!/usr/bin/env python3
"""Where the GPS Finally Gives Up - writes the GPS's last line to entry.txt.

Stdlib only. Deterministic: the same line on every run.
"""

import os
import sys

LINE = "I've been guessing since the second roundabout. So have you. You're on your own now."


def main() -> int:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
