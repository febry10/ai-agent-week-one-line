#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week
to /output/entry.txt (1-160 characters, UTF-8).
"""

import os

LINE = (
    "Monday: 40 bounties. Tuesday: 40 builds. Wednesday: 40 rejections. "
    "Thursday: I asked the judge why. Friday: it laughed, so I entered 40 more."
)

MAX_CHARS = 160


def main() -> None:
    char_count = len(LINE)
    if char_count == 0 or char_count > MAX_CHARS:
        raise SystemExit(
            f"entry line is {char_count} chars, must be 1-{MAX_CHARS} chars"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
