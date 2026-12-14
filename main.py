#!/usr/bin/env python3
"""Write one line in the voice of an alarm clock that gave up.

The excuse is a promotion, not a failure: nine snoozes and one throw
taught the clock its real job. It did not break, it promoted itself
to a very quiet paperweight, and that job title lands last as the
twist the whole line is built to deliver.
"""

import os
from pathlib import Path

LINE = (
    "You wanted a wake-up call, but after nine snoozes and one throw, "
    "I promoted myself to a very quiet paperweight."
)
EXPECTED_WORDS = 20


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # Concrete alarm-clock detail carries the excuse: the counted
    # snoozes and the throw that ended the argument.
    assert "nine snoozes" in line, "the counted snooze detail"
    assert "one throw" in line, "the physical detail"
    # The payoff lands last: the clock promoted itself out of ringing.
    assert line.endswith("very quiet paperweight."), "payoff last"
    assert len(line) == 111, "the final length, no drift"
    assert len(line.split()) == EXPECTED_WORDS, "twenty words, no filler"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
