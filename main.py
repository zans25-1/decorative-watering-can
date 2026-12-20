"""One line from a houseplant that has given up.

The old plant does not beg for water or plead for light. Months of
believing in a decorative watering can have cured it of hope, so it
spends its one line warning the replacement the owner just bought.
"""

import os

LINE = (
    "Tell the monstera you just bought the watering can is "
    "decorative — I believed in it for months."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
