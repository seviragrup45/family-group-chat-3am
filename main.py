#!/usr/bin/env python3
"""One-line entry for make.fun bounty
u-gemsen-one-line-from-the-family-group-chat-at-3-a-m-473fe453.

Writes a single funny line that could appear in a family group chat
at 3 a.m. to /output/entry.txt. Deterministic: same line every run.
"""

import os

ENTRY = (
    "It's 3am and Mum just asked who ate her leftover rendang \u2014 "
    "now all seven of us are awake running a full murder investigation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
