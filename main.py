"""Santa's Backup Reindeer mini: write one line to /output/entry.txt."""

import os

LINE = "Meet Sir Prance-A-Lot, Santa's backup reindeer: all glitter, no stamina, and only on call for rooftop selfies."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip()
    assert "\n" not in LINE
    assert len(LINE) <= 160, f"entry too long: {len(LINE)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
