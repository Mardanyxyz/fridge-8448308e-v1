#!/usr/bin/env python3
"""Write one line: the fridge's funniest complaint about its owner.

The joke is a small, very human act of avoidance: one lonely pickle left
in a full jar of brine, because throwing it away would make the breakup
official. The fridge, forced to keep preserving the evidence, complains.
The twist lands in the final clause, where a grocery decision turns into
a relationship status the owner refuses to update.
"""

import os
import stat
from pathlib import Path

LINE = (
    "I'm keeping one lonely pickle in a full jar of brine because "
    "you still refuse to make the breakup official."
)


def output_path() -> Path:
    """Return $OUTPUT_DIR/entry.txt when set, else /output/entry.txt."""
    directory = os.environ.get("OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def check_gate(text: str) -> None:
    """Assert the bounty gate: one line, 1 to 280 characters, not blank."""
    assert text.strip(), "entry must not be empty or only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 280, "entry must be 1 to 280 characters"


def main() -> None:
    check_gate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    raw = path.read_bytes()
    # The gate counts Unicode code points, line end included, so verify
    # the exact bytes on disk decode to the line plus one line end.
    assert raw.decode("utf-8") == LINE + "\n", "entry bytes must match"
    written = raw.decode("utf-8").rstrip("\n")
    assert written == LINE, "written entry must match the chosen line"
    check_gate(written)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
