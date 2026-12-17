"""One-line confession: the worst advice actually followed."""
import os
from pathlib import Path

TEXT = "'Just wing it,' they said. I did - and my presentation winged it too: blank slides, forty witnesses."
LIMIT = 140
# The confession: advice taken, disaster delivered.
# "Wing it" is the setup every reader recognises.
# Blank slides are the cost, named plainly.
# Forty witnesses make the embarrassment countable.
# No lesson spelled out; the wreckage teaches it.
# One line, because shame needs no paragraph.
# The entry file gets exactly this line and a newline.
# Shorter would lose the audience size that stings.


def write_entry() -> str:
    assert 1 <= len(TEXT) <= LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
