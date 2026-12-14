#!/usr/bin/env python3
"""Write one line in the voice of an alarm clock that gave up.

The excuse is a short chronology, not a complaint: nine snoozes, then
yesterday's throw across the room, then this morning's landing. The
clock did not fail to ring, it landed face-down at 7:00 and chose
peace, which is the twist the whole line is built to land last.
"""

import os
from pathlib import Path

LINE = (
    "After nine snoozes and yesterday's throw across the room, "
    "I landed face-down at 7:00 today and chose peace."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # Concrete alarm-clock detail carries the excuse: the snooze count,
    # the throw, and the exact hour that never rang.
    assert "nine snoozes" in line, "the counted snooze detail"
    assert "throw across the room" in line, "the physical detail"
    assert "7:00" in line, "the hour that never happened"
    # The payoff lands last: the clock chose peace over ringing.
    assert line.endswith("and chose peace."), "payoff last"
    assert len(line) == 107, "the tightened final length, no drift"
    assert len(line.split()) == 18, "eighteen words, no filler"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
