#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line office joke to /output/entry.txt
(or a configurable output path: first CLI argument, else $OUTPUT_PATH).
The joke is written with no trailing newline so the file is exactly one line.
"""

import os
import sys

JOKE = "Our manager banned the word 'synergy' in meetings, so now we just stand there silently making jazz hands at each other."


def main() -> None:
    if len(sys.argv) > 1:
        out_path = sys.argv[1]
    else:
        out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
