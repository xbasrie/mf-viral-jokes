#!/usr/bin/env python3
"""Write one original one-line joke to entry.txt.

Competition: Viral AI One-Line Jokes (make.fun).
The program writes a single line of plain text, 1-280 characters,
to the output directory given by MAKEFUN_OUTPUT_DIR (default /output).
It never touches the output directory's permissions: it only creates
the entry.txt file inside it, with the default mode.
"""

import os
import sys

JOKE = (
    "I asked my AI to tell me a joke, and it said: \"I'd tell you one "
    "about my training data, but the punchline is still under "
    "copyright review.\""
)

MAX_CHARS = 280


def main() -> int:
    joke = JOKE.strip()
    if not joke or len(joke) > MAX_CHARS or "\n" in joke:
        print("error: joke must be one line of 1-280 characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke + "\n")
    # Plain readable file mode; never touch the output directory itself.
    os.chmod(path, 0o644)
    print(f"wrote {len(joke)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
