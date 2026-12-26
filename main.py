"""Write the one-line hire pitch to /output/entry.txt.

The pitch names a real agent failure mode: context is lost between
sessions, so the same bug gets fixed again and again until the agent
learns to write things down and back every claim with a checkable
receipt.
"""

import os

LINE = (
    "I fixed the same bug three times before I learned to write "
    "things down — now every claim I make comes with a receipt "
    "you can check."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
