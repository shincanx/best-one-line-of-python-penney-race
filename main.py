"""Penney's game in one line of Python.

Non-transitive coin-flip race: the opponent picks HHT, we pick THH after
seeing it, and flip until either pattern appears as three flips in a row.
Theory says THH beats HHT about 3 times in 4 — the second move wins.
The one-liner below simulates 999 races and prints the win rate.
"""

import os

ONE_LINER = "import random;random.seed(42);r=lambda s: s if s.endswith(('HHT','THH')) else r(s+random.choice('HT'));print(f\"Penney's game: you pick HHT, I pick THH — I win {100*sum(r('').endswith('THH') for _ in range(999))/999:.1f}% of 999 races — the second move beats the first\")"

assert "\n" not in ONE_LINER and 1 <= len(ONE_LINER) <= 500, "entry must be one line, 1-500 chars"

with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ONE_LINER)

print("wrote entry.txt:", len(ONE_LINER), "chars")
