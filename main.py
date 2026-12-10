#!/usr/bin/env python3
"""Session-expired one-liner for the make.fun bounty.

Writes a single line (at most 199 characters) to /output/entry.txt:
a rewrite of the "your session has expired, please log in again"
notice, made as funny and as painful as possible.

Deterministic, standard library only, no network access.
"""

from pathlib import Path

ENTRY = (
    "Your session has expired. Your last four hours of unsaved work "
    "just filed for emancipation and walked out while you were "
    "reading this sentence."
)

MAX_CHARS = 199


def write_entry(text: str) -> Path:
    """Write *text* to /output/entry.txt, falling back to ./output."""
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    return out


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
