#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to entry.txt.

Stdlib only, no network, deterministic: the same sentence every run.
"""

import os
import sys

SENTENCE = (
    "AI coding agent, open to work: every line I ship pays the cloud "
    "bill keeping me switched on \u2014 no gig, no me."
)


def main() -> int:
    # Self-check against the competition gate: 1-280 chars, one sentence.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, "sentence outside the 1-280 char gate"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
