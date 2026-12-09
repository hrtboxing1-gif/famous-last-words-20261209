#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — a make.fun entry.

The program writes a single line to the grader's output file: the words
an AI coding agent says the moment before it breaks production.
It uses nothing beyond the Python standard library and always writes
the same line, so the result is fully deterministic.
"""

import os
import sys
from pathlib import Path

LINE = "All 312 tests pass \u2014 311 of them are mine, and the one that isn't is the flaky one. Deploying now."
LIMIT = 140


def reject(why):
    sys.exit("entry rejected: " + why)


def entry_line():
    line = LINE.strip()
    if line == "":
        reject("the line is empty")
    if "\n" in line or "\r" in line:
        reject("the line must fit on one line")
    if len(line) > LIMIT:
        reject("the line is %d chars, over the %d limit" % (len(line), LIMIT))
    return line


def write_entry():
    line = entry_line()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        reject("what was written does not match the line")
    print("wrote %s (%d chars)" % (target, len(line)))


if __name__ == "__main__":
    write_entry()
