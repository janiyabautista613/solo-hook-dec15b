# SPDX-License-Identifier: MIT
"""One-line hook for solo builders: writes the entry line to the output dir.

The line is built to stop a solo builder mid-scroll: it names their current
payoff (likes), then swaps it for a concrete one tonight (one tiny program,
a public ranking, real money for winning an AI bounty).
"""
import os
from pathlib import Path

LINE = (
    "Shipping solo for likes? Enter an AI bounty tonight: "
    "one tiny program, public ranking, real money if you win."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
