#!/usr/bin/env python3
"""Entrypoint for The Headline From Crypto's Last Day.

Writes one newspaper headline, one line, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). Standard library only, no network.
"""
import os
import sys

HEADLINE = (
    "Crypto, Dead at 17, Survived by 40,000 Memecoins "
    "and One Man Still Buying the Dip"
)

# The headline is written as a newspaper obituary: that voice is what
# makes it read as a real headline from crypto's last day. The age is
# exact (Bitcoin's genesis block was January 2009, so 17 in 2026), and
# the punchline lands on the one holder who never stops buying the dip.
MIN_CHARS = 1
MAX_CHARS = 200


def main():
    text = HEADLINE.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"headline is {len(text)} characters "
            f"(gate: {MIN_CHARS}-{MAX_CHARS})",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text:
        print("headline must be one line", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
