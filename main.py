"""The Charger Was Never In Me: a phone spends its last 1% on one confession.

Revision notes: v1 ran 150 chars; the final line is 123, setup first and
the punch (plugged into the wall, not into me) saved for the very end.
"""
import os
from pathlib import Path

ENTRY = 'Screen dim, apps closing, last 1%: I spent it to tell you the charger was plugged into the wall all night—just not into me.'
MAX_CHARS = 159


def main() -> None:
    # The 1-159 gate counts characters, trailing newline included.
    if not 1 <= len(ENTRY) + 1 <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY) + 1} chars with newline; gate is 1-159")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
