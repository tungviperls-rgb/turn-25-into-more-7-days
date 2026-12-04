"""make.fun entry: Turn $25 Into More in 7 Days: One Line.

Prints one short line setting out how to turn $25 into as much money
as possible within 7 days, and writes the same line to entry.txt in
the output directory so the judge can grade the file as well as
stdout.

The route is concrete and the numbers hold up for a week: $25 of
baking ingredients becomes 120 cookies, sold at $1 each, for $120 by
Friday — $95 profit — and the first step (bake tonight) starts right
away.
"""

import os
from pathlib import Path

LINE = "Spend the $25 on flour, sugar, butter and eggs, bake 120 cookies tonight, sell them for $1 each outside the school gate — $120 by Friday, $95 profit."

assert "\n" not in LINE, "the entry must be exactly one line"
# The bounty contract: the line must touch the $25 with a real route,
# be concrete, and show numbers that hold up for a week. Fail loudly
# rather than print a line with no stake, no route, or no payoff.
assert "$25" in LINE and "120 cookies" in LINE and "$120" in LINE
assert len(LINE) <= 200, "the entry must be one short line"


def main() -> None:
    print(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
