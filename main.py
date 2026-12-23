#!/usr/bin/env python3
"""Write the competition entry to output file and stdout."""

import os
import sys
from pathlib import Path

ENTRY: str = "Dad, I kept your voicemail from March and I still play it in the car when I don't know what to do."
"""The exact competition entry text - one sentence, no explanation."""


def resolve_output_path() -> Path:
    """Resolve the output path from environment variables."""
    if "OUTPUT" in os.environ:
        return Path(os.environ["OUTPUT"])
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    return Path("/output/entry.txt")


def write_entry(output_path: Path) -> None:
    """Write the entry to the output file with a trailing newline."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    output_path = resolve_output_path()
    write_entry(output_path)
    print(ENTRY)


if __name__ == "__main__":
    main()