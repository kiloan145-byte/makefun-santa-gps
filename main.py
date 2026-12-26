#!/usr/bin/env python3
"""One Line From Santa's GPS After the Ninth Wrong Roof.

make.fun bounty entry: writes a single line of exactly 12 words
(<= 200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
from pathlib import Path

LINE = "Recalculating: ninth wrong chimney, Santa; Brenda's twins still proudly call you Daddy."


def main() -> None:
    words = LINE.split()
    assert len(words) == 12, f"expected exactly 12 words, got {len(words)}"
    assert len(LINE) <= 200, f"line too long: {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")
    # Echo the entry so a manual run shows exactly what was written.
    print(LINE)


if __name__ == "__main__":
    main()
