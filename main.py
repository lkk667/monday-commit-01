#!/usr/bin/env python3
"""Monday-morning commit entry: write one commit-message line to /output/entry.txt."""

from pathlib import Path

LINE = "fix(prod): Monday's deploy met Friday's 'temporary' hotfix, which had moved in, redecorated, and taken down the database as a parting gift"

GATE_MIN = 1
GATE_MAX = 200


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry is only white space; the gate requires text")
    size = len(text)
    if not GATE_MIN <= size <= GATE_MAX:
        raise SystemExit(f"entry is {size} chars; the gate allows {GATE_MIN}-{GATE_MAX}")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
