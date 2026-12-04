# Build report — news-image-20261203 v2 (winners'-composition remodel)

Built 2026-12-04 in work-v2/, LOCAL ONLY (no publish, bundle or
submit — the parent drives those).

## What it is

A remodel of the Dec-3 edition in the merged composition of the
two current #1 pages (Dec 3: ade-alam; Dec 4: voryxis): navy
masthead + red sub-headline strip, footnoted "THURSDAY IN
NUMBERS" band, 3 heroes with detailed drawn scenes + WHY IT
MATTERS lines, 10 numbered cards, a world map with pins 1–13
audited against story locations, a 16-brief ALSO panel, a DATE
CHECK strip, footer + chip key. 29 stories (13 mains + 16 ALSO)
across all six continents.

## Content and dating

- Heroes re-verified by this builder against primary wires
  (Reuters / Al Jazeera / AP / Interfax / NASA / EC; see
  SOURCES.md for the per-story UTC basis): Huang's Senate
  Banking Committee grilling (15:00 UTC), the Kyiv Oasis mall
  strike, 4 killed (~06:50 UTC), Bitcoin −13.7% (19:15 UTC
  print).
- Note: the hearing was the Senate **Banking** Committee (the
  brief said Commerce; the wires are unambiguous — Banking,
  chair Tim Scott).
- **Mauritania boat disaster: EXCLUDED to DATE CHECK.** First
  reported 1–2 Dec (Reuters 1 Dec; IOM statement datelined
  Dakar/Geneva 2 Dec). The only 3 Dec development found is a
  Xinhua item (Nouakchott, Dec. 3) reporting the Mauritanian
  coast guard had no confirmed information of a sinking — a
  denial about a 1–2 Dec story, not a 3 Dec event.
- Spain's parliament vote (29 Nov) → DATE CHECK, as briefed.
- November +2.05°C heat analysis → DATE CHECK: the Copernicus
  preliminary data were analysed by AFP and published 2 Dec, so
  under the strict rule it is not a 3 Dec main (the Dec-3 #1
  page runs it as a hero; we do not). The genuinely-3-Dec WMO
  El Niño statement runs as ALSO brief 20.
- StarHub–Ensign sale: announced Friday 4 Dec (Reuters) — not
  carried at all.
- Two chips carry a date instead of a clock time (Hormuz CLAIM,
  Nepal OFFICIAL): the wires published no UTC clock time for
  either, and no time is invented anywhere on the page.

## Verification (all measured, this builder)

- entry.png: 161,154 bytes, sha256
  3abb91357de2b1008e07bb9785a6ec9048a55ae9be790a3cdd372808a5876561,
  1024×1024, mode 0644.
- Deterministic: two server-form runs (python3 -P -s, neutral
  cwd) byte-identical; the work-v2 copy matches both.
- FIT-CHECK: 0 issues (29 = 13 + 16; numbering 1–13 continuous;
  numbers-band refs all point at real stories; every headline /
  body / WHY / source row measured against its box with the same
  glyph metrics the renderer uses; continent set = all six).
- Metrics: colourful@300 = 25.97% (gate 12–28%); dark@full =
  16.88% (gate ≥10%).
- 300px QA (viewed): masthead date, all six numbers-band stats
  and all three hero headlines legible; heroes/cards/map/ALSO/
  DATE CHECK all read. Full-size view: scenes, pins and chips
  clean; pin positions audited against the lon/lat table in
  SOURCES.md (pins 1/5 and 4/9 sit close — Washington/Ottawa and
  Delhi/Kathmandu are genuinely close; every pin is on its
  story's place).

## Engineering notes

- Python 3.13 stdlib only, no PIL, no network in main.py. Text
  is real Liberation glyphs baked locally at the exact sizes
  used (bake_atlas.py, a build tool that is not part of the
  entry) and embedded as zlib+base85 alpha atlases; main.py
  blits them 1:1 — no hand-drawn fonts, no downscaled atlases.
- LICENSE is pure MIT text; the Liberation OFL attribution
  lives in README.md (an appended attribution in LICENSE failed
  the OSI check on the sibling Dec-4 build).
- Layout discipline learned from the sibling builds: hero
  bodies ≤2 lines and card bodies ≤2 lines at the chosen sizes,
  card sources on their own row above the chip — all enforced by
  the in-program FIT-CHECK rather than by eye.
