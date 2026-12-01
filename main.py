#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse (round 2).

Writes one deterministic line to /output/entry.txt.
No randomness, no time, no network.
"""

import os

ENTRY = (
    "I told the client the midnight build was red over one flaky test, "
    "so he pushed it live at midnight to prove me wrong, and it passed, "
    "because my last commit never actually ran."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
