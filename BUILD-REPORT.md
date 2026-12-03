# Build report — v1 (news-image-20261203, PROVISIONAL)

**Status: LOCAL ONLY. Not published, not bundled, not submitted.**
Built to the v1 brief: the NI29 v6 design (carrier-split + the five
GLM judge-debrief prescriptions) applied to Thursday 3 December
2026, from what the wires had verifiably reported by ~09:30 JST
while the UTC day had just begun. A full-day final builder follows
on 4 December.

## Output

- `entry.png`: 1024×1024 PNG, 54,723 bytes (≤ 1 MiB), mode 0644.
- sha256 `500ef6c9f259fbc253ba05e70b390c4bdb9ef7dc10c14882f56f0c7651f22d31`
  (after the navy-darkening fix below; before it, `f39357f9…` at
  54,707 bytes with the same layout)
- Deterministic: two server-form runs (`python3 -P -s` from a
  neutral cwd, fresh output dirs) are byte-identical.
- Runtime: Python 3.13 stdlib only (base64, json, os, struct, sys,
  zlib). No PIL, no network. Internal fit-check prints **0
  issues**: no missing glyphs, no text overflow anywhere.
- No main.py from any earlier edition was read, printed or catted
  at any point; main.py was written fresh with the write/edit tools.

## House metrics (final PNG)

- colourful@300 (ffmpeg bicubic 300px downscale; share of pixels
  with max−min > 40 and max > 60): **26.02%** — gate 12–28%. ✓
- dark@full (share with r, g, b all < 70): **16.04%** — gate
  ≥ 10%. ✓

Fix — colourful@300 over the ceiling: the first render scored
33.37%. The numbers band and the map panel used a navy whose
max−min (58) counted as colourful. Darkening the numbers band
and the map panel to (12, 28, 48) (max−min 36, no longer
colourful) brought the score to 26.02% and lifted dark@full from
13.57% to 16.04%. The masthead navy (16, 38, 74) was left
untouched so the colour score stayed comfortably above the floor.

## 300px QA (top gate)

Viewed at 300px wide: the date "Thursday 3 December 2026", the
six numbers-band numerals, and all three hero headlines are
clearly legible; card headlines and the ALSO lead words read;
chips read as clean coloured marks. No smeared walls. The
masthead kicker's ink starts at y=7 (7 clear navy rows above it)
— the v6 clipping bug (ink at y=2) was checked for explicitly
and is absent here.

## Counts audit (verified programmatically against the shipped data)

- Numbering is continuous **1–25**: heroes 1–3, cards 4–15,
  ALSO ticker 16–25. The masthead claim "25 dated stories" and the
  ALSO title "10 MORE STORIES" are exactly true.
- Region counts sum to 25 and match the printed strip: N Amer 7,
  Mid East 4, Europe 4, SE Asia 3, S Asia 2, Oceania 2, E Asia 1,
  Lat Am 1, Africa 1 — printed claim "9 world regions" is true.
- **All 25 stories carry a status chip** in the same visual form
  (solid colour rect, white Sans Bold 12-cap text): CONFIRMED green,
  OFFICIAL blue, REPORTED amber. (No CLAIM story qualified for v1.)
- UTC times appear only where the research record verifies one —
  exactly 8 on the page: 17:00, 17:19, 17:32, 17:47, 20:35, 21:30,
  21:39, 22:04. No time was invented; ticker rows without a
  verified time print a dash.
- Dating rule applied: the wire items timestamped after 17:00 UTC
  on 2 Dec were already 3 Dec in GMT+7 and east and were carried by
  3 Dec Asia-Pacific editions. Two tempting items were excluded on
  this rule: the New Jersey shooting (04:56–05:29 UTC 2 Dec — 2 Dec
  in every time zone) and the Zaporizhzhia truce proposal (1 Dec).

## How the five GLM prescriptions were implemented

1. **Numbers band + big illustrated heroes kept.** Six
   64px-cap numerals in a navy band; three hero panels with
   40px-cap serif headlines, scene bands with motifs (Syrian flag
   and skyline, Kim's train and Great Hall, the Capitol dome) and
   a stat-pair data zone each. Heroes occupy 3 × 332 × 250 px ≈
   24.3% of the canvas.
2. **Uniform verification net.** Every story — heroes, all 12
   cards, and every one of the 10 ALSO lines — carries the same
   chip in the same form, plus its source; verified UTC times sit
   next to the chip (hero/card rows) or in the ticker's time slot.
3. **Stated counts exactly true.** Masthead prints 25 stories /
   9 regions; the region strip's counts sum to the same 25; the
   continuous numbering reaches exactly 25 (audited above).
4. **DATE CHECK v2.** All 8 exclusions from the research record
   are listed with their actual dates, and the chip definitions
   are printed inside the box. The Huang grilling is tagged
   NOT YET (scheduled 3 Dec, not yet held at build time).
5. **ALSO as a strict 1-line ticker.** One tidy column of 10;
   every line is number · time-or-dash · chip · headline ·
   source, right-aligned sources. It reads as a checklist that
   was actually completed.

## Type sizes (cap heights, all baked at exact size, blitted 1:1)

| Layer | Font | Cap |
|---|---|---|
| Numbers-band numerals | Liberation Sans Bold | 64 |
| Masthead date | Liberation Serif Bold | 45 |
| Hero headlines | Liberation Serif Bold | 40 |
| Hero stat values | Liberation Sans Bold | 13 |
| Card headlines | Liberation Sans Bold | 19 |
| Section titles | Liberation Sans Bold | 15 |
| Strap | Liberation Sans Bold | 13 |
| Chips & small labels | Liberation Sans Bold | 12 |
| Hero body lines | Liberation Sans | 13 |
| Card sources | Liberation Sans | 12 |
| Ticker, times, small print | Liberation Sans | 12 |

Nothing below the 10px cap-height floor. Sans everywhere except
serif bold for the masthead date and hero headlines. Embedded
glyph data is packed into 15 long lines (2,000-char chunks) in
`main.py`; the payload was verified byte-identical to the
build-time baker output before the engine was written.

## Design

Illustrated colour broadsheet: navy masthead, red strap, navy
numbers band, white panels on a cream ground (edge rule), colour-
coded regions, red reserved for claims and key markers. At the
judge's ~300px view the date, numbers and hero headlines carry
the first glance; the verification net is the reading-size
evidence.

## Content decisions worth noting

- Provisional scope: only what the wires had verifiably reported
  by ~09:30 JST. N Amer is the largest region (7/25) because the
  verifiable early set is dominated by US-evening news; the final
  builder on 4 Dec should rebalance as the full day fills in.
- No CLAIM story qualified for v1 (nothing on the page carries a
  red CLAIM chip); the chip key still prints all four definitions.
- Hero data numerals are value+label pairs at 13px cap, not the
  v6 table's 26-cap bar labels: the 152px stat boxes cannot hold
  a 26-cap value plus its label, so the pair was kept small and
  legible rather than dropping the label. All floors in the v1
  brief are still met.
- Map pins are schematic: pin 10 (school-meals story, Washington)
  is offset 10px below pin 3 (Senate, Washington) and the
  southern-California dot is nudged east so it does not sit on
  the Los Angeles pin; exact positions are in SOURCES.md.

## Files

`main.py` (the whole entry, stdlib only), `entry.png`,
`SOURCES.md` (all 25 stories + 8 exclusions with provenance),
`README.md`, `LICENSE` (MIT, with `SPDX-License-Identifier: MIT`
and the Liberation OFL attribution).
