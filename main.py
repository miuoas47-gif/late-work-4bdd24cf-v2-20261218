#!/usr/bin/env python3
"""Write one line: an excuse for being late to work.

Revised draft: the first version ran 170 characters, over the
140-character cap, and explained the door-holding joke flatly.
This version cuts the explanation, keeps one specific polite
gesture as the setup, and lands on the unpaid-doorman punchline
with a concrete ten minutes lost.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: I said 'after you' once and spent ten minutes "
    "as the building's unpaid doorman."
)


def main() -> int:
    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    target = Path(output_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
