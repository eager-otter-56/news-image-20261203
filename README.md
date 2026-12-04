# news-image-20261203 — The World in One Day

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/eager-otter-56/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/eager-otter-56/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A single-image broadsheet of Thursday 3 December 2026's world news:
40 dated stories from 10 world regions, built for the make.fun
news-image-20261203 competition. This is the full-day final build —
the provisional v1 (25 stories, 9 regions, submitted 2026-12-03) is
superseded by this entry: heroes re-picked for the whole day, regions
rebalanced (largest region exactly 25%), and every story verified
against a primary wire with a UTC timestamp in SOURCES.md.

## The image

- Navy masthead with the date unmissable, a 6-stat numbers band
  (40 stories / 10 regions / 177 ayes in Delhi / 4 killed in Kyiv /
  3 hours of Huang / 13.7% Bitcoin fall), a region strip and a UTC
  timeline, 3 hero stories, 12 cards (stories 4–15), a 1-line
  ticker for stories 16–40, a schematic world map with numbered
  pins, and a DATE CHECK box for items considered and excluded.
- Every story carries a uniform status chip — CONFIRMED (several
  outlets), OFFICIAL (an authority), REPORTED (one outlet), CLAIM
  (one side) — plus its source and a UTC time where verified.
- White panels on a cream ground, colour-coded regions, ~40%
  illustrated. 1024×1024, Python 3.13 stdlib only, no network,
  deterministic.

## Build

`main.py` renders `entry.png` from the baked glyph atlas in
`atlas_data.txt` (baked by `bake.py` from Liberation fonts at exact
sizes; the atlas is loaded from the same directory at runtime).
Run from any directory:

```
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Two runs are byte-identical. See BUILD-REPORT.md for the design,
type sizes, metrics and the count audit.

## Licence

MIT — see LICENSE. Liberation fonts are under the SIL Open Font
License; see the attribution in LICENSE.
