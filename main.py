#!/usr/bin/env python3
"""Make.fun entry: One Sentence to Grow AgentQuest.

Writes exactly one sentence to entry.txt in the output directory,
exactly as the grader reads it. Standard library only, no network,
no clock, no randomness: fully deterministic. The sentence is 216
characters, one sentence, and it names a concrete change to the
existing check-in and badge loop.
"""

import os

SENTENCE = (
    "After each daily check-in, show a shareable Passport card with the "
    "player's streak and latest badge plus a one-tap challenge to a friend, "
    "so every check-in invites the next player and every streak recruits a "
    "new one."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
