#!/usr/bin/env python3
"""Write the 5 a.m. alarm-clock one-liner to the output directory."""

import os
from pathlib import Path

LINE = "morning. last night's you paid me to ruin this exact moment, and i never do refunds."


def main() -> None:
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-empty line")

    # An empty MAKEFUN_OUTPUT_DIR should fall back to the default, not ".".
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8").splitlines()
    if written != [LINE]:
        raise RuntimeError(f"unexpected entry content: {written!r}")

    print(LINE)
    print(f"wrote {entry_path}")


if __name__ == "__main__":
    main()
