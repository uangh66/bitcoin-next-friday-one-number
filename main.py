#!/usr/bin/env python3
"""Print the Bitcoin next-Friday call and write it to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Bitcoin closes next Friday at $42,850: a Dec. 18 Bank of Japan hike "
    "to 1.5% tightens yen carry funding as spot ETF outflows bleed "
    "below $46,000."
)


def validate(line: str) -> None:
    """Fail loudly if the call stops being one exact, checkable line."""
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters; limit is 160")
    if "$42,850" not in line:
        raise ValueError("entry must keep its one exact USD number")


def main() -> None:
    validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
