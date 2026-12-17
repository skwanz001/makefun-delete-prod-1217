"""Leave one polite line after deleting production by mistake."""

import os

LINE = (
    "Dear team, please forgive me — I deleted production while you were out. "
    "I watered the plants, left the porch light on, and I'll stay late to "
    "help rebuild every row."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
