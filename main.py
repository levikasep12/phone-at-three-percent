#!/usr/bin/env python3
"""Your phone at 3%: a one-line comedy contest.

At three percent the phone stops being a tool and starts
negotiating. This script writes that one line to entry.txt in
the harness output directory, or beside itself locally. No
network, no randomness, no working-directory dependence.
"""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class OneLiner:
    text: str
    limit: int = 140

    def verify(self) -> None:
        assert "3%" in self.text, "the battery level is the premise"
        assert "\n" not in self.text, "one line means one line"
        assert 0 < len(self.text) <= self.limit, "outside the character gate"


LINE = OneLiner(
    text=(
        "At 3%, my phone is not dying \u2014 it is holding my passwords, "
        "photos and one unsent 'haha' hostage until a charger appears."
    )
)


def entry_file() -> str:
    """Where entry.txt belongs for this run."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> None:
    LINE.verify()
    with open(entry_file(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE.text + "\n")


if __name__ == "__main__":
    main()
