#!/usr/bin/env python3
"""news-image-20261203 FINAL — The World in One Day, Thursday 3 Dec 2026.
Python 3.13 stdlib only. Draws entry.png (1024x1024) from the baked
Liberation glyph atlas in atlas_data.txt (same directory) and the
verified story set below. No network. Deterministic.
"""
import base64
import json
import os
import struct
import sys
import zlib

W = 1024
H = 1024
ISSUES = []

CREAM = (242, 235, 214)
WHITE = (255, 255, 255)
INK = (22, 22, 22)
MUTED = (74, 74, 74)
NAVY = (16, 38, 74)
DARKNAVY = (12, 28, 48)
EDGE = (96, 84, 60)
RED = (178, 34, 34)

CHIP_COLORS = {
    "CONFIRMED": (34, 139, 34),
    "OFFICIAL": (30, 90, 180),
    "REPORTED": (196, 138, 0),
    "CLAIM": (178, 34, 34),
}
REGION_COLORS = {
    "N Amer": (30, 90, 160),
    "Europe": (92, 62, 142),
    "Mid East": (178, 118, 18),
    "S Asia": (198, 58, 88),
    "SE Asia": (18, 138, 118),
    "E Asia": (198, 38, 38),
    "Oceania": (18, 118, 178),
    "Lat Am": (88, 158, 38),
    "Africa": (218, 138, 28),
    "Global": (98, 98, 108),
}


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg) * (w * h)

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        row = bytes(c) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.px[i:i + len(row)] = row

    def border(self, x, y, w, h, c, t=2):
        self.rect(x, y, w, t, c)
        self.rect(x, y + h - t, w, t, c)
        self.rect(x, y, t, h, c)
        self.rect(x + w - t, y, t, h, c)

    def hline(self, x, y, w, c, t=1):
        self.rect(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.rect(x, y, t, h, c)

    def circle(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            dx = int((r * r - (yy - cy) ** 2) ** 0.5) if abs(yy - cy) <= r else -1
            if dx >= 0:
                self.rect(cx - dx, yy, dx * 2 + 1, 1, c)

    def disc(self, cx, cy, r, c):
        self.circle(cx, cy, r, c)

    def poly(self, pts, c):
        # scanline fill of a simple polygon
        ys = [p[1] for p in pts]
        for y in range(max(0, min(ys)), min(self.h, max(ys) + 1)):
            xs = []
            n = len(pts)
            for i in range(n):
                x1, y1 = pts[i]
                x2, y2 = pts[(i + 1) % n]
                if (y1 <= y < y2) or (y2 <= y < y1):
                    xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                self.rect(int(xs[i]), y, max(1, int(xs[i + 1]) - int(xs[i])), 1, c)

    def tri(self, x, y, w, h, c):
        self.poly([(x, y + h), (x + w // 2, y), (x + w, y + h)], c)


def png_bytes(cv):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * cv.w * 3:(y + 1) * cv.w * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        return out + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", comp) + chunk(b"IEND", b"")


# ---- font atlas ----
def load_atlas():
    here = os.path.dirname(os.path.abspath(__file__))
    comp = "".join(open(os.path.join(here, "atlas_data.txt")).read().split())
    raw = zlib.decompress(base64.b64decode(comp))
    data = json.loads(raw)
    fonts = {}
    for key, fd in data["fonts"].items():
        chars = {}
        for ch, g in fd["chars"].items():
            adv, x0, y0, w, h, b64 = g
            bits = base64.b64decode(b64) if b64 else b""
            chars[ch] = (adv, x0, y0, w, h, bits)
        fonts[key] = (fd["cap"], chars)
    return fonts


FONTS = load_atlas()


def text_w(font, s):
    cap, chars = FONTS[font]
    w = 0
    for ch in s:
        g = chars.get(ch)
        if g is None:
            ISSUES.append("missing glyph %r in %s" % (ch, font))
            w += cap // 2
        else:
            w += g[0]
    return w


def draw_text(cv, font, x, y_top, s, color):
    """Draw s with its cap-top at y_top. Returns width drawn."""
    cap, chars = FONTS[font]
    base = y_top + cap
    cx = x
    for ch in s:
        g = chars.get(ch)
        if g is None:
            ISSUES.append("missing glyph %r in %s" % (ch, font))
            cx += cap // 2
            continue
        adv, x0, y0, w, h, bits = g
        for yy in range(h):
            for xx in range(w):
                bi = yy * w + xx
                if bits[bi // 8] & (0x80 >> (bi % 8)):
                    cv.set(cx + x0 + xx, base + y0 + yy, color)
        cx += adv
    return cx - x


def draw_text_r(cv, font, x_right, y_top, s, color):
    return draw_text(cv, font, x_right - text_w(font, s), y_top, s, color)


def wrap(s, font, maxw):
    words = s.split()
    lines, cur = [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if text_w(font, t) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def draw_chip(cv, x, y, label, font="SB12"):
    """Solid colour chip, white bold text; returns width."""
    cap, chars = FONTS[font]
    tw = text_w(font, label)
    w = tw + 12
    h = cap + 8
    cv.rect(x, y, w, h, CHIP_COLORS[label])
    draw_text(cv, font, x + 6, y + 4, label, WHITE)
    return w

# ---- verified story data (see SOURCES.md for provenance) ----
HEROES = [
    {"n": 1, "region": "N Amer", "chip": "CONFIRMED", "time": "15:00",
     "source": "AL JAZEERA / REUTERS",
     "headline": "Huang grilled",
     "body": "Nvidia chief grilled 3 hours.",
     "stats": [("3h", "GRILLING"), ("12h", "SHUT-DOOR")],
     "motif": "chip"},
    {"n": 2, "region": "Europe", "chip": "CONFIRMED", "time": "06:50",
     "source": "AP / REUTERS",
     "headline": "Kyiv mall hit; 4 killed",
     "body": "Third straight day of attacks.",
     "stats": [("4", "KILLED"), ("26", "INJURED"), ("3rd", "DAY")],
     "motif": "mall"},
    {"n": 3, "region": "Global", "chip": "CONFIRMED", "time": "10:30",
     "source": "REUTERS",
     "headline": "Bitcoin in free fall",
     "body": "Worst day since FTX, NSA warns.",
     "stats": [("-13.7%", "1 DAY"), ("$52,859", "LOW")],
     "motif": "coin"},
]

CARDS = [
    {"n": 4, "region": "N Amer", "chip": "CONFIRMED", "time": "17:00",
     "source": "AP", "badge": "VOICE VOTE",
     "headline": "Senate passes Epstein bill", "motif": "dome"},
    {"n": 5, "region": "Mid East", "chip": "OFFICIAL", "time": "17:32",
     "source": "REUTERS", "badge": "FED. REGISTER",
     "headline": "Trump clears Syria for aid", "motif": "flag"},
    {"n": 6, "region": "E Asia", "chip": "CONFIRMED", "time": "21:39",
     "source": "YONHAP", "badge": "7TH VISIT",
     "headline": "Kim heads home from China", "motif": "train"},
    {"n": 7, "region": "Mid East", "chip": "CLAIM", "time": "-",
     "source": "REUTERS", "badge": "IRGC SAY",
     "headline": "Tanker hits Hormuz sea mine", "motif": "mine"},
    {"n": 8, "region": "S Asia", "chip": "CONFIRMED", "time": "09:16",
     "source": "THE HINDU", "badge": "177-65",
     "headline": "India passes delimitation", "motif": "parliament"},
    {"n": 9, "region": "Europe", "chip": "CONFIRMED", "time": "17:47",
     "source": "AP", "badge": "1ST BOARDING",
     "headline": "EU boards shadow tanker", "motif": "ship"},
    {"n": 10, "region": "N Amer", "chip": "REPORTED", "time": "20:07",
     "source": "REUTERS", "badge": "FED WATCH",
     "headline": "Trump urges lower rates", "motif": "rates"},
    {"n": 11, "region": "N Amer", "chip": "REPORTED", "time": "18:19",
     "source": "REUTERS", "badge": "$31bn",
     "headline": "Lawsuit seeks $31bn refunds", "motif": "court"},
    {"n": 12, "region": "Africa", "chip": "REPORTED", "time": "12:50",
     "source": "REUTERS", "badge": "COALITION",
     "headline": "Ramaphosa: ball in DA's court", "motif": "blocks"},
    {"n": 13, "region": "N Amer", "chip": "CONFIRMED", "time": "20:35",
     "source": "AP", "badge": "AGE 83",
     "headline": "Maceo Parker dies at 83", "motif": "note"},
    {"n": 14, "region": "Oceania", "chip": "OFFICIAL", "time": "-",
     "source": "PINA", "badge": "97.7% VOTE",
     "headline": "PNG rejects Bougainville bid", "motif": "island"},
    {"n": 15, "region": "SE Asia", "chip": "REPORTED", "time": "-",
     "source": "DVB", "badge": "70+ DEAD",
     "headline": "UN seeks Myanmar proof", "motif": "gavel"},
]

ALSO = [
    (16, "N Amer", "CONFIRMED", "22:04", "AP", "Americans gave $4.4bn on GivingTuesday, up 9%"),
    (17, "N Amer", "OFFICIAL", "21:30", "AP", "New school meal rules: less sugar, more protein"),
    (18, "SE Asia", "OFFICIAL", "-", "MANILA TIMES", "World Bank trims Philippines outlook anew"),
    (19, "SE Asia", "REPORTED", "-", "DVB", "Duterte defence tells ICC killings aren't crimes"),
    (20, "Lat Am", "REPORTED", "-", "MANILA TIMES", "Haiti opens new public hospital over the gangs"),
    (21, "SE Asia", "REPORTED", "-", "MANILA TIMES", "Thaksin acquitted; lese-majeste verdict upheld"),
    (22, "Mid East", "OFFICIAL", "-", "ANADOLU", "Syrian embassy in Ankara reopens after 14 years"),
    (23, "S Asia", "REPORTED", "-", "DPA", "Bombing kills 3 schoolchildren in Pakistan"),
    (24, "Mid East", "REPORTED", "-", "MANILA TIMES", "Iranian cargo ship sinks in Caspian, 11 missing"),
    (25, "N Amer", "REPORTED", "-", "MANILA TIMES", "Extreme rain floods southern California"),
    (26, "Europe", "OFFICIAL", "-", "AFP", "Pope confirms SSPX bishops' excommunication"),
    (27, "N Amer", "CONFIRMED", "-", "REUTERS", "Amazon cuts more jobs"),
    (28, "Europe", "REPORTED", "-", "MANILA TIMES", "UK summons Russian envoy after Kyiv blast"),
    (29, "Mid East", "REPORTED", "-", "MANILA TIMES", "Italy warns of Israel sanctions over church attacks"),
    (30, "Africa", "REPORTED", "-", "MANILA TIMES", "41 elephants die of suspected thirst in Botswana"),
    (31, "Europe", "REPORTED", "-", "AP", "Chanel's Blazy brings the house to Rome"),
    (32, "Lat Am", "OFFICIAL", "22:54", "REUTERS", "Brazil unveils airline aid of up to $540m"),
    (33, "Mid East", "OFFICIAL", "14:45", "REUTERS", "Israel, India to resume free trade talks"),
    (34, "Lat Am", "OFFICIAL", "13:23", "REUTERS", "Brazil industrial output falls 0.2% in October"),
    (35, "Africa", "OFFICIAL", "17:47", "REUTERS", "Cameroon projects wider 2027 deficit of $1.58bn"),
    (36, "Europe", "REPORTED", "-", "REUTERS", "Russia summons UK, French envoys over fake call"),
    (37, "Europe", "REPORTED", "-", "REUTERS", "Ukrainian attack kills two in Belgorod region"),
    (38, "Global", "OFFICIAL", "-", "REUTERS", "UN climate body sets out reforms after COP31 collapse"),
    (39, "N Amer", "REPORTED", "-", "REUTERS", "Supreme Court signals doubt on rifle bans"),
    (40, "Europe", "REPORTED", "-", "MYKHEL", "Gukesh held to a draw by Sindarov in game 7"),
]

REGIONS = [("N AMER", 10), ("EUROPE", 8), ("MID EAST", 6), ("SE ASIA", 4),
           ("S ASIA", 2), ("LAT AM", 3), ("AFRICA", 3), ("OCEANIA", 1),
           ("GLOBAL", 2), ("E ASIA", 1)]
TIMELINE = [("06:50", "KYIV"), ("09:16", "DELHI"), ("10:30", "BITCOIN LOW"),
            ("15:00", "HUANG"), ("17:00", "SENATE"), ("17:32", "SYRIA"),
            ("20:07", "TRUMP"), ("22:54", "BRAZIL")]
NUMBERS = [("40", "DATED STORIES"), ("10", "WORLD REGIONS"), ("177", "AYES IN DELHI"),
           ("4", "KILLED IN KYIV"), ("3", "HRS OF HUANG"), ("13.7", "BITCOIN FALL %")]
DATECHECK = [
    ("Buffett dies", "1 DEC", "OTHER DAY"),
    ("Zaporizhzhia bid", "1 DEC", "OTHER DAY"),
    ("NJ shooting", "2 DEC", "OTHER DAY"),
    ("Mauritania boat", "2 DEC", "OTHER DAY"),
    ("Gaia DR4", "2 DEC", "OTHER DAY"),
    ("Banque Pop hack", "1 DEC", "OTHER DAY"),
    ("Smart glasses ban", "2 DEC", "OTHER DAY"),
    ("RBI decision", "4 DEC", "NOT YET"),
]
# schematic map pin positions (x, y) in the 312x230 map area, roughly geographic
PINS = {1: (55, 45), 2: (165, 45), 3: (140, 165), 4: (75, 60), 5: (185, 75),
        6: (245, 55), 7: (195, 85), 8: (225, 85), 9: (200, 95), 10: (58, 72),
        11: (90, 75), 12: (150, 165), 13: (102, 48), 14: (275, 155),
        15: (230, 90)}
DOTS = [(45, 60), (70, 80), (90, 45), (55, 100), (80, 120), (105, 70),
        (150, 60), (175, 55), (210, 70), (250, 80), (285, 95), (240, 110),
        (160, 120), (145, 140), (170, 170), (135, 185), (200, 140),
        (230, 130), (265, 140), (290, 150), (120, 150), (100, 170),
        (190, 170), (215, 160), (260, 170), (90, 150), (155, 100),
        (275, 120), (180, 200)]

# ---- scene motifs (simple geometric illustration) ----
def motif_paint(cv, x, y, w, h, motif, base):
    """Paint a small scene into (x,y,w,h) over base colour."""
    cv.rect(x, y, w, h, base)
    cx, cy = x + w // 2, y + h // 2
    if motif == "chip":
        cv.rect(x, y, w, h, (20, 80, 58))
        cv.hline(x + 8, cy - 14, w - 16, (200, 170, 40), 2)
        cv.hline(x + 8, cy + 12, w - 16, (200, 170, 40), 2)
        cv.rect(cx - 40, cy - 18, 80, 36, (16, 60, 40))
        cv.rect(cx - 30, cy - 10, 60, 20, (40, 180, 120))
        for dx in (-46, -30, -14, 2, 18, 34):
            cv.rect(cx + dx, cy - 24, 4, 6, (220, 220, 220))
            cv.rect(cx + dx, cy + 18, 4, 6, (220, 220, 220))
        cv.rect(cx - 20, cy - 3, 40, 6, (10, 40, 28))
    elif motif == "mall":
        cv.rect(x, y + h - 22, w, 22, (70, 70, 78))
        cv.rect(x + 10, y + 14, w - 20, h - 36, (200, 200, 210))
        cv.rect(x + 14, y + 18, 10, 8, (60, 120, 200))
        cv.rect(x + 30, y + 18, 10, 8, (60, 120, 200))
        cv.tri(cx - 16, y + 2, 32, 16, (255, 170, 30))
        cv.tri(cx - 10, y + 6, 20, 10, (255, 220, 80))
    elif motif == "coin":
        cv.disc(cx, cy, min(w, h) // 2 - 6, (245, 165, 30))
        cv.disc(cx, cy, min(w, h) // 2 - 12, (220, 140, 20))
        draw_text(cv, "SB19", cx - 7, cy - 14, "B", (255, 255, 255))
        cv.poly([(x + w - 34, y + 8), (x + w - 20, y + 22), (x + w - 30, y + 22),
                 (x + w - 16, y + 36), (x + w - 26, y + 36), (x + w - 12, y + 50)],
                (178, 34, 34))
    elif motif == "dome":
        cv.rect(x, y + h - 16, w, 16, (90, 90, 100))
        cv.rect(cx - 22, y + 18, 44, h - 34, (220, 220, 225))
        cv.circle(cx, y + 20, 16, (240, 240, 245))
        cv.rect(cx - 2, y + 2, 4, 8, (240, 240, 245))
    elif motif == "flag":
        cv.rect(x, y + 8, w, h - 16, (0, 122, 61))
        cv.rect(x, y + 8 + (h - 16) // 3, w, (h - 16) // 3, (255, 255, 255))
        cv.rect(x, y + 8 + 2 * (h - 16) // 3, w, (h - 16) // 3, (0, 0, 0))
        cv.disc(cx - 8, cy, 3, (206, 17, 38))
        cv.disc(cx + 8, cy, 3, (206, 17, 38))
    elif motif == "train":
        cv.rect(x, y + h - 10, w, 4, (120, 120, 120))
        cv.rect(x + 8, y + 10, w - 16, h - 22, (178, 34, 34))
        cv.rect(x + 14, y + 16, 12, 10, (180, 220, 255))
        cv.rect(x + 32, y + 16, 12, 10, (180, 220, 255))
        cv.disc(x + 16, y + h - 8, 4, (30, 30, 30))
        cv.disc(x + w - 16, y + h - 8, 4, (30, 30, 30))
    elif motif == "mine":
        cv.rect(x, y + h - 14, w, 14, (20, 80, 140))
        cv.rect(x, y + h - 20, w, 6, (40, 120, 180))
        cv.disc(cx, cy - 4, 10, (40, 40, 40))
        for a, b in ((-14, -8), (14, -8), (-14, 6), (14, 6), (0, -16)):
            cv.hline(cx + a - 3, cy - 4 + b, 6, (40, 40, 40), 2)
        cv.tri(cx + 16, y + 6, 14, 10, (255, 170, 30))
    elif motif == "parliament":
        cv.rect(x, y + h - 12, w, 12, (120, 100, 70))
        for dx in (-30, -12, 6, 24):
            cv.rect(cx + dx, y + 14, 8, h - 26, (235, 235, 230))
        cv.tri(x + 6, y + 4, w - 12, 12, (200, 60, 60))
    elif motif == "ship":
        cv.rect(x, y + h - 16, w, 16, (20, 90, 150))
        cv.rect(x + 10, y + h - 34, w - 20, 18, (60, 60, 70))
        cv.rect(cx - 2, y + 8, 4, h - 34, (60, 60, 70))
        cv.tri(cx + 2, y + 10, 22, 16, (220, 60, 60))
    elif motif == "rates":
        for i, hh in enumerate((10, 18, 14, 24, 30)):
            cv.rect(x + 10 + i * 12, y + h - 8 - hh, 8, hh, (30, 120, 60))
        cv.hline(x + 6, y + 10, w - 12, (178, 34, 34), 2)
    elif motif == "court":
        cv.rect(x, y + h - 12, w, 12, (120, 100, 70))
        cv.rect(cx - 2, y + 8, 4, h - 22, (200, 170, 40))
        cv.tri(cx - 18, y + 10, 12, 8, (200, 170, 40))
        cv.tri(cx + 6, y + 10, 12, 8, (200, 170, 40))
    elif motif == "blocks":
        cv.rect(x + 8, y + h - 20, 22, 20, (30, 90, 160))
        cv.rect(x + w - 30, y + h - 20, 22, 20, (220, 140, 30))
        cv.rect(cx - 14, y + 6, 28, 12, (140, 140, 150))
    elif motif == "note":
        cv.disc(cx - 6, cy + 6, 6, (30, 30, 30))
        cv.rect(cx, cy - 14, 3, 20, (30, 30, 30))
        cv.rect(cx, cy - 14, 12, 3, (30, 30, 30))
        cv.disc(cx + 12, cy - 8, 4, (200, 60, 60))
    elif motif == "island":
        cv.rect(x, y + h - 12, w, 12, (20, 120, 180))
        cv.poly([(x + 10, y + h - 12), (cx, y + 8), (x + w - 10, y + h - 12)],
                (60, 160, 80))
        cv.disc(x + w - 16, y + 10, 8, (255, 220, 90))
    elif motif == "gavel":
        cv.rect(x + 10, y + 12, w - 20, 10, (140, 100, 50))
        cv.rect(cx - 3, y + 22, 6, h - 30, (120, 85, 40))
        cv.rect(x + 8, y + h - 10, w - 16, 6, (100, 70, 35))
    else:
        cv.disc(cx, cy, 12, (255, 255, 255))

# ---- layout ----
def trunc_mid(s, font, maxw, suffix=""):
    if text_w(font, s + suffix) <= maxw:
        return s + suffix
    avail = maxw - text_w(font, suffix)
    keep = ""
    for ch in s:
        if text_w(font, keep + ch) > avail - text_w(font, ".."):
            break
        keep += ch
    return keep.rstrip() + ".." + suffix


def panel(cv, x, y, w, h):
    cv.rect(x, y, w, h, WHITE)
    cv.border(x, y, w, h, EDGE, 2)


def build():
    cv = Canvas(W, H, CREAM)
    # masthead
    cv.rect(0, 0, W, 76, NAVY)
    draw_text(cv, "SB13", 14, 7, "THE WORLD IN ONE DAY", WHITE)
    _cw = text_w("SB13", "10 WORLD REGIONS")
    _aw = text_w("SB13", "40 DATED STORIES - ")
    draw_text(cv, "SB13", 1010 - _cw - _aw, 7, "40 DATED STORIES - ", WHITE)
    draw_text(cv, "SB13", 1010 - _cw, 7, "10 WORLD REGIONS", (255, 220, 120))
    draw_text(cv, "SE45", 14, 26, "Thursday 3 December 2026", WHITE)
    # numbers band
    cv.rect(0, 76, W, 96, DARKNAVY)
    cell = W // 6
    for i, (val, lab) in enumerate(NUMBERS):
        cx = i * cell + cell // 2
        vw = text_w("SB64", val)
        draw_text(cv, "SB64", cx - vw // 2, 82, val, WHITE)
        lw = text_w("SB12", lab)
        draw_text(cv, "SB12", cx - lw // 2, 152, lab, (190, 200, 220))
        if i:
            cv.vline(i * cell, 88, 72, (40, 60, 95), 1)
    # region strip + timeline
    panel(cv, 6, 172, 1012, 36)
    x = 16
    draw_text(cv, "SB12", x, 176, "REGIONS:", INK)
    x += text_w("SB12", "REGIONS: ") + 4
    rmap = {"N AMER": "N Amer", "MID EAST": "Mid East", "S ASIA": "S Asia",
            "SE ASIA": "SE Asia", "E ASIA": "E Asia", "LAT AM": "Lat Am",
            "EUROPE": "Europe", "AFRICA": "Africa", "OCEANIA": "Oceania",
            "GLOBAL": "Global"}
    for name, n in REGIONS:
        seg = "%s %d" % (name, n)
        draw_text(cv, "SB12", x, 176, seg, REGION_COLORS[rmap[name]])
        x += text_w("SB12", seg) + 10
    x = 16
    draw_text(cv, "SB12", x, 192, "UTC:", INK)
    x += text_w("SB12", "UTC: ") + 4
    for t, lab in TIMELINE:
        seg = "%s %s" % (t, lab)
        draw_text(cv, "SB12", x, 192, seg, MUTED)
        x += text_w("SB12", seg) + 10
    # heroes
    for i, h in enumerate(HEROES):
        px = 6 + i * 338
        py, pw, ph = 208, 332, 250
        panel(cv, px, py, pw, ph)
        rc = REGION_COLORS[h["region"]]
        cv.rect(px, py, pw, 4, rc)
        cv.disc(px + 18, py + 18, 10, rc)
        draw_text(cv, "SB12", px + 14, py + 12, str(h["n"]), WHITE)
        cw = draw_chip(cv, px + 34, py + 8, h["chip"])
        draw_text_r(cv, "SB12", px + pw - 10, py + 12, h["time"] + " UTC", MUTED)
        motif_paint(cv, px + 6, py + 34, pw - 12, 82, h["motif"], (232, 228, 215))
        lines = wrap(h["headline"], "SE40", pw - 16)
        if len(lines) > 2:
            ISSUES.append("hero %d headline wraps to %d lines" % (h["n"], len(lines)))
            lines = lines[:2]
        yy = py + 118
        for ln in lines:
            draw_text(cv, "SE40", px + 8, yy, ln, INK)
            yy += 44
        draw_text(cv, "SR13", px + 8, py + 214, h["body"], MUTED)
        sx = px + 8
        for val, lab in h["stats"]:
            vw = draw_text(cv, "SB13", sx, py + 232, val, RED)
            draw_text(cv, "SR12", sx + vw + 4, py + 233, lab, INK)
            sx += vw + 4 + text_w("SR12", lab) + 14
    # cards
    for i, c in enumerate(CARDS):
        row, col = divmod(i, 4)
        px = 6 + col * 256
        py = 458 + row * 94
        pw, ph = 250, 88
        panel(cv, px, py, pw, ph)
        rc = REGION_COLORS[c["region"]]
        cv.rect(px, py, pw, 3, rc)
        motif_paint(cv, px + 2, py + 3, pw - 4, 20, c["motif"], (235, 231, 220))
        bw = text_w("SB12", c["badge"])
        cv.rect(px + pw - bw - 12, py + 4, bw + 8, 16, (30, 30, 30))
        draw_text(cv, "SB12", px + pw - bw - 8, py + 7, c["badge"], WHITE)
        lines = wrap(c["headline"], "SB19", pw - 12)
        if len(lines) > 2:
            ISSUES.append("card %d headline wraps to %d lines" % (c["n"], len(lines)))
            lines = lines[:2]
        yy = py + 26
        for ln in lines:
            draw_text(cv, "SB19", px + 6, yy, ln, INK)
            yy += 21
        cw = draw_chip(cv, px + 6, py + 67, c["chip"])
        draw_text(cv, "SB12", px + 6 + cw + 6, py + 70, c["time"], MUTED)
        draw_text_r(cv, "SR12", px + pw - 6, py + 70, c["source"], MUTED)
    # bottom: map panel
    panel(cv, 6, 734, 324, 284)
    draw_text(cv, "SB15", 16, 742, "WORLD MAP", INK)
    draw_text(cv, "SR12", 16, 742 + 18, "PINS 1-15: HEROES + CARDS", MUTED)
    mx, my = 12, 776
    cv.rect(mx, my, 312, 230, (238, 236, 224))
    cv.poly([(mx + 20, my + 30), (mx + 90, my + 10), (mx + 130, my + 40),
             (mx + 110, my + 90), (mx + 50, my + 100), (mx + 15, my + 70)],
            (150, 190, 150))
    cv.poly([(mx + 150, my + 30), (mx + 230, my + 15), (mx + 290, my + 45),
             (mx + 280, my + 110), (mx + 200, my + 120), (mx + 160, my + 80)],
            (190, 180, 140))
    cv.poly([(mx + 130, my + 100), (mx + 170, my + 95), (mx + 175, my + 150),
             (mx + 150, my + 190), (mx + 125, my + 150)], (200, 170, 120))
    cv.poly([(mx + 230, my + 130), (mx + 280, my + 125), (mx + 300, my + 160),
             (mx + 270, my + 185), (mx + 235, my + 165)], (160, 200, 160))
    cv.poly([(mx + 60, my + 130), (mx + 100, my + 125), (mx + 110, my + 170),
             (mx + 80, my + 200), (mx + 55, my + 170)], (210, 190, 130))
    for (dx, dy) in DOTS:
        cv.disc(mx + dx, my + dy, 3, (90, 90, 90))
    for n, (dx, dy) in PINS.items():
        story = (HEROES + CARDS)[n - 1]
        rc = REGION_COLORS[story["region"]]
        cv.disc(mx + dx, my + dy, 9, rc)
        cv.circle(mx + dx, my + dy, 9, WHITE)
        draw_text(cv, "SB12", mx + dx - (5 if n < 10 else 8), my + dy - 6,
                  str(n), WHITE)
    # ALSO ticker + date check (right column)
    panel(cv, 336, 734, 682, 196)
    draw_text(cv, "SB15", 346, 740, "MORE STORIES  16-40", INK)
    draw_text_r(cv, "SR12", 1008, 743, "ONE LINE EACH - NUMBER - TIME - CHIP - HEADLINE - SOURCE", MUTED)
    for col in range(2):
        items = ALSO[col * 13:(col + 1) * 13]
        tx = 346 + col * 342
        for j, (n, region, chip, t, src, head) in enumerate(items):
            ry = 760 + j * 13
            draw_text(cv, "SB12", tx, ry, "%d" % n, REGION_COLORS[region])
            draw_text(cv, "SR12", tx + 22, ry, t, MUTED)
            cw = draw_chip(cv, tx + 62, ry - 3, chip)
            avail = 336 - (62 + cw + 6)
            s = trunc_mid(head, "SR12", avail, " - " + src)
            draw_text(cv, "SR12", tx + 62 + cw + 6, ry, s, INK)
    panel(cv, 336, 936, 682, 82)
    draw_text(cv, "SB15", 346, 942, "DATE CHECK", INK)
    draw_text_r(cv, "SR12", 1008, 945,
                "CHIPS: CONFIRMED / OFFICIAL / REPORTED / CLAIM",
                MUTED)
    for col in range(2):
        items = DATECHECK[col * 4:(col + 1) * 4]
        tx = 346 + col * 342
        for j, (what, when, why) in enumerate(items):
            ry = 962 + j * 12
            draw_text(cv, "SR12", tx, ry, what, INK)
            draw_text_r(cv, "SB12", tx + 330, ry, why, RED if why == "OTHER DAY" else MUTED)
    # counts audit
    total = len(HEROES) + len(CARDS) + len(ALSO)
    if total != 40:
        ISSUES.append("story total %d != 40" % total)
    if sum(n for _, n in REGIONS) != total:
        ISSUES.append("region sum != story total")
    return cv


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    data1 = png_bytes(build())
    data2 = png_bytes(build())
    if data1 != data2:
        print("NOT DETERMINISTIC")
        sys.exit(3)
    path = os.path.join(outdir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(data1)
    os.chmod(path, 0o644)
    print("entry.png bytes:", len(data1))
    print("sha256:", __import__("hashlib").sha256(data1).hexdigest())
    print("FIT-CHECK issues:", len(ISSUES))
    for issue in ISSUES:
        print("  ISSUE:", issue)
    if ISSUES:
        sys.exit(2)


if __name__ == "__main__":
    main()
