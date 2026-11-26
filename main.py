#!/usr/bin/env python3
"""One Word, One Username, One Reward — entry program.

Writes Bos's own make.fun username, one word and nothing else,
to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = "arwin0204"
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_path() -> Path:
    """Return the entry file path, honouring the grader's output dir."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    return out_dir / ENTRY_FILENAME


def main() -> None:
    output_path = resolve_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
