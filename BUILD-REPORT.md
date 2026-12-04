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

## FIX-UP (2026-12-04, post-submission, LOCAL ONLY — not submitted)

An external AI review of the entry image (items ①–⑪) was worked
through item by item against main.py, SOURCES.md and the actual
render. Micro-edits only: no block moved, no story or hero
changed, composition untouched. The reviewer had read a
downscaled render of TWO images (ours + another entrant's), and
several items describe the other page or are misreads.

- ① FIXED — Numbers-band superscripts are story numbers by
  design; a two-line micro-legend ("superscript = / story
  number", sans9 grey) now sits in the band's existing label
  cell under "IN NUMBERS". No block shifted.
- ② PARTLY FIXED / PARTLY NOT REAL — Caption punctuation fixed:
  "pin 13 the Atlantic flyby" → "pin 13, the Atlantic flyby".
  The Hormuz pin is NOT off its place: pin 7 (the reviewer
  called it ⑧; our 8 is Gaza) sits at the audited strait
  coordinates (56.3, 26.6). It only *looks* inland because the
  schematic draws Eurasia as one land blob with no Gulf
  coastline; no truthful nudge exists. The European "cluster"
  (pins 2 Kyiv / 11 Brussels, with 8 Gaza / 10 Saudi nearby) is
  likewise genuine geography on a 310×62 schematic — every pin
  verified at its SOURCES lon/lat; moving them would falsify
  positions.
- ③ NOT REAL — No swap: the ALSO tuple is ("AFRICA", "41
  elephants die of suspected thirst", "MANILA TIMES"), matching
  SOURCES item 23 (a Botswana story reported by the Manila
  Times). The OCEANIA row (PNG / Bougainville / PINA) is
  separately correct, and sources are right-aligned per row.
- ④ NOT REAL — The page carries exactly one magnitude: M5.4
  (USGS) for the Çorum quake. No M5.3 exists anywhere in the
  page data, and there is no Australian quake on this page
  (that is the other entrant's image). AFAD's M5.5 is recorded
  in SOURCES; the page consistently uses the USGS value.
- ⑤ FIXED — A compact STATUS CHIPS key (same wording as the
  footer key) now sits in the masthead's existing right-side
  whitespace, right-aligned at x=1000, clear of the date
  (which ends at x≈727; the key starts at x≈793). Footer key
  retained; nothing moved.
- ⑥ FIXED (micro only) — Hero 3's scene tag "−13.7% IN A DAY"
  → "−13.7%", removing one of the three "in a day" repeats
  (strip + headline keep theirs). Hero selection and emphasis
  unchanged — rebalancing those would alter the composition.
- ⑦ PARTLY NOT REAL / PARTLY FIXED — There is no duplicated
  date: the masthead date appears once ("THURSDAY / IN
  NUMBERS" is the numbers band's label, not a second date).
  The unclear "16 IN BRIEF" in the count line is now
  "16 BRIEFS" — same line, same size.
- ⑧ NOT REAL — Every scene tag is drawn by one function at one
  anchor (bottom-right of the scene: heroes x+w−9, y+100 of a
  122-tall scene; cards x+w−7, y+27 of a 46-tall scene).
  Verified uniform on the full-size render; no stray tag found.
- ⑨ FIXED — Per-hero wrap widths (new optional "hlw", also
  used by FIT-CHECK): hero 1 at 295 wraps "Huang grilled:
  Nvidia / chips 'are being smuggled' / to China" (no line ends
  on "to"); hero 3 at 285 wraps "Bitcoin plunges 13.7% in /
  a day on quantum scare" (no line ends on "in a"). Wording and
  facts unchanged.
- ⑩ FIXED — EXCLUDED-strip annotations unified to one
  parenthesised scheme ("Mauritania boat disaster (first
  reported 1–2 Dec)"); item separators were already "·"
  throughout (the "—" sits inside the strip's heading label,
  not between items). "MYKHEL" → "MYKHEL (INDIA)" in the ALSO
  chess row (measured fit 290 ≤ 316).
- ⑪ SKIPPED-BY-CONSTRAINT — Recolouring the kickers / strip /
  EXCLUDED label would alter the design, which the user
  forbade. (For the record, the CLAIM chip is purple, not red;
  the red elements are the strip, kickers and EXCLUDED label.)

No factual correction was needed, so SOURCES.md is unchanged.

Re-verification after the fix-up (all measured):
- entry.png: 164,764 bytes, sha256
  574a45716d02f810cdf77933134512a6407ec39669584c543767bf29a5a8a4dd,
  1024×1024, mode 0644.
- Deterministic: two server-form runs (python3 -P -s, neutral
  cwd) byte-identical; the work-v2 copy matches both.
- FIT-CHECK: 0 issues (29 = 13 + 16; counts/numbering audit
  unchanged).
- Metrics (local saturation/luminance approximation):
  colourful@300 = 23.77% (gate 12–28%); dark@full = 21.42%
  (gate ≥10%).
- 300px QA (viewed): date, numbers band with the new legend,
  all three hero headlines legible. Full-size views of every
  changed area (masthead key, band legend, hero 1 + hero 3
  wraps and tag, map caption, ALSO chess row, EXCLUDED strip)
  all clean.
- NOT published, NOT bundled, NOT submitted — local edits only,
  per the user's instruction.
