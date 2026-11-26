#!/usr/bin/env python3
"""One-Liner Laughs -- make.fun entry.

Writes exactly one funny line to /output/entry.txt: the joke about a
dog that learned to fetch slippers, then turned the errand into a
delivery service for the neighbour -- and started charging for it.

Stdlib only. No network, no secrets, nothing read from outside this
repository. The output path can be overridden with ENTRY_OUTPUT for
local testing; the grader runs it with the default /output/entry.txt.
"""

import os

# The chosen line (95 characters, inside the 1-200 gate).
LINE = (
    "I taught my dog to fetch my slippers. "
    "He brings them to the neighbor and bills me for delivery."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def single_line(text):
    """Collapse a text to one line: strip the edges and fold any
    internal whitespace runs, including newlines, into single spaces."""
    return " ".join(text.split())


def check_gate(text):
    """Check the competition gate: UTF-8 text, 1-200 characters, not
    only whitespace, and a single line. Returns (ok, reason)."""
    if text == "":
        return False, "empty"
    if text.strip() == "":
        return False, "only whitespace"
    if "\n" in text or "\r" in text:
        return False, "more than one line"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return False, "length %d outside %d-%d" % (
            len(text), MIN_CHARS, MAX_CHARS)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return False, "not UTF-8 encodable: %s" % exc
    return True, "ok"


def write_line(path, text):
    """Write the line to path, creating its directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def read_line_back(path):
    """Read the written file back as UTF-8 text."""
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def verify(path, text):
    """Verify the written file passes the gate and is byte-identical
    to the chosen line. Returns (ok, details dict)."""
    written = read_line_back(path)
    ok_gate, gate_reason = check_gate(written)
    details = {
        "characters": len(written),
        "gate": gate_reason,
        "byte_identical": written == text,
    }
    return ok_gate and details["byte_identical"], details


def main():
    line = single_line(LINE)
    ok_line, reason = check_gate(line)
    if not ok_line:
        raise SystemExit("Chosen line fails the gate: %s" % reason)
    path = write_line(OUTPUT_PATH, line)
    ok, details = verify(path, line)
    print("Wrote %d characters to %s" % (details["characters"], path))
    print("Gate: %s" % details["gate"])
    print("Byte-identical read-back: %s" % details["byte_identical"])
    if not ok:
        raise SystemExit("Verification FAILED: %s" % details)
    print("Verification PASSED")


if __name__ == "__main__":
    main()
