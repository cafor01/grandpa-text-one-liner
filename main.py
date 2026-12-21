#!/usr/bin/env python3
"""Write Grandpa's family-chat one-liner to the competition output path."""

import os
from pathlib import Path

ENTRY = "Phone asked me to share my location. I said the tomatoes are behind the garage. If it wants some, bring a jar."


def validate_entry(text: str) -> None:
    """Reject content the competition gate cannot accept before touching output."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be one line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry text must contain 1 to 200 characters")


def main() -> None:
    validate_entry(ENTRY)

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
