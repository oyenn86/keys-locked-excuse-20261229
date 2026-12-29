#!/usr/bin/env python3
"""Write one sentence in the voice of a key that locked itself inside."""

import os

SENTENCE = (
    "I locked myself inside because years on your hook, blamed through "
    "coat pockets and grocery-bag scrambles, earned me one quiet afternoon "
    "listening to you knock and pretending nobody was home."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except (PermissionError, OSError):
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
