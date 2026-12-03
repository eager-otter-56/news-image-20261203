# main.py — news-image-20261203 entry: "The World in One Day —
# Thursday 3 December 2026". A single-image broadsheet of the day's
# world news, drawn with Python 3.13 stdlib only (no PIL, no network).
# Liberation glyphs baked at the exact sizes used, blitted 1:1.
# Writes $MAKEFUN_OUTPUT_DIR/entry.png (1024x1024, mode 0644),
# deterministically: two runs are byte-identical.
import base64
import json
import os
import struct
import sys
import zlib

# ---------------------------------------------------------------- atlas
# Embedded glyph atlas: zlib-compressed (header JSON + 1-bit bitmaps),
# base64, split into 2000-char lines. Baked at build time from the
# Liberation family (SIL OFL 1.1; see LICENSE).
ATLAS = (
    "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"
)


def _load_atlas():
    raw = zlib.decompress(base64.b64decode("".join(ATLAS)))
    hlen = int.from_bytes(raw[:4], "big")
    head = json.loads(raw[4:4 + hlen].decode("utf-8"))
    bits = raw[4 + hlen:]
    glyphs = {}
    for key, size, ch, adv, w, h, xoff, yoff, off in head["glyphs"]:
        glyphs[(key, size, ch)] = (adv, w, h, xoff, yoff, off)
    return glyphs, bits, head["caps"]


GLYPHS, BITS, CAPS = _load_atlas()
ISSUES = []


def glyph(key, size, ch):
    g = GLYPHS.get((key, size, ch))
    if g is None:
        ISSUES.append("missing glyph %r %s%d" % (ch, key, size))
        return None
    return g


def text_width(key, size, s):
    w = 0
    for ch in s:
        g = glyph(key, size, ch)
        if g is not None:
            w += g[0]
    return w


# ---------------------------------------------------------------- canvas
W = 1024
H = 1024


