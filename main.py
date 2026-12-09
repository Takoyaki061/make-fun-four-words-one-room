#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry - one line of direct speech, said out loud in a room and
immediately regretted, with at most one sentence of context before it -
to /output/entry.txt.

The line (102 characters):
  At the reception, the best man raised his glass. "I've never seen two
  people deserve each other less."
"""

import os
import sys
from pathlib import Path

LINE = (
    'At the reception, the best man raised his glass. '
    '"I\'ve never seen two people deserve each other less."'
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Apply the gate exactly as the kit states it: UTF-8 text of 1 to 140
    characters, not only white space."""
    text.encode("utf-8")  # raises on non-UTF-8 (cannot happen for a str literal)
    stripped = text.strip()
    if not stripped:
        raise SystemExit("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry must be 1-140 characters, got {len(text)}")
    return text


def main() -> None:
    text = validate(LINE.strip())
    if "--check" in sys.argv:
        print(f"entry ok: {len(text)} characters, {len(text.encode())} bytes")
        print(text)
        return
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
