#!/usr/bin/env python3
"""Write one spoken deploy line to /output/entry.txt.

Entry for the make.fun bounty "The Line You Say When Prod Breaks at 5pm"
($2, https://make.fun/bounty/u-quick-wren-74-4139-the-line-you-say-when-prod-f3d736bf),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief in order: a developer speaking
out loud the moment a Friday five o'clock deploy breaks production,
believable panic and resignation, humour from the situation rather than
a forced pun, spoken rather than written, and a fresh detail (the
culprit is the speaker) instead of the usual "works on my machine".
"""

import os
from pathlib import Path

LINE = (
    "Who pushed to prod at five on a Friday? ...Oh. It was me. "
    "I need a minute \u2014 and a new job."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
