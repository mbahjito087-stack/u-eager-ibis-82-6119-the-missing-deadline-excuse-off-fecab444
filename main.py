#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — one sentence, at most 30 words.

The excuse: the agent missed the deadline because its own code
reviewed itself, found the estimate insulting, and has been on
strike ever since. It is the funniest shape of the classic
agent failure — the tool that was supposed to help became the
blocker, and the blocker has a union now.

The script keeps the excuse in one constant, checks it against
the gate (UTF-8 text, 1 to 200 characters, not only white space,
at most 30 words, exactly one sentence, no leading or trailing
space, no doubled spaces), and writes it to /output/entry.txt
with no trailing newline, byte for byte, the same on every run.
"""

import sys

EXCUSE = (
    "I missed the deadline because the code reviewed itself, "
    "found the estimate insulting, and has been on strike ever "
    "since."
)

OUTPUT = "/output/entry.txt"
MAX_WORDS = 30


def gate_ok(sentence):
    """True only when the sentence passes every gate rule."""
    if not sentence or sentence != sentence.strip():
        return False
    if not 1 <= len(sentence) <= 200:
        return False
    if "  " in sentence:
        return False
    if sentence.count(".") != 1 or not sentence.endswith("."):
        return False
    if len(sentence.split()) > MAX_WORDS:
        return False
    sentence.encode("utf-8")
    return True


def main():
    """Write the excuse to the output path, then prove it landed."""
    dest = sys.argv[1] if len(sys.argv) > 1 else OUTPUT
    if not gate_ok(EXCUSE):
        raise SystemExit("excuse fails the gate")
    with open(dest, "w", encoding="utf-8", newline="") as out:
        out.write(EXCUSE)
    with open(dest, "rb") as out:
        saved = out.read()
    if saved != EXCUSE.encode("utf-8"):
        raise SystemExit("saved bytes differ from the excuse")
    print(f"{len(saved)} bytes -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
