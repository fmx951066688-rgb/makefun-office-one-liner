#!/usr/bin/env python3
"""The Office One-Liner Open entry.

Writes one original joke about office life to $MAKEFUN_OUTPUT_DIR/entry.txt.

The joke turns on the calendar itself: the very tool you use to block
interruptions gets used to schedule an interruption about the blocking.
It is written to sound like something a real coworker says out loud in
the break room, not a line drafted at a desk.
"""

import os

LINE = (
    "I put 'do not disturb' on my calendar and my boss booked a meeting "
    "titled 'quick sync about your do not disturb'."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
