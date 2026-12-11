"""Funniest one-line excuse for being late (variant 2)."""

import os

ENTRY = (
    "Sorry I'm late, I helped a stranger carry a sofa up 4 flights, "
    "got the 35-minute house tour, and somehow agreed to be his best man."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
