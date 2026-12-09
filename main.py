#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

The program keeps a single joke about being lazy, runs it through every
rule of the contest gate (1-200 characters, one line, one sentence, no
double spaces, ends with a period), prints it, and saves it to
/output/entry.txt so the judge reads exactly that text and nothing else.
"""

from pathlib import Path
import os
import sys

LINE = "My to-do list and I have an agreement: it stays on the fridge, I stay on the couch, and neither of us ever mentions it again."

DEFAULT_OUTPUT = "/output/entry.txt"


def problems(text):
    """Return a list of every gate rule the text breaks (empty means valid)."""
    rules = [
        (1 <= len(text) <= 200, "line is %d characters; the gate allows 1-200" % len(text)),
        ("\n" not in text and "\r" not in text, "line must fit on one line"),
        (text.count(".") == 1, "line must be a single sentence with one period"),
        (text.endswith("."), "line must end with a period"),
        ("  " not in text, "line must not contain a double space"),
        (text == text.strip(), "line must not start or end with whitespace"),
    ]
    return [message for passed, message in rules if not passed]


def main(argv):
    faults = problems(LINE)
    if faults:
        for fault in faults:
            print("invalid line: " + fault, file=sys.stderr)
        return 1
    destination = (
        Path(argv[1])
        if len(argv) > 1
        else Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
        if os.environ.get("MAKEFUN_OUTPUT_DIR")
        else Path(DEFAULT_OUTPUT)
    )
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(LINE.encode("utf-8"))
    destination.chmod(0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
