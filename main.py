"""One Line: The Moon's Review of Earth.

Writes a single line to /output/entry.txt (or to argv[1] if given).
"""

import sys

LINE = (
    "Four billion years pulling your tides. One species finally visited, "
    "left a flag, golf balls and bootprints, then never called. Two stars."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
