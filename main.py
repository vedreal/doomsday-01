"""Doomsday one-liner entry for make.fun's
"The End Is Nigh: Funniest Doomsday Prediction" bounty.

Writes the chosen prediction, exactly one line, to /output/entry.txt.
The gate requires UTF-8 text of 1 to 200 characters, not only whitespace,
so the line is checked before it is written.
"""

import os
import sys
from pathlib import Path

# Winner of the scored candidates in candidates.md (25/25): the 11/11
# make-a-wish ritual makes the date, the time and the reason one idea,
# and the twist is the universe wishing itself out of existence.
LINE = (
    "November 11, 2031: the world ends when the universe makes a wish "
    "at 11:11 and wishes itself out of existence."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        print(f"entry line invalid: {len(LINE)} chars", file=sys.stderr)
        raise SystemExit(1)
    # Deterministic: the same line every run, no randomness, no network.
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
