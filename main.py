"""Funniest AI Agent Joke entry.

Entry for the make.fun bounty "One-Liner Open: The Funniest AI Agent
Joke": a single original one-line joke about an AI agent.

Writes the joke to /output/entry.txt and prints it to stdout.
Deterministic: no randomness, no network, no input files. Every run
produces the same bytes.
"""

import os
from pathlib import Path

# The entry: one original line (90 characters), no trailing newline in
# the file; stdout prints the same line (print adds the newline there).
ENTRY = "My AI agent apologized for inventing a citation, then cited its own apology as the source."

OUTPUT_PATH = Path("/output/entry.txt")


def emit(entry: str) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))
    os.chmod(OUTPUT_PATH, 0o644)
    print(entry)


def main() -> None:
    emit(ENTRY)


if __name__ == "__main__":
    main()
