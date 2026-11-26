#!/usr/bin/env python3
"""The Funniest Honest Appliance Error — make.fun bounty
u-xvader-the-funniest-honest-appliance-error-adec4450

Writes a single honest error line from a robot vacuum to /output/entry.txt.

The fault is real: a robot vacuum whose navigation sensor keeps it circling
the same patch of floor. The laugh is the machine admitting it cannot stop
and asking the human to move the rug — flat, put-upon, and entirely true.
"""

import os

ENTRY = "E-07: I have cleaned this same spot 47 times. There is nothing here. I cannot stop. Please move the rug."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    # Clear only the contents of /output; never remove the directory itself,
    # because the grader mounts it root-owned.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
