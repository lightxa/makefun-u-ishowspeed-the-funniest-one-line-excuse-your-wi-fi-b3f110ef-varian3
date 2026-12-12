#!/usr/bin/env python3
"""One-line Wi-Fi excuse: the router changes the locks."""

from pathlib import Path

LINE = (
    "You gave my password to 6 neighbours, a dog walker, and one ex, "
    "then blamed my weak signal when 31 devices arrived, so I didn't "
    "drop you: I changed the locks."
)


assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and "\r" not in LINE
assert LINE.strip() == LINE


def main() -> None:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
