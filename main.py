"""One-line confession: the worst advice actually followed."""
import os
from pathlib import Path

TEXT = "'Just wing it,' they said. I did - and my presentation winged it too: blank slides, forty witnesses."
LIMIT = 140


def write_entry() -> str:
    assert 1 <= len(TEXT) <= LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
