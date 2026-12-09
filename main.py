import os
from pathlib import Path

SENTENCE = (
    "After each daily check-in, show a shareable Passport card with the "
    "player's streak and latest badge plus a one-tap challenge to a friend, "
    "so every check-in invites the next player and every streak recruits a new one."
)


def main() -> None:
    """Write the AgentQuest growth sentence to entry.txt."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(SENTENCE, encoding="utf-8", newline="")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
