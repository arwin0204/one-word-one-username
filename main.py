#!/usr/bin/env python3
"""One Word, One Username, One Reward — entry program.

Writes Bos's own make.fun username, one word and nothing else,
to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = "arwin0204"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
