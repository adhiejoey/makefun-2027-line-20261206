#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry copier.

Reads the single-sentence prediction from entry.txt (shipped in this
repository), validates it against the competition gate, and writes it
byte-identical to <output>/entry.txt.

Output directory: $MAKEFUN_OUTPUT_DIR, else /output (the grader's path).
Standard library only — no network, no third-party imports.
"""

import os
import re
import sys

HEDGE_WORDS = (
    "mungkin", "bisa jadi", "kemungkinan", "maybe", "might", "could",
    "possibly", "probably", "likely", "perhaps", "may be", "could be",
    "if ", "unless",
)

MAX_CHARS = 200


def fail(message):
    print(f"gate failed: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")

    with open(source, "r", encoding="utf-8") as f:
        text = f.read()

    # The gate counts the entry text; the file carries one trailing newline
    # for POSIX hygiene, which is stripped for validation and output.
    entry = text.strip()

    if not entry:
        fail("entry is empty or whitespace only")
    if len(entry) > MAX_CHARS:
        fail(f"entry is {len(entry)} characters, over the 200 limit")
    if "\n" in entry or "\r" in entry:
        fail("entry must be a single line")
    # Exactly one sentence: a single sentence-ending mark, at the very end.
    terminators = sum(entry.count(c) for c in ".!?")
    if terminators != 1 or entry[-1] not in ".!?":
        fail("entry must be exactly one sentence")
    lowered = entry.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            fail(f"entry contains hedging language: {word!r}")
    # The bounty is a prediction about Bitcoin, gold or AI in 2027: the
    # entry must name the year and one of the three topics, as whole words.
    if "2027" not in entry:
        fail("entry must predict something in 2027")
    words = re.findall(r"[a-z]+", lowered)
    if not any(topic in words for topic in ("bitcoin", "gold", "ai")):
        fail("entry must predict something about Bitcoin, gold or AI")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)

    print(f"wrote {out_path} ({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
