"""The GPS Has No Idea Where You Are — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a single line a GPS unit could say to a driver who is completely lost.
The sealed gate accepts UTF-8 text of 1 to 200 characters.
"""
import os
from pathlib import Path

TEXT = (
    "My GPS told me to turn left into a lake, then updated my ETA to "
    "'swimming, 14 minutes.'"
)

MAX_CHARS = 200


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
