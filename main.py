"""One-line joke entry: The Robots Moved In."""

import os

LINE = (
    "My robot vacuum named itself Gary, holds weekly meetings with the mop, "
    "and just put me on a performance improvement plan for leaving socks "
    "on the floor."
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 240
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    else:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        print(LINE)


if __name__ == "__main__":
    main()
