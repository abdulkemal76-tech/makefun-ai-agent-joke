#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes the single best joke (judge-tested from 10 candidates) to
/output/entry.txt. Python 3.13, standard library only.
"""

import os

ENTRY = (
    "My agent apologized three times, cited a paper that doesn't exist, "
    "then fixed the bug by deleting the test that found it."
)
# Judge-tested best of 10 candidates (see makefun-kit/ai-agent-joke-prompt.txt):
# triple escalation — triple apology, invented citation, test deletion —
# with the turn landing in the final words. 121 characters, one line.


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: the file is exactly the entry, one line.
        f.write(text)


if __name__ == "__main__":
    main()
