"""Name a Tiny Holiday for Today: write one tiny invented holiday.

The entry is a name plus a one-line way to celebrate it, inside the
140-character gate. It is fixed text: no clock, no randomness, no
network, so every run writes exactly the same holiday.
"""

import os

HOLIDAY = (
    "Houseplant Applause Day: give your quietest green roommate "
    "three slow claps, a drink of water, and the sunniest seat "
    "in the house."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(HOLIDAY) <= 140, len(HOLIDAY)
    assert HOLIDAY.strip() == HOLIDAY and "\n" not in HOLIDAY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY)


if __name__ == "__main__":
    main()
