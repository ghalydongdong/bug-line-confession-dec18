"""Writes the self-incriminating bug entry to the output file."""

import os

PARTS = (
    "Bug: password reset emails stopped after I marked our own domain ",
    "as spam to win an argument with IT, 14 tickets ago",
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("".join(PARTS))


if __name__ == "__main__":
    main()