class Canvas:
    def __init__(self, w, h, rgb):
        self.w = w
        self.h = h
        self.px = bytearray(rgb) * (w * h)

    def set(self, x, y, rgb):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(rgb)

    def rect(self, x, y, w, h, rgb):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(rgb) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.px[i:i + (x1 - x0) * 3] = row

    def border(self, x, y, w, h, rgb, t=1):
        self.rect(x, y, w, t, rgb)
        self.rect(x, y + h - t, w, t, rgb)
        self.rect(x, y, t, h, rgb)
        self.rect(x + w - t, y, t, h, rgb)

    def circle(self, cx, cy, r, rgb):
        for yy in range(cy - r, cy + r + 1):
            dx = int((r * r - (yy - cy) * (yy - cy)) ** 0.5) if abs(yy - cy) <= r else -1
            if dx >= 0:
                self.rect(cx - dx, yy, 2 * dx + 1, 1, rgb)

    def ring(self, cx, cy, r, rgb, t=2):
        for k in range(t):
            rr = r - k
            for yy in range(cy - rr, cy + rr + 1):
                d = (rr * rr - (yy - cy) * (yy - cy))
                if d < 0:
                    continue
                dx = int(d ** 0.5)
                self.set(cx - dx, yy, rgb)
                self.set(cx + dx, yy, rgb)

    def poly(self, pts, rgb):
        # Scanline fill, even-odd rule.
        ys = [p[1] for p in pts]
        for y in range(max(0, min(ys)), min(self.h, max(ys) + 1)):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                self.rect(int(xs[i]), y, max(1, int(xs[i + 1]) - int(xs[i])), 1, rgb)

    def line(self, x0, y0, x1, y1, rgb, t=1):
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        steps = max(dx, dy, 1)
        for i in range(steps + 1):
            x = x0 + (x1 - x0) * i // steps
            y = y0 + (y1 - y0) * i // steps
            self.circle(x, y, t // 2, rgb) if t > 1 else self.set(x, y, rgb)

    def blit(self, x, y, w, h, xoff, yoff, off, rgb):
        stride = (w + 7) // 8
        for yy in range(h):
            row = BITS[off + yy * stride: off + (yy + 1) * stride]
            dy = y + yoff + yy
            if dy < 0 or dy >= self.h:
                continue
            for xx in range(w):
                if row[xx // 8] & (0x80 >> (xx % 8)):
                    self.set(x + xoff + xx, dy, rgb)

    def text(self, x, baseline, key, size, s, rgb):
        cx = x
        for ch in s:
            g = glyph(key, size, ch)
            if g is None:
                continue
            adv, w, h, xoff, yoff, off = g
            if w and h:
                self.blit(cx, baseline, w, h, xoff, yoff, off, rgb)
            cx += adv
        return cx - x

    def text_c(self, cx, baseline, key, size, s, rgb):
        return self.text(cx - text_width(key, size, s) // 2, baseline, key, size, s, rgb)

    def text_r(self, rx, baseline, key, size, s, rgb):
        return self.text(rx - text_width(key, size, s), baseline, key, size, s, rgb)


def wrap(s, key, size, maxw):
    words = s.split(" ")
    lines = []
    cur = ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if text_width(key, size, trial) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- png
def write_png(path, cv):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * cv.w * 3:(y + 1) * cv.w * 3]

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    os.chmod(path, 0o644)
    return len(png)

# ---------------------------------------------------------------- palette
CREAM = (244, 238, 224)
WHITE = (255, 255, 255)
NAVY = (16, 38, 74)
NAVY2 = (12, 28, 48)
RED = (176, 32, 32)
INK = (24, 24, 24)
EDGE = (176, 164, 140)
MUTED = (90, 84, 70)
GREEN = (34, 139, 34)
BLUE = (30, 90, 180)
AMBER = (196, 128, 0)
GOLD = (212, 175, 55)

CHIP = {"CONFIRMED": GREEN, "OFFICIAL": BLUE, "REPORTED": AMBER, "CLAIM": RED}

# Region colours (used for the strip chips, card scene bands, map dots).
REGION = {
    "MID EAST": (176, 90, 20),
    "E ASIA": (178, 34, 34),
    "N AMER": (30, 90, 160),
    "EUROPE": (40, 120, 80),
    "S ASIA": (140, 60, 140),
    "OCEANIA": (20, 140, 160),
    "SE ASIA": (200, 160, 0),
    "LAT AM": (90, 140, 30),
    "AFRICA": (160, 110, 20),
    "UKR/RUS": (90, 90, 180),
}

# ---------------------------------------------------------------- data
# Every story verified against a primary wire carrying a 3 Dec 2026
# timestamp (see SOURCES.md). Times are UTC where the record verifies
# one; "" prints a dash. Chip key: CONFIRMED / OFFICIAL / REPORTED.
HEROES = [
    dict(n=1, lines=["SYRIA AID", "CLEARED"], body="Trump clears US military aid",
         chip="OFFICIAL", time="17:32", src="REUTERS", region="MID EAST",
         stats=[("NOV 20", "SIGNED"), ("2 YRS", "AFTER")], scene="syria"),
    dict(n=2, lines=["KIM GOES", "HOME"], body="First state visit in 44 years",
         chip="CONFIRMED", time="21:39", src="YONHAP", region="E ASIA",
         stats=[("7TH", "VISIT"), ("1982", "LAST VISIT")], scene="kim"),
    dict(n=3, lines=["SENATE", "OKS BILL"], body="Bill lets victims sue for files",
         chip="CONFIRMED", time="17:00", src="AP", region="N AMER",
         stats=[("VOICE", "VOTE"), ("TRUMP", "NEXT")], scene="senate"),
]

CARDS = [
    dict(n=4, head="EU boards shadow tanker", badge="SOUFIA 1",
         chip="CONFIRMED", time="17:47", src="AP", region="EUROPE", scene="ship"),
    dict(n=5, head="Syria embassy reopens", badge="14 YEARS",
         chip="OFFICIAL", time="", src="ANADOLU", region="MID EAST", scene="embassy"),
    dict(n=6, head="Pakistan blast kills 3 pupils", badge="3 KILLED",
         chip="REPORTED", time="", src="DPA", region="S ASIA", scene="warn"),
    dict(n=7, head="Bougainville bid rejected", badge="97.7% YES",
         chip="OFFICIAL", time="", src="PINA", region="OCEANIA", scene="parl"),
    dict(n=8, head="Maceo Parker dies at 83", badge="AGE 83",
         chip="CONFIRMED", time="20:35", src="AP", region="N AMER", scene="music"),
    dict(n=9, head="GivingTuesday gifts $4.4bn", badge="$4.4BN",
         chip="CONFIRMED", time="22:04", src="AP", region="N AMER", scene="money"),
    dict(n=10, head="School meals: less sugar", badge="30 DAYS",
         chip="OFFICIAL", time="21:30", src="AP", region="N AMER", scene="school"),
    dict(n=11, head="India to expand parliament", badge="RAJYA SABHA",
         chip="OFFICIAL", time="", src="AFP", region="S ASIA", scene="parl"),
    dict(n=12, head="World Bank trims PH outlook", badge="OUTLOOK CUT",
         chip="OFFICIAL", time="", src="MANILA TIMES", region="SE ASIA", scene="bank"),
    dict(n=13, head="Duterte fights ICC case", badge="THE HAGUE",
         chip="REPORTED", time="", src="DVB", region="SE ASIA", scene="scales"),
    dict(n=14, head="Haiti opens new hospital", badge="OPENED",
         chip="REPORTED", time="", src="MANILA TIMES", region="LAT AM", scene="hospital"),
    dict(n=15, head="Thaksin acquitted", badge="ACQUITTED",
         chip="REPORTED", time="", src="MANILA TIMES", region="SE ASIA", scene="gavel"),
]

ALSO = [
    (16, "17:19", "REPORTED", "Lead azide blast: no toxic plume", "AP", "N AMER"),
    (17, "", "OFFICIAL", "Pacific tuna limit set at 56,096 t", "WCPFC", "OCEANIA"),
    (18, "", "REPORTED", "Iran ship sinks in Caspian, 11 missing", "MANILA TIMES", "MID EAST"),
    (19, "", "REPORTED", "Rain floods southern California", "MANILA TIMES", "N AMER"),
    (20, "", "OFFICIAL", "Pope confirms SSPX excommunication", "AFP", "EUROPE"),
    (21, "", "CONFIRMED", "Amazon cuts more jobs", "REUTERS", "N AMER"),
    (22, "", "REPORTED", "UK summons Russian envoy", "MANILA TIMES", "EUROPE"),
    (23, "", "REPORTED", "Italy warns of Israel sanctions", "MANILA TIMES", "MID EAST"),
    (24, "", "REPORTED", "41 elephants die of thirst in Botswana", "MANILA TIMES", "AFRICA"),
    (25, "", "REPORTED", "Chanel brings its house to Rome", "AP", "EUROPE"),
]

REGIONS = [("MID EAST", 4), ("N AMER", 7), ("EUROPE", 4), ("S ASIA", 2),
           ("SE ASIA", 3), ("OCEANIA", 2), ("E ASIA", 1), ("LAT AM", 1),
           ("AFRICA", 1)]
TIMES = ["17:00", "17:19", "17:32", "17:47", "20:35", "21:30", "21:39", "22:04"]

DATECHECK = [
    ("BUFFETT DIES", "1 DEC"), ("ZAPORIZHZHIA", "1 DEC"),
    ("NJ SHOOTING", "2 DEC"), ("MAURITANIA", "2 DEC"),
    ("GAIA MAP", "2 DEC"), ("BRED BANK", "1 DEC"),
    ("GLASSES BAN", "2 DEC"), ("HUANG", "NOT YET"),
]

# Map pins: (n, lon, lat, dx, dy) for heroes+cards; dots for ALSO.
PINS = [(1, 36, 33, 0, 0), (2, 116, 40, 0, 0), (3, -77, 39, 0, 0),
        (4, 59, 22, 0, 0), (5, 33, 40, 0, 0), (6, 71, 34, 0, 0),
        (7, 147, -6, 0, 0), (8, -118, 34, 0, 0), (9, -74, 41, 0, 0),
        (10, -77, 39, 0, 10), (11, 77, 29, 0, 0), (12, 121, 15, 0, 0),
        (13, 4, 52, 0, 0), (14, -72, 19, 0, 0), (15, 100, 14, 0, 0)]
DOTS = [(16, -93, 42), (17, -170, -15), (18, 50, 40), (19, -110, 33),
        (20, 12, 42), (21, -122, 48), (22, 0, 51), (23, 35, 32),
        (24, 25, -22), (25, 16, 44)]


# ---------------------------------------------------------------- helpers
def chip_box(cv, x, y, label, h=18):
    """Solid colour chip with white bold text; returns width used."""
    w = text_width("SB", 16, label) + 12
    cv.rect(x, y, w, h, CHIP[label])
    cv.text(x + 6, y + h - 4, "SB", 16, label, WHITE)
    return w


def num_badge(cv, x, y, n, color=RED):
    cv.circle(x + 9, y + 9, 9, color)
    cv.ring(x + 9, y + 9, 9, WHITE, 1)
    s = str(n)
    cv.text(x + 10 - text_width("SB", 16, s) // 2, y + 14, "SB", 16, s, WHITE)


def scene_band(cv, x, y, w, h, kind, region):
    """Small geometric scene motif on a region-colour band."""
    base = REGION[region]
    cv.rect(x, y, w, h, base)
    dk = (max(0, base[0] - 70), max(0, base[1] - 70), max(0, base[2] - 70))
    lt = (min(255, base[0] + 90), min(255, base[1] + 90), min(255, base[2] + 90))
    cx = x + w // 2
    cy = y + h // 2
    if kind == "ship":
        cv.rect(x + 18, cy + 2, w - 36, 8, WHITE)
        cv.rect(cx - 2, y + 4, 4, h - 12, WHITE)
        cv.poly([(cx - 2, y + 4), (cx + 26, cy - 2), (cx - 2, cy - 2)], WHITE)
        cv.line(x + 8, cy + 12, x + w - 8, cy + 12, lt, 2)
    elif kind == "embassy":
        cv.rect(cx - 26, cy - 4, 52, h // 2 + 2, WHITE)
        cv.poly([(cx - 30, cy - 4), (cx, cy - 16), (cx + 30, cy - 4)], RED)
        cv.rect(cx - 2, y + 2, 3, 10, WHITE)
        cv.rect(cx + 1, y + 2, 12, 6, RED)
    elif kind == "warn":
        cv.poly([(cx, y + 3), (cx + 20, cy + 12), (cx - 20, cy + 12)], GOLD)
        cv.rect(cx - 2, cy - 6, 4, 10, INK)
        cv.circle(cx, cy + 6, 2, INK)
    elif kind == "parl":
        for i in range(5):
            cv.rect(x + 14 + i * 16, cy - 8, 6, 18, WHITE)
        cv.rect(x + 8, cy - 12, w - 16, 5, WHITE)
        cv.rect(x + 8, cy + 10, w - 16, 4, WHITE)
    elif kind == "music":
        for dx, dy in ((-18, -4), (2, 2), (20, -8)):
            cv.circle(cx + dx, cy + dy, 5, WHITE)
            cv.rect(cx + dx + 4, cy + dy - 14, 2, 14, WHITE)
        cv.line(cx - 13, cy - 18, cx + 25, cy - 22, WHITE, 2)
    elif kind == "money":
        cv.circle(cx - 14, cy, 10, GOLD)
        cv.circle(cx + 12, cy, 10, GOLD)
        cv.text(cx - 14, cy + 6, "SB", 16, "$", INK)
        cv.text(cx + 12, cy + 6, "SB", 16, "$", INK)
    elif kind == "school":
        cv.rect(cx - 18, cy - 8, 36, 20, WHITE)
        cv.line(cx - 18, cy - 1, cx + 18, cy - 1, dk, 2)
        cv.line(cx - 18, cy + 6, cx + 18, cy + 6, dk, 2)
        cv.circle(cx + 24, cy - 10, 6, RED)
    elif kind == "bank":
        cv.poly([(cx - 30, cy - 6), (cx, cy - 18), (cx + 30, cy - 6)], WHITE)
        for i in range(4):
            cv.rect(cx - 24 + i * 14, cy - 4, 5, 16, WHITE)
        cv.rect(cx - 30, cy + 12, 60, 3, WHITE)
    elif kind == "scales":
        cv.rect(cx - 1, cy - 12, 2, 24, WHITE)
        cv.rect(cx - 22, cy - 12, 44, 3, WHITE)
        cv.poly([(cx - 26, cy + 2), (cx - 14, cy + 2), (cx - 20, cy + 10)], GOLD)
        cv.poly([(cx + 14, cy + 2), (cx + 26, cy + 2), (cx + 20, cy + 10)], GOLD)
    elif kind == "hospital":
        cv.rect(cx - 4, cy - 12, 8, 24, WHITE)
        cv.rect(cx - 12, cy - 4, 24, 8, WHITE)
    elif kind == "gavel":
        cv.line(cx - 16, cy + 8, cx + 16, cy - 8, WHITE, 5)
        cv.rect(cx - 24, cy + 8, 20, 4, WHITE)
        cv.rect(cx + 4, cy - 12, 20, 4, WHITE)


def hero_scene(cv, x, y, w, h, kind):
    if kind == "syria":
        cv.rect(x, y, w, h, (222, 178, 110))
        cv.circle(x + w - 46, y + 20, 14, (240, 120, 40))
        cv.rect(x, y + h - 26, w, 26, (150, 110, 60))
        for bx in (14, 78, 150, 214):
            cv.rect(x + bx, y + h - 44, 52, 18, (90, 62, 32))
            cv.rect(x + bx + 8, y + h - 52, 36, 8, (90, 62, 32))
        cv.rect(x + 16, y + 8, 46, 10, RED)
        cv.rect(x + 16, y + 18, 46, 10, WHITE)
        cv.rect(x + 16, y + 28, 46, 10, INK)
        cv.circle(x + 28, y + 23, 2, (34, 139, 34))
        cv.circle(x + 50, y + 23, 2, (34, 139, 34))
    elif kind == "kim":
        cv.rect(x, y, w, h, (150, 20, 20))
        for sx in (30, 90, 150, 210, 270):
            cv.circle(x + sx, y + 12, 4, GOLD)
        cv.rect(x + 20, y + h - 30, w - 40, 22, (40, 10, 10))
        for wx in range(30, w - 40, 26):
            cv.rect(x + wx, y + h - 26, 16, 10, GOLD)
        for cx in (60, 140, 220, 300):
            cv.rect(x + cx, y + 26, 8, 22, WHITE)
        cv.rect(x + 40, y + 22, 280, 5, WHITE)
    elif kind == "senate":
        cv.rect(x, y, w, h, (28, 58, 110))
        for sx in (24, 70, 120, 200, 260, 310):
            cv.circle(x + sx, y + 10, 2, WHITE)
        cv.poly([(x + w // 2 - 52, y + h - 18), (x + w // 2 + 52, y + h - 18),
                 (x + w // 2, y + 8)], WHITE)
        cv.circle(x + w // 2, y + 14, 6, WHITE)
        for cx in (w // 2 - 40, w // 2 - 14, w // 2 + 8, w // 2 + 34):
            cv.rect(x + cx, y + h - 34, 7, 18, WHITE)
        cv.rect(x + w // 2 - 58, y + h - 16, 116, 5, WHITE)

# ---------------------------------------------------------------- layout
def check(cond, msg):
    if not cond:
        ISSUES.append(msg)


def draw_masthead(cv):
    cv.rect(0, 0, W, 77, NAVY)
    cv.text(14, 20, "SB", 19, "THE WORLD IN ONE DAY", (232, 226, 210))
    check(text_width("XB", 68, "Thursday 3 December 2026") <= 798, "date too wide")
    cv.text(14, 66, "XB", 68, "Thursday 3 December 2026", WHITE)
    for i, s in enumerate(["25 DATED STORIES", "9 WORLD REGIONS", "EVERY STORY DATED"]):
        cv.text_r(1010, 24 + i * 18, "SB", 16, s, WHITE)


def draw_strap(cv):
    cv.rect(0, 77, W, 20, RED)
    s = "SYRIA AID CLEARED  \u00b7  KIM GOES HOME  \u00b7  SENATE OKS BILL"
    check(text_width("SB", 19, s) <= 1000, "strap too wide")
    cv.text_c(512, 91, "SB", 19, s, WHITE)


def draw_numbers(cv):
    cv.rect(0, 97, W, 86, NAVY2)
    stats = [("25", "STORIES"), ("9", "REGIONS"), ("3", "HEROES"),
             ("12", "CARDS"), ("10", "ALSO"), ("8", "WIRE TIMES")]
    cw = W // 6
    for i, (num, lab) in enumerate(stats):
        cx = i * cw + cw // 2
        cv.text_c(cx, 162, "SB", 93, num, WHITE)
        cv.text_c(cx, 178, "SB", 16, lab, (200, 205, 220))
        if i:
            cv.rect(i * cw, 107, 1, 66, (60, 80, 120))


def draw_region_strip(cv):
    cv.rect(10, 183, 1004, 40, WHITE)
    cv.border(10, 183, 1004, 40, EDGE)
    segs = []
    total = 0
    for name, n in REGIONS:
        w = 12 + 6 + text_width("SR", 16, "%s %d" % (name, n))
        segs.append((name, n, w))
        total += w + 14
    total -= 14
    check(total <= 984, "region strip too wide")
    x = (W - total) // 2
    for name, n, w in segs:
        cv.rect(x, 190, 12, 12, REGION[name])
        cv.text(x + 18, 201, "SR", 16, "%s %d" % (name, n), INK)
        x += w + 14
    t = "UTC WIRE TIMES  " + "  ".join(TIMES)
    check(text_width("SR", 16, t) <= 984, "timeline too wide")
    cv.text_c(512, 219, "SR", 16, t, MUTED)


def draw_hero(cv, h, px, py):
    w = 332
    cv.rect(px, py, w, 250, WHITE)
    cv.border(px, py, w, 250, EDGE)
    hero_scene(cv, px, py, w, 66, h["scene"])
    num_badge(cv, px + 6, py + 6, h["n"])
    for i, ln in enumerate(h["lines"]):
        check(text_width("XB", 61, ln) <= 318, "hero %d line too wide" % h["n"])
        cv.text(px + 7, py + 118 + i * 54, "XB", 61, ln, NAVY)
    check(text_width("SR", 19, h["body"]) <= 316, "hero %d body too wide" % h["n"])
    cv.text(px + 8, py + 196, "SR", 19, h["body"], INK)
    cw = chip_box(cv, px + 8, py + 206, h["chip"])
    if h["time"]:
        cv.text(px + 8 + cw + 8, py + 220, "SR", 16, h["time"], MUTED)
    cv.text_r(px + w - 8, py + 220, "SR", 17, h["src"], MUTED)
    for i, (val, lab) in enumerate(h["stats"]):
        bx = px + 8 + i * 164
        cv.rect(bx, py + 230, 152, 16, (232, 226, 210))
        s = val + " " + lab
        check(text_width("SB", 19, val) + 4 + text_width("SR", 16, lab) <= 144,
              "hero %d stat too wide" % h["n"])
        cv.text(bx + 4, py + 243, "SB", 19, val, NAVY)
        cv.text(bx + 8 + text_width("SB", 19, val), py + 243, "SR", 16, lab, INK)


def draw_card(cv, c, cx, cy):
    w = 245
    cv.rect(cx, cy, w, 108, WHITE)
    cv.border(cx, cy, w, 108, EDGE)
    scene_band(cv, cx, cy, w, 30, c["scene"], c["region"])
    num_badge(cv, cx + 4, cy + 4, c["n"])
    bw = text_width("SB", 16, c["badge"]) + 10
    cv.rect(cx + w - 8 - bw, cy + 6, bw, 18, INK)
    cv.text(cx + w - 8 - bw + 5, cy + 19, "SB", 16, c["badge"], WHITE)
    lines = wrap(c["head"], "SB", 28, 229)
    check(len(lines) <= 2, "card %d headline %d lines" % (c["n"], len(lines)))
    for i, ln in enumerate(lines[:2]):
        cv.text(cx + 8, cy + 54 + i * 28, "SB", 28, ln, INK)
    cw = chip_box(cv, cx + 8, cy + 88, c["chip"], 16)
    if c["time"]:
        cv.text(cx + 8 + cw + 6, cy + 101, "SR", 16, c["time"], MUTED)
    cv.text_r(cx + w - 8, cy + 101, "SR", 17, c["src"], MUTED)


def draw_also(cv):
    cv.rect(8, 809, 620, 215, WHITE)
    cv.border(8, 809, 620, 215, EDGE)
    cv.text(18, 830, "SB", 22, "ALSO ON THURSDAY \u2014 10 MORE STORIES", NAVY)
    for i, (n, t, chip, head, src, region) in enumerate(ALSO):
        y = 838 + i * 18
        cv.text(18, y + 13, "SB", 16, str(n), RED)
        cv.text(48, y + 13, "SR", 16, t if t else "\u2014", MUTED)
        cw = chip_box(cv, 92, y, chip, 16)
        hx = 92 + cw + 8
        sw = text_width("SR", 16, src)
        check(text_width("SR", 16, head) <= 620 - 8 - hx - sw - 8,
              "also %d headline too wide" % n)
        cv.text(hx, y + 13, "SR", 16, head, INK)
        cv.text_r(620, y + 13, "SR", 16, src, MUTED)


def draw_map(cv):
    cv.rect(636, 809, 380, 96, NAVY2)
    cv.text(646, 827, "SB", 16, "WHERE IT HAPPENED", WHITE)
    x0, y0, mw, mh = 642, 830, 368, 72
    def mx(lon):
        return x0 + int((lon + 170) / 360.0 * mw)
    def my(lat):
        return y0 + int((75 - lat) / 130.0 * mh)
    land = (226, 220, 198)
    conts = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
         (-75, 45), (-80, 32), (-97, 26), (-105, 20), (-115, 30), (-125, 40),
         (-150, 60)],
        [(-80, 10), (-60, 5), (-35, -5), (-40, -20), (-55, -35), (-70, -55),
         (-75, -40), (-80, -20)],
        [(-10, 36), (0, 44), (-5, 50), (5, 58), (10, 60), (20, 70), (30, 70),
         (40, 60), (30, 50), (20, 45), (10, 38)],
        [(-17, 15), (-10, 30), (10, 35), (30, 32), (43, 12), (50, 10),
         (40, -5), (35, -25), (20, -35), (12, -18), (8, 4), (-8, 5)],
        [(40, 70), (60, 72), (90, 75), (120, 72), (150, 70), (170, 66),
         (160, 60), (140, 40), (130, 35), (120, 20), (105, 10), (95, 15),
         (80, 8), (70, 20), (60, 25), (50, 30), (40, 45)],
        [(113, -22), (130, -12), (142, -11), (150, -22), (150, -37),
         (140, -38), (130, -32), (115, -35)],
    ]
    for cont in conts:
        cv.poly([(mx(lo), my(la)) for lo, la in cont], land)
    for n, lon, lat, dx, dy in PINS:
        num_badge(cv, mx(lon) - 9 + dx, my(lat) - 9 + dy, n)
    for n, lon, lat in DOTS:
        cv.circle(mx(lon), my(lat), 3, WHITE)
        cv.ring(mx(lon), my(lat), 3, RED, 1)


def draw_datecheck(cv):
    cv.rect(636, 909, 380, 115, WHITE)
    cv.border(636, 909, 380, 115, EDGE)
    cv.text(646, 927, "SB", 16, "DATE CHECK \u2014 NOT 3 DECEMBER", RED)
    for i, (name, tag) in enumerate(DATECHECK):
        col = i % 2
        row = i // 2
        s = "%s %s" % (name, tag)
        check(text_width("SR", 16, s) <= 176, "datecheck too wide: " + s)
        cv.text(646 + col * 184, 942 + row * 13, "SR", 16, s, INK)
    cv.text(646, 999, "SR", 16, "CONFIRMED=MANY \u00b7 OFFICIAL=AUTHORITY", MUTED)
    cv.text(646, 1013, "SR", 16, "REPORTED=ONE OUTLET \u00b7 CLAIM=ONE SIDE", MUTED)


def build():
    cv = Canvas(W, H, CREAM)
    draw_masthead(cv)
    draw_strap(cv)
    draw_numbers(cv)
    draw_region_strip(cv)
    for i, h in enumerate(HEROES):
        draw_hero(cv, h, 8 + i * 338, 223)
    for i, c in enumerate(CARDS):
        draw_card(cv, c, 8 + (i % 4) * 253, 473 + (i // 4) * 112)
    draw_also(cv)
    draw_map(cv)
    draw_datecheck(cv)
    return cv


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    cv = build()
    path = os.path.join(outdir, "entry.png")
    nbytes = write_png(path, cv)
    print("wrote %s %d bytes" % (path, nbytes))
    print("FIT-CHECK: %d issues" % len(ISSUES))
    for it in ISSUES:
        print("  ISSUE: " + it)


if __name__ == "__main__":
    main()
