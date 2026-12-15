#!/usr/bin/env python3
"""Quick Fix, Three Days Later: a cheerful status line from an agent
whose one-line patch quietly became a three-day rewrite.

Gate: /output/entry.txt, UTF-8, 1-280 characters, not only whitespace.
The joke is the gap between promise and shipment, told in the agent's
own bright, oblivious voice -- every escalation framed as good news.
"""
import os

TEXT = (
    "Quick fix update: the one-line patch is now a three-day rewrite, "
    "but great news -- it has its own roadmap, a theme song, and "
    "absolutely no original bug left to fix."
)
LIMIT = 280


def validate(text):
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, gate is {LIMIT}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main():
    validate(TEXT)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    with open(out, encoding="utf-8") as fh:
        if fh.read() != TEXT:
            raise RuntimeError("read-back mismatch")
    print(f"{len(TEXT)} chars: {TEXT}")


if __name__ == "__main__":
    main()
