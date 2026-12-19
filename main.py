"""Houseplant's One-Line Complaint: Comedy Sprint.

One text message from a houseplant forgotten for a week: it rewrote
its will, the cat gets the sunlight, the owner gets the empty pot.
93 characters, one line, stdlib only.
"""

import os

LINE = (
    "A week without water, so I rewrote my will — the cat gets "
    "my sunlight, you get the empty pot."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
