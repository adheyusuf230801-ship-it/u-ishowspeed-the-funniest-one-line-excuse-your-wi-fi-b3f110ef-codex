"""Validate and write the fixed Wi-Fi excuse as UTF-8 without a newline."""

import os
from pathlib import Path


ENTRY = "You poked my reset hole with a paperclip. I assumed we were entering witness protection."


def validate_entry(entry: str) -> None:
    """Reject entries outside the 1–200 character, single-line gate."""
    if not 1 <= len(entry) <= 200:
        raise ValueError("Entry must contain 1–200 characters.")
    if len(entry.splitlines()) != 1 or entry != entry.splitlines()[0]:
        raise ValueError("Entry must be one line without a trailing newline.")


def write_entry() -> Path:
    """Validate the entry before creating its directory and writing entry.txt."""
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    return output_path


if __name__ == "__main__":
    write_entry()
