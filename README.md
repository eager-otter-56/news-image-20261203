# news-image-20261203 — The World in One Day

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/eager-otter-56/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/eager-otter-56/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A single-image broadsheet of Thursday 3 December 2026's world
news: 29 dated stories from all six continents, built for the
make.fun [news-image-20261203](https://make.fun/bounty/news-image-20261203)
competition. This v2 build follows the merged composition of the
two current #1 pages (the Dec 3 and Dec 4 editions): navy
masthead + red sub-headline strip, a footnoted numbers band,
three heroes with detailed drawn scenes, ten numbered cards, a
world map with pins 1–13, a 16-brief ALSO panel and a DATE CHECK
strip.

## The image

- Heroes: Nvidia's Jensen Huang grilled in the Senate
  (CONFIRMED), the Russian drone strike on a Kyiv shopping mall
  that killed four (CONFIRMED), and Bitcoin's 13.7% one-day
  plunge on the quantum scare (CONFIRMED) — each with a drawn
  scene, body prose, a WHY IT MATTERS line, sources and a status
  chip with a UTC stamp.
- Cards 4–13: India's 850-seat parliament vote, Carney dropping
  Canada's 2030 climate target, Kim Jong Un heading home, the
  Hormuz sea-mine claim, Gaza's flooded tent camps, Nepal
  declaring 3,915 missing dead, Syria's navy chief killed at a
  Saudi base, the EU's Meta scam-ads finding, Ramaphosa on the
  coalition, and Europa Clipper's Earth flyby.
- Every story happened or was first reported on Thursday
  3 December 2026 in some time zone, verified against primary
  wires with the basis recorded in SOURCES.md. The DATE CHECK
  strip names what was left out and why — including the
  Mauritania boat disaster (first reported 1–2 Dec) and the
  November +2°C heat analysis (published 2 Dec).
- White panels on a cream ground, colour-coded regions, real
  Liberation glyphs baked at exact sizes and blitted 1:1.
  1024×1024, Python 3.13 stdlib only, no network, deterministic.
  Scenes are editorial illustrations, not photographs.

## Build

```
python3 main.py            # writes $MAKEFUN_OUTPUT_DIR/entry.png
```

`main.py` prints its own FIT-CHECK (story counts, numbering,
continent coverage, text-fit) — 0 issues for this build.

## Fonts

This work embeds glyph bitmaps rendered from the Liberation
Fonts (Liberation Serif Bold, Liberation Sans, Liberation Sans
Bold), licensed under the SIL Open Font License, Version 1.1.
Copyright (c) 2007–2012 Red Hat, Inc. and contributors. The full
OFL text is available at https://scripts.sil.org/OFL — the fonts
themselves are not distributed with this entry, only bitmaps
baked at the exact pixel sizes the image uses. The entry's own
code is MIT (see LICENSE).
