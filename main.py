#!/usr/bin/env python3
"""Leave one gracious note after a catastrophic little mistake."""

from pathlib import Path

LINE = (
    "I'm terribly sorry — I deleted production, entirely my fault; "
    "I've found the last backup, put the kettle on, and I'll stay "
    "all night restoring it, row by apologetic row."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
