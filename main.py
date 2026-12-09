#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

The program writes exactly one line to /output/entry.txt: the git commit
message for a Friday 5 PM production hotfix.

The line is a conventional-commit subject. It names what broke (the Friday
5 PM deploy broke checkout) and the fix (revert that deploy), in the fewest
hard words, with the wit carried by the hour itself: Friday, 5 PM, the deploy
that should never have shipped.
"""

import os
from pathlib import Path

# The commit line: 42 characters, one line, no trailing newline.
COMMIT_LINE = "fix(checkout): revert Friday's 5 PM deploy"


def validate(line: str) -> str:
    """Enforce the bounty gate: UTF-8 text, 1-100 chars, a single line."""
    text = line.strip()
    if not text or len(text) > 100 or "\n" in text or "\r" in text:
        raise SystemExit("commit line must be 1-100 chars on a single line")
    text.encode("utf-8")  # raises if the line is not valid UTF-8 text
    return text


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    line = validate(COMMIT_LINE)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
