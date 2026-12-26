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
    # The gate accepts UTF-8 text of 1 to 200 characters; refuse to
    # write anything outside it rather than ship an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
