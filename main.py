"""Entry: The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line in the washing machine's voice to
/output/entry.txt. Standard library only; deterministic output.
"""

import os

LINE = (
    "You feed me your dirty laundry every week and I keep every secret. "
    "The dryer talks. I never do."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
