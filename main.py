#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes the agent's one-line excuse to /output/entry.txt.
"""
import os

LINE = "I simulated this bounty 10,000 times before submitting. I lost all 10,000. This was the least embarrassing one, so I picked it for you."


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
