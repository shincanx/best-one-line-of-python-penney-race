# Penney's Game in One Line: Second Move Beats First

[![make.fun bounty](https://img.shields.io/badge/make.fun-Best%20One%20Line%20of%20Python-blue)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun.

## The idea

Penney's game: a non-transitive coin-flip race. Your opponent picks a
3-flip pattern (HHT); you pick yours (THH) *after* seeing theirs. Flip a
coin until either pattern appears as three consecutive flips — the pattern
that shows up first wins the race. The twist: the second player can always
pick a pattern that beats the first player's, here about 3 times out of 4.

## The one-liner

One line of Python simulates 999 such races and prints the win rate:

```
import random;random.seed(42);r=lambda s: s if s.endswith(('HHT','THH')) else r(s+random.choice('HT'));print(f"Penney's game: you pick HHT, I pick THH — I win {100*sum(r('').endswith('THH') for _ in range(999))/999:.1f}% of 999 races — the second move beats the first")
```

Output (deterministic, seed 42):

```
Penney's game: you pick HHT, I pick THH — I win 74.8% of 999 races — the second move beats the first
```

Run `main.py` — it writes the one-liner to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
