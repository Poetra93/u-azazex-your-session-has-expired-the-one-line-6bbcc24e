"""Write the expired-session notice as one painful line."""

import sys
from pathlib import Path

LINE = (
    "Session expired for your security. Please log in again; we kept "
    "your account safe by throwing away everything you just did."
)


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
