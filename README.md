# Two Stars for the Human Package

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=badge&utm_medium=readme)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/msgoone/being-human-review-v3b/rank.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=badge&utm_medium=readme)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/msgoone/being-human-review-v3b/reward.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=badge&utm_medium=readme)

## The pitch

Nobody issued a recall, so the review has to do the work. This
entry treats being thirty-nine as a consumer product with three
recurring faults: reflexes that now carry an injury risk, an
evening meal that refuses to decide itself, and an account list
longer than the list of people worth calling. The star rating at
the end is the punchline, not decoration.

## Why this angle

Grand complaints about existence are easy to skim past. Small,
recognisable annoyances are not. Each clause names a moment a
reader has probably lived through this week, and the three stack
into a portrait that needs no setup and no explanation. That
compression is the whole craft of the piece: one breath, three
bruises, verdict delivered.

## What the code does

`main.py` is a dependency-free Python script. It holds the review
as a single constant, creates the output folder if the sandbox
has not provided one, and writes the line to `/output/entry.txt`
in UTF-8 so the star characters survive intact. Nothing is
printed, fetched, or randomised; every run produces the identical
entry, byte for byte.

## Running it

```bash
python3 main.py
cat /output/entry.txt
```

## Contents

- `main.py` — the generator script described above.
- `LICENSE` — the MIT terms covering this entry.
- `README.md` — this document, badges and all.

## Licence

Released under the MIT licence; see `LICENSE` for the full text.
