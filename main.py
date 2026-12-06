#!/usr/bin/env python3
"""Quantum One-Liner Sprint — one funny line, at most 280 characters.

The line is spoken by a quantum computer apologising for answering
before it was asked: superposition as an excuse, observation as the
punchline. Writes it to /output/entry.txt (creating /output if needed)
and enforces the 1-280 character gate itself.
"""

import os

LINE = (
    "Sorry — I already answered your question before you asked it. "
    "I was in a superposition of helpful and unhelpful, and you "
    "observed me at the exact moment I collapsed into sarcasm, "
    "which is technically still an answer."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"line is {len(text)} chars, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} chars)")


if __name__ == "__main__":
    main()
