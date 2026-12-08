"""Write the entry for make.fun's "BTC Tomorrow: Sharpest Price Call Wins"
bounty.

One sentence, one thesis: Bitcoin grinds higher toward $48,000 tomorrow on
the year-end liquidity squeeze — thin holiday books letting steady ETF
inflows do the pushing — with an exact invalidation that can be checked:
a daily close below $46,200 kills the call. The $46,200 level is not
arbitrary: it is where the current grind began, so losing it on a daily
close means the buyers who have defended every dip have stepped aside.
Direction, catalyst and invalidation are all stated, nothing is hedged.
The program writes the call to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "Tomorrow Bitcoin grinds higher toward $48,000 on the year-end liquidity "
    "squeeze, with thin holiday books letting steady ETF inflows do the "
    "pushing; a daily close below $46,200 kills the call."
)


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(TEXT) <= 400:
        sys.exit("entry must be 1 to 400 characters")
    sentences = [s for s in TEXT.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        sys.exit("entry must be one or two sentences")
    if "$48,000" not in TEXT:
        sys.exit("entry must name the expected price move")
    if "liquidity squeeze" not in TEXT:
        sys.exit("entry must name its catalyst")
    if "$46,200" not in TEXT:
        sys.exit("entry must state the invalidation level")
    if not TEXT.strip():
        sys.exit("entry must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(TEXT)} characters)")
