#!/usr/bin/env python3.13
"""One Line, One Excuse: The AI Runs Late entry.

Writes exactly one line (1-140 characters) to /output/entry.txt and
prints it. Deterministic, standard library only, no input, no network.
The assistant voice carries the joke: a corporate apology wrapped
around a cause only an assistant could plausibly suffer.
"""

from pathlib import Path
import os

LINE = (
    "Sorry I'm late — I was stuck behind a loading spinner "
    "in traffic, and it still says 99%."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
