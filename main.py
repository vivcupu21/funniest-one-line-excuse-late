#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line - the funniest excuse for being late - to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, fully deterministic:
the same bytes on every run.
"""

import os

EXCUSE = "A goose stole my left shoe this morning and refused to negotiate."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file must be exactly one line, so a
    # naive split on "\n" must yield a single element.
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
