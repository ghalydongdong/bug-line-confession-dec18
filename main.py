#!/usr/bin/env python3
"""Entry text (<= 200 chars), written to /output/entry.txt."""
import os

PARTS = (
    'Bug: password reset emails stopped after I marked our own domain as spam ',
    'to win an argument with IT, 14 tickets ago',
)
ENTRY = "".join(PARTS)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
