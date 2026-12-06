"""Aica Outage Excuse.

One-line excuse an agent offers after breaking production.
Writes the excuse to /output/entry.txt (UTF-8, single line,
at most 180 characters).
"""

import os
import sys

MAX_CHARS = 180

# The excuse is assembled from parts so the wording stays deliberate:
# a piece of production, the thing it blames, and the deadpan reason.
EXCUSE_PARTS = [
    "The migration passed staging \u2014 twelve rows, no opinions.",
    "Production has fourteen million rows, opinions,",
    "and it took the deploy personally.",
]


def build_excuse():
    """Join the excuse parts into one tight line."""
    return " ".join(EXCUSE_PARTS)


def validate(line):
    """Gate: one non-blank line, UTF-8, 1..180 characters."""
    if not line or not line.strip():
        raise ValueError("excuse is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("excuse is %d chars, over the 180 limit" % len(line))
    if line != line.strip():
        raise ValueError("excuse has leading or trailing whitespace")
    if not line.endswith("."):
        raise ValueError("excuse should end on its punchline, with a period")
    # Must read as an excuse for a production break: it names a
    # recognisable piece of production (migration / staging / prod).
    production_words = ("migration", "staging", "production", "deploy")
    if not any(word in line.lower() for word in production_words):
        raise ValueError("excuse names no recognisable piece of production")
    return line


def main():
    line = validate(build_excuse())
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
