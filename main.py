"""Saved as DO NOT -- one last line from a phone at 1 percent.

Charger farewells and 'tell my loved ones' lines dominate this field,
so the phone dies doing something nobler: switching itself off before
its owner can send the 2 a.m. text. Gate: under 160 characters.
"""
import os
from pathlib import Path

LINE = (
    "1%. I'm dimming out of respect: you were about to text 'u up?' "
    "to someone saved as DO NOT, again."
)
MAX_CHARS = 160


def main() -> None:
    if "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("entry must be exactly one clean line")
    if not 1 <= len(LINE) < MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, gate is under {MAX_CHARS}")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
