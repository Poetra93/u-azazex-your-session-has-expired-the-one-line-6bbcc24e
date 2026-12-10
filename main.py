"""Emit a single expired-session notice, punchline included."""

from pathlib import Path
from sys import argv

NOTICE = (
    "Session expired: log in again and redo the form we just deleted — "
    "for your security we kept the ads and tracking, but none of your answers."
)


def destination() -> Path:
    """Return the requested output path, defaulting to the entry file."""
    return Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")


def run() -> None:
    """Ensure the folder exists, then save the notice exactly as written."""
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(NOTICE, encoding="utf-8")


if __name__ == "__main__":
    run()
