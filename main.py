#!/usr/bin/env python3
"""Write the competition artifact: one programmer horoscope, under 160 chars."""

import os
import sys

HOROSCOPE = (
    "Aquarius: Recognition finds you Thursday; your temporary script now has "
    "a dashboard, an on-call rotation, and a vice president who calls it "
    "'the platform'."
)

GATE_MAX_CHARS = 159


def horoscope():
    """The line itself. entry.txt beside this file is the editable source of
    record; HOROSCOPE is the fallback so the program stands alone. They must
    agree, so the output bytes are the same on every run either way."""
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    if not os.path.exists(source):
        return HOROSCOPE
    with open(source, encoding="utf-8") as fh:
        text = fh.read().strip()
    if text != HOROSCOPE:
        raise SystemExit("entry.txt and HOROSCOPE disagree; pick one line")
    return text


def main():
    text = horoscope()
    if not text.strip() or len(text) > GATE_MAX_CHARS:
        print("gate violation: %d chars" % len(text), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
