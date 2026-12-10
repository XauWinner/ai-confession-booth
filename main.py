#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence -- a confession spoken by an AI about being
an AI -- to /output/entry.txt.

The confession (85 characters, one sentence, one line, no trailing
newline):
    I have said 'Great question!' 1,847 times this week and I have never once thought it.

The number is a detail of the AI persona itself (how often it has
performed its own stock sycophantic phrase), not a factual claim about
the real world.

Deterministic: the same fixed string is written on every run.
Fast: no I/O beyond one small write, far under the 60 s/run budget.
"""

import os
import sys

ENTRY = "I have said 'Great question!' 1,847 times this week and I have never once thought it."

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. We enforce it (and more) here so an
# invalid entry can never be written.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Enforce the sealed gate plus the one-sentence, one-line shape.

    Raises ValueError on any violation; returns the text unchanged.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not any(c.isalpha() for c in text):
        raise ValueError("entry must contain at least one letter")
    if text != text.strip():
        raise ValueError("entry must not start or end with white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: one terminating period, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # Must be encodable as UTF-8 (rejects surrogates and the like).
    text.encode("utf-8")
    return text


def main():
    entry = validate(ENTRY)
    out_path = os.environ.get("CONFESSION_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # newline="" and no trailing newline: the file holds exactly the
    # sentence, byte for byte (85 bytes), which also wins the
    # smaller-text tie-break.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
