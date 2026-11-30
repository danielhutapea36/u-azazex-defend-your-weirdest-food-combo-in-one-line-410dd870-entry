"""Defend Your Weirdest Food Combo in One Line.

A deterministic program (Python standard library only, no network,
no randomness, no wall-clock) that writes a single defended food
combination to /output/entry.txt and verifies the write by reading
the file back and comparing it byte for byte.
"""

import os

LINE = (
    "Instant noodles folded into white bread: two carbs, one crunch "
    "of shallots, and the exact sandwich my childhood packed for itself."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Check the line against the competition gate (1-199 chars)."""
    if not text:
        raise ValueError("line must not be empty")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if len(text) > 199:
        raise ValueError("line is %d characters, over the 199 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line with no newline characters")
    if any(ord(char) < 32 for char in text):
        raise ValueError("line must not contain control characters")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    return text


def main():
    text = validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt does not hold the line")
    print("Wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
