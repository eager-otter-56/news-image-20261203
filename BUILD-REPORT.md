# BUILD-REPORT — news-image-20261203, full-day final

## Result

- `entry.png`: 60,648 B, sha256
  `8f56f9b3c1924d6fa0a2b3c84aa1c5b93203053d8555ec778be7a59eeb88256a`
- Determinism: two runs from a neutral cwd are byte-identical.
- FIT-CHECK: 0 issues (no headline wraps past 2 lines, all counts audit).
- Metrics: colourful@300 **22.99%** (gate 12–28%), dark@full **37.85%**
  (gate ≥10%).
- 300px QA: date, numbers band, all 3 hero headlines, card headlines,
  ticker, map and DATE CHECK all legible; structure reads at judge size.
- Content: **40 stories / 10 regions**. Heroes: (1) Huang grilled —
  Senate hearing, chips-smuggled admission, 15:00 UTC; (2) Kyiv mall
  strike, 4 killed, 3rd straight day, 06:50 UTC; (3) Bitcoin −13.7%,
  worst day since FTX, NSA quantum warning, 10:30 UTC.

## Counts audit (all true, all in SOURCES.md)

- Regions: N Amer 10, Europe 8, Mid East 6, SE Asia 4, S Asia 2,
  Lat Am 3, Africa 3, Oceania 1, Global 2, E Asia 1 = 40.
  Largest region exactly 25.0% (v1 was N Amer 7/25 = 28%).
- Numbers band: 40 dated stories, 10 world regions, 177 ayes
  (India delimitation bill, 177–65), 4 killed in Kyiv, 3 hours of
  Huang, 13.7% Bitcoin fall — each verified to a wire.
- Timeline (UTC): 06:50 Kyiv, 09:16 Delhi, 10:30 Bitcoin low,
  15:00 Huang, 17:00 Senate, 17:32 Syria, 20:07 Trump, 22:54 Brazil.
- DATE CHECK: 8 excluded items with reason tags (7 OTHER DAY,
  1 NOT YET); 4 more record-only in SOURCES.md. Per-item dates live
  in SOURCES.md; the image shows the item + reason tag.

## Design (NI29 v6, unchanged)

High contrast × picture-first × colour: navy masthead, red numerals,
colour-coded regions, numbered-pin map, white panels on cream ground
(EDGE RULE), left tall hero panel, top stories big, cards densely
illustrated (~40%). Five GLM judge-debrief prescriptions applied:
(1) numbers band kept; (2) uniform status chip (CONFIRMED green /
OFFICIAL blue / REPORTED amber / CLAIM red) + UTC time on EVERY story;
(3) stated counts exactly true; (4) ALSO as a strict 1-line ticker
(number, time-or-dash, chip, headline, source); (5) DATE CHECK v2
with reason tags.

## Type

Real Liberation glyphs baked at exact sizes and blitted 1:1
(`bake.py` → `atlas_data.txt`, 18 lines of 2,000-char base64).
Sans body; serif bold only for the masthead date and hero headlines.
Sizes: masthead date SE45, hero headlines SE40, card headlines SB19,
section titles SB15, body/labels SB13/SR13, chips SB12, ticker SR12,
numbers-band numerals SB64 (digits, 66px cap height). Nothing below
10px cap height. No hand-drawn stroke fonts, no downscaled atlases.

## What changed vs v1 — and why it is better

- 25 → 40 stories, 9 → 10 regions; the full UTC day is covered, not
  just the morning the provisional was built from.
- Heroes re-picked for the full day: v1's heroes (Senate Epstein
  bill, Syria aid, Kim goes home) are demoted to cards 4–6, and the
  three biggest full-day stories lead instead — the Huang hearing
  outcome, the Kyiv mall strike, and Bitcoin's −13.7% day.
- Balance fixed: N Amer 28% → 25%, and the new stories spread across
  SE Asia, Lat Am, Africa and Oceania (v1 had no Oceania story).
- Layout bugs found by full-size inspection and fixed: masthead date
  (807px) no longer collides with the counts (counts moved to the
  kicker row); numbers band reordered so 177 and 13.7 no longer touch
  and 13.7 is white like the others; hero bodies shortened to one
  measured line and stats shortened to fit the 316px panel; card
  geometry re-spaced (scene 20px, headlines at +26/+47, chip at +67,
  time now positioned from the measured chip width); map pins
  re-spread to match the schematic continents; DATE CHECK restructured
  to 2 cols × 4 rows with the chip key on the title line.
- Honest judgement: better than v1 on content (breadth, balance,
  full-day heroes) and on layout (every overlap found at full size is
  fixed, all QA gates pass). Two small trade-offs vs v1: the DATE
  CHECK chip key on the image names the four statuses without their
  full definitions (definitions are in SOURCES.md), and DATE CHECK
  items show the reason tag but not the item's date on the image
  (dates are in SOURCES.md). Neither affects any counted story.
  Dev win rate is not quoted as expected standing — it flatters.

## Build notes

- `main.py` is fresh-authored for this edition (no prior edition's
  code was read). Python 3.13 stdlib only, no network, writes
  `$MAKEFUN_OUTPUT_DIR/entry.png` mode 0644.
- The atlas payload lives in `atlas_data.txt` (loaded from the
  script's own directory) because a single giant write truncated an
  earlier builder's output. `bake.py` is build-time only and is not
  part of the runtime entry.
