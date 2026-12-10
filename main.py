"""Write the expired-session notice as one painful line."""

import sys
from pathlib import Path

LINE = (
    "Session expired — log in again. We forgot your 47 minutes of unsaved work, "
    "but the tracking cookies remember everything."
)


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
