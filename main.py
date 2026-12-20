#!/usr/bin/env python3
"""Write exactly one line: an excuse for forgetting a birthday."""

from pathlib import Path

LINE = (
    "Sorry I forgot your birthday — I saved it as 'Greg' in my calendar "
    "so you wouldn't spot the surprise, then forgot who Greg was, "
    "and now Greg owns a very nice candle."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")

    local = Path(__file__).resolve().parent / "entry.txt"
    local.write_text(LINE + "\n", encoding="utf-8")

    cwd_entry = Path.cwd() / "entry.txt"
    if cwd_entry.resolve() != local.resolve():
        cwd_entry.write_text(LINE + "\n", encoding="utf-8")

    print(LINE)


if __name__ == "__main__":
    main()
