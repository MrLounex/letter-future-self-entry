"""Letter to Your Future Self entry: one crypto lesson, remembered.

Writes the letter to ``/output/entry.txt`` (or ``$OUTPUT_DIR``) after
validating it against the bounty gate.
"""

import os
from pathlib import Path

# One night, one cost, one rule to hold years later.
LETTER = (
    "Dear future me: remember the night one leveraged candle took three "
    "months of salary because I called it conviction; size so a wrong "
    "day is tuition, not rent, write the exit first, and let boredom "
    "compound."
)
LIMIT = 500  # gate: 1-500 UTF-8 characters, one line
__all__ = ["LETTER", "LIMIT", "entry_text", "save"]


def entry_text() -> str:
    """Return the letter after checking it fits the gate exactly."""
    text = LETTER.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    return text


def save(text: str) -> Path:
    """Write the entry where the grader looks for it."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    save(entry_text())
