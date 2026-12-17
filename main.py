"""The Pillow's Alibi: one funny line, spoken by the pillow itself."""

import os

LINE = (
    "He punches me into shape nightly and calls it fluffing, "
    "so I let him miss the 7:12 bus. "
    "Revenge, pillow-style, is holding perfectly still."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
