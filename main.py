"""The Funniest Excuse You Overslept With: write one line to entry.txt."""

import os

LINE = (
    "My watch scored my sleep 62, so I stayed in bed for extra "
    "credit and finally passed at 11:47."
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 120 characters.
    assert 1 <= len(LINE) <= 120
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
