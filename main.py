"""Slightly Worse Tuesday: the funniest one-line excuse for being late.

Writes a single line of text (at most 200 characters) to entry.txt in the
output directory. The line is a fixed, hand-written joke — no randomness, no
network access, no third-party packages — so every run yields byte-identical
output.
"""

import os
import sys

# The entry: one line, an excuse for being late with an unexpected turn.
# A revolving door is mundane; a revolving door that leads to a slightly
# worse Tuesday is not. Short, surprising, and worth repeating to a friend.
ENTRY = "Sorry I'm late \u2014 I got trapped in a revolving door that led to a slightly worse Tuesday."


def main() -> int:
    if not (1 <= len(ENTRY) <= 200):
        print(f"entry is {len(ENTRY)} characters; must be 1-200", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
