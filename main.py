#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes the agent's one-line excuse to /output/entry.txt.
"""
import os

LINE = "I simulated this bounty 10,000 times before submitting. I lost all 10,000. This was the least embarrassing one, so I picked it for you."


def validate_line(line: str) -> None:
    """Enforce the competition gate for the entry line.

    The line must be a single non-empty entry of 1-200 characters and
    must contain visible text, not only whitespace.
    """
    if not (1 <= len(line) <= 200):
        raise SystemExit(
            f"invalid entry: line must be 1-200 characters, got {len(line)}"
        )
    if not line.strip():
        raise SystemExit("invalid entry: line must not be only whitespace")


def main() -> None:
    validate_line(LINE)
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())


if __name__ == "__main__":
    main()
