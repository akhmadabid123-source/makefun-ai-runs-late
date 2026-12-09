#!/usr/bin/env python3.13
"""Entry for One Line, One Excuse: The AI Runs Late.

Revision note: v1 blamed a loading spinner in traffic. That is generic
software. The fresher assumption to flip is that an assistant can simply
leave when it wants: it cannot, it waits for a human to approve. So the
excuse is a permission prompt, and the punch is the wrong button.

Writes the single line to /output/entry.txt (gate: 1-140 characters)
and prints it. No input, no network, deterministic.
"""

import os

EXCUSE = (
    "Sorry I'm late — I needed a human to click Allow "
    "before leaving, and he clicked Snooze instead."
)


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main() -> None:
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
