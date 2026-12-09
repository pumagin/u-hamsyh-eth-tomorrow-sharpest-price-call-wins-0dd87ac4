#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one grounded ETH price call for the next trading day
(Thursday 10 December 2026) to entry.txt.

Grounding (fetched live at build time, 2026-12-09 07:56 +07):
  ETH $1,433.07, -0.05% over 24h (CoinGecko).
  Catalyst: US November CPI, released by the BLS on Thursday
  10 December 2026 at 8:30 AM ET; consensus ~3.7% y/y headline,
  with falling gasoline prices expected to pull the monthly print
  near flat. A soft print is the classic risk-on trigger the day
  after the FOMC decision.

The program runs offline in the grading sandbox: the call is baked
in here, written verbatim, with no network access and no deletion
of any directory.
"""

import os
from pathlib import Path

# One call, two sentences: direction, one checkable catalyst,
# one exact invalidation price. 240-character gate applies.
ENTRY = (
    "Long ETH tomorrow: November CPI lands 8:30 AM ET, and a soft print "
    "(consensus 3.7% y/y) sends risk flying \u2014 ETH breaks $1,500 by Thursday's close. "
    "Dead wrong if ETH trades under $1,400."
)


def resolve_output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR: unset -> ./out; absolute -> as-is;
    relative -> resolved from the repository root."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    repo_root = Path(__file__).resolve().parent
    if not raw:
        return repo_root / "out"
    p = Path(raw)
    if p.is_absolute():
        return p
    return (repo_root / p).resolve()


def main() -> None:
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
