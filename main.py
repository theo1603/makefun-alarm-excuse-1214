#!/usr/bin/env python3
"""Write one funny one-line excuse in the alarm clock's own voice."""

import os

LINE = (
    "Sorry, I would've rung at 7, but after nine snoozes and being thrown "
    "across the room, my therapist says waking you is enabling you."
)


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 200, "must be 1-200 characters"
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
