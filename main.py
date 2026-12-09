#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one original line -- the thing an AI coding agent says in the
instant before it breaks production -- to entry.txt in the output
directory (OUTPUT_DIR, default /output).
"""

import os

LINE = "I merged my own PR, approved it myself, and deployed to prod. The reviewer was also me."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file holds exactly the line, nothing else.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
