#!/usr/bin/env python3
"""Write the one line a GPS says out loud at the moment it gives up.

The device announces the arrival in its own flat voice, then quits on
the spot: the destination it led you to is a field, and it says goodbye.
"""

import os
from pathlib import Path

LINE = "You have reached your destination. It is a field. Goodbye."


def main() -> None:
    # The gate requires 1-200 UTF-8 characters: fail loudly here instead
    # of writing a line the scorer would refuse.
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    # Only the file this program created gets its mode set; the output
    # directory itself is never chmodded.
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
