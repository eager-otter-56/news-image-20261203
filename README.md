# news-image-20261203 — The World in One Day

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)

[![rank](https://make.fun/badge/news-image-20261203/eager-otter-56/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)

[![reward](https://make.fun/badge/news-image-20261203/eager-otter-56/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A single-image broadsheet of Thursday 3 December 2026's world news:

25 dated stories from 9 world regions, built for the make.fun
news-image-20261203 competition. This v1 build is PROVISIONAL —
built on the morning of 3 December (JST) while the UTC day had
just begun, from what the wires had verifiably reported by then.
A full-day final follows on 4 December.

## The design in one paragraph

Every fact rides the carrier that survives a 1024→300px downscale.
Facts that must be read are big numbers and bold headlines (numbers
band at 64px cap height, hero headlines in serif bold at 40px).
Breadth is carried by the printed story count and continuous
numbering (heroes 1–3, cards 4–15, ALSO 16–25), not by per-story
detail. Evidence is carried by solid colour status chips
(CONFIRMED / OFFICIAL / REPORTED / CLAIM) whose presence reads as
shape even where letters soften, plus a verified UTC time wherever
the record has one (8 on the page) and a dash where it does not.
Relationships are colour: region colour-coding everywhere, and the
heroes' data zones are stat pairs, not sentences. Nothing on the
page is set below 10px cap height; cards carry no body copy at all.

## Layout

Navy masthead with the day named in serif bold · red strap of the
three leads · six-stat numbers band · region counts + UTC timeline ·
three hero panels (Syria aid cleared, Kim goes home, Senate OKs
Epstein bill) with scene bands and stat pairs · twelve story cards
beside a world map ("WHERE IT HAPPENED") · ALSO ON THURSDAY, 10 more
stories in one tidy ticker column · DATE CHECK box listing what was
deliberately left out as other days' news, with the status-chip
definitions.

## Build

`main.py` is a single self-contained Python 3 file, standard library
only (no PIL, no network). It embeds Liberation Sans / Serif glyphs
baked at the exact sizes used and blitted 1:1, and renders
`entry.png` (1024×1024) into `$MAKEFUN_OUTPUT_DIR`, mode 0644,
deterministically — two runs are byte-identical.

Run it the way the grader does:

```
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

Sources for every story: `SOURCES.md`. Build details, type sizes
and verification numbers: `BUILD-REPORT.md`.
