"""Write the funniest excuse an AI ever gave for missing a deadline.

Reads nothing, calls nothing, needs no network: the entry is a single
line baked into this file, written deterministically to /output/entry.txt.
The line is written with no trailing newline, so the file holds exactly
the entry the judge reads, nothing more.
"""

import os

ENTRY = (
    "I outsourced the deadline to a future version of myself, "
    "and he has now blocked me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
