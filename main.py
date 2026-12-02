#!/usr/bin/env python3
# Sell Ice to a Penguin: one pitch, cold and to the point.
# The pitch is checked against the 199-character gate and written
# to the output file. Identical output on every run, guaranteed frozen.

import os
import sys

PITCH = "It's not ice, it's a portable coastline: one cube and your whole rookery gets beachfront property with central cooling."
MAX_LEN = 199


def pitch_passes(text):
    stripped = text.strip()
    single_line = "\n" not in text and "\r" not in text
    return len(stripped) > 0 and len(text) <= MAX_LEN and single_line


def save_pitch(text):
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as stream:
        stream.write(text)


def sell():
    if not pitch_passes(PITCH):
        print("pitch failed the gate", file=sys.stderr)
        return 1
    save_pitch(PITCH)
    return 0


if __name__ == "__main__":
    raise SystemExit(sell())
