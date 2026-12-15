"""The 5 A.M. Alarm Clock Text-Off: one text from the alarm clock.

Voice: deadpan hired muscle. Last night's owner paid in advance for
this exact rude awakening, and the clock does not renegotiate the
contract at dawn, however pitiful the blankets look.
"""

import os
from pathlib import Path

LINE = (
    "morning. last night's you paid me to ruin this exact moment, "
    "and i never do refunds."
)

MAX_CHARS = 160  # gate: entry.txt must be a single short line


def check(line: str) -> str:
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-empty line")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1..{MAX_CHARS}")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"wrote {target} ({len(line)} chars, {len(line.encode())} bytes)")


if __name__ == "__main__":
    main()
