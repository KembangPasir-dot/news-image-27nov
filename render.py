#!/usr/bin/env python3
"""Draw THE WORLD IN ONE DAY — Friday 27 November 2026.

A one-page newspaper infographic rendered with Pillow and the system
DejaVu fonts. Every story on the page comes from the verified prep brief
for 27 Nov 2026; closing numbers are the re-snapshotted finals.
Run:  python3 render.py   -> writes entry.png (1024x1024) next to this file.
"""

from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

# ---------------------------------------------------------------- palette
NAVY = (13, 27, 62)
NAVY2 = (23, 45, 86)
SEA = (23, 58, 86)
GOLD = (201, 162, 39)
GOLD_L = (236, 199, 110)
PAPER = (250, 248, 240)
CREAM = (246, 238, 220)
INK = (22, 22, 22)
GREY = (96, 96, 96)
LINE = (200, 196, 188)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (178, 34, 34)
BLUE = (31, 90, 160)
TEAL = (0, 128, 128)
ORANGE = (214, 110, 20)
PURPLE = (110, 60, 140)
GREEN = (34, 139, 34)
TAN = (232, 222, 190)
SAND = (222, 205, 165)
SKY = (135, 180, 210)
DUSK = (226, 122, 60)
DUSK2 = (140, 60, 110)

REGION_COLOUR = {
    "Europe": BLUE,
    "N. America": TEAL,
    "Asia": RED,
    "Middle East": PURPLE,
    "Africa": ORANGE,
    "Latin America": GREEN,
    "World": GREY,
}
TAG_COLOUR = {"CONFIRMED": TEAL, "OFFICIAL": BLUE, "REPORTED": PURPLE,
              "CLAIM": ORANGE}

W, H = 1024, 1024

# ---------------------------------------------------------------- fonts
_cache = {}


def fnt(kind, size):
    """Load a DejaVu font by kind ('sans', 'sansb', 'serif', 'serifb')."""
    key = (kind, size)
    if key not in _cache:
        names = {
            "sans": "DejaVuSans.ttf",
            "sansb": "DejaVuSans-Bold.ttf",
            "serif": "DejaVuSerif.ttf",
            "serifb": "DejaVuSerif-Bold.ttf",
        }
        _cache[key] = ImageFont.truetype(
            os.path.join(FONT_DIR, names[kind]), size)
    return _cache[key]


# ---------------------------------------------------------------- helpers
def wrap(d, text, font, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, lines, font, fill, leading):
    """Draw wrapped lines top to bottom; returns the y after the last."""
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def centre(d, cx, y, text, font, fill):
    d.text((cx - d.textlength(text, font=font) / 2, y), text,
           font=font, fill=fill)


def chip(d, x, y, label, bg):
    """Small rounded tag; returns the chip width."""
    font = fnt("sansb", 10)
    w = int(d.textlength(label, font=font) + 12)
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=bg)
    d.text((x + 6, y + 2), label, font=font, fill=WHITE)
    return w


def person(d, x, y, s, shirt, skin=(232, 190, 150)):
    """Tiny standing figure: head + body, s = scale in px."""
    d.ellipse([x, y, x + s * 0.45, y + s * 0.45], fill=skin)
    d.rounded_rectangle([x - s * 0.08, y + s * 0.5, x + s * 0.53,
                         y + s * 1.15], radius=2, fill=shirt)


def flag_eu(d, x, y, w, h):
    """European Union flag: blue field, ring of gold stars."""
    d.rectangle([x, y, x + w, y + h], fill=(0, 51, 153))
    import math
    cx, cy = x + w / 2, y + h / 2
    for i in range(12):
        a = math.pi * 2 * i / 12 - math.pi / 2
        sx = cx + math.cos(a) * w * 0.30
        sy = cy + math.sin(a) * h * 0.30
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=GOLD_L)


# ---------------------------------------------------------------- masthead
def draw_masthead(d):
    d.rectangle([0, 0, W, 80], fill=NAVY)
    centre(d, W / 2, 10, "THE WORLD IN ONE DAY",
           fnt("serifb", 50), WHITE)
    centre(d, W / 2, 62, "FRIDAY 27 NOVEMBER 2026",
           fnt("sansb", 15), GOLD_L)
    # thin colour bar: one segment per region
    segs = ["Europe", "N. America", "Asia", "Middle East",
            "Africa", "Latin America", "World"]
    sw = W / len(segs)
    for i, name in enumerate(segs):
        d.rectangle([i * sw, 80, (i + 1) * sw, 86],
                    fill=REGION_COLOUR[name])
    centre(d, W / 2, 88 - 2, "", fnt("sans", 10), GREY)


def draw_key_numbers(d):
    items = [
        ("\u20ac45B", BLUE, "EU Ukraine loan", "blocked in Brussels"),
        ("+4.2%", RED, "CSI300 China", "biggest rally in 2+ yrs"),
        ("~1M", ORANGE, "US customers", "without power (peak 961k)"),
        ("65/130", RED, "Luxon coalition", "1 seat short in NZ"),
        ("19", PURPLE, "killed in Gaza (48 hurt)", "in 48 hours \u2014 toll 1,705"),
        ("$3,657", GREEN, "gold, +2.6%", "rebound from $3,425 Wed"),
    ]
    top, bot = 90, 148
    cw = W / 6
    for i, (val, col, l1, l2) in enumerate(items):
        cx = cw * i + cw / 2
        centre(d, cx, top, val, fnt("sansb", 30), col)
        centre(d, cx, top + 34, l1, fnt("sans", 11), INK)
        centre(d, cx, top + 47, l2, fnt("sans", 10), GREY)
        if i:
            d.line([cw * i, top + 4, cw * i, bot - 4], fill=LINE, width=1)
    d.line([0, bot, W, bot], fill=LINE, width=1)

# ---------------------------------------------------------------- scenes
# Each painter draws one concrete scene inside the box (x, y, w, h).


def scene_summit(d, x, y, w, h):
    """Brussels summit room after midnight: round table, EU flag, clock."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 38, 74))
    d.rectangle([x, y, x + w, y + h * 0.42], fill=(38, 58, 104))
    flag_eu(d, x + w * 0.06, y + h * 0.08, w * 0.30, h * 0.24)
    # wall clock, past midnight
    cx, cy, r = x + w * 0.86, y + h * 0.20, h * 0.13
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE,
              outline=GOLD_L, width=2)
    d.line([cx, cy, cx - r * 0.5, cy - r * 0.55], fill=INK, width=2)
    d.line([cx, cy, cx + r * 0.15, cy - r * 0.8], fill=INK, width=2)
    # round table with chairs
    ty = y + h * 0.52
    d.ellipse([x + w * 0.10, ty, x + w * 0.90, ty + h * 0.36],
              fill=(96, 64, 32))
    d.ellipse([x + w * 0.20, ty + h * 0.05, x + w * 0.80, ty + h * 0.30],
              fill=(28, 74, 130))
    for i, px in enumerate([0.16, 0.30, 0.44, 0.58, 0.72, 0.84]):
        sx = x + w * px
        sy = ty - h * 0.10 if i % 2 == 0 else ty + h * 0.30
        d.rounded_rectangle([sx - 7, sy, sx + 7, sy + h * 0.10],
                            radius=3, fill=(60, 60, 60) if i != 4 else (200, 200, 200))
        person(d, sx - 5, sy - h * 0.16, 12,
               (180, 60, 60) if i % 2 else (60, 90, 160))
    # two empty chairs, delegates gone home
    for px in (0.22, 0.78):
        sx = x + w * px
        d.rounded_rectangle([sx - 8, ty + h * 0.34, sx + 8, ty + h * 0.46],
                            radius=3, outline=(220, 220, 220), width=2)


def scene_gulf(d, x, y, w, h):
    """Dusk over the Gulf: drone above a radar, Jazan refinery burning."""
    for i in range(5):
        d.rectangle([x, y + h * i / 5, x + w, y + h * (i + 1) / 5],
                    fill=[(52, 32, 86), (120, 52, 96), (200, 92, 60),
                          (232, 138, 62), (240, 170, 80)][i])
    d.ellipse([x + w * 0.10, y + h * 0.10, x + w * 0.22, y + h * 0.30],
              fill=(250, 210, 110))
    # Skyguard radar antenna
    bx, by = x + w * 0.62, y + h * 0.62
    d.line([bx, by, bx - w * 0.06, by + h * 0.30], fill=(40, 40, 40), width=4)
    d.line([bx, by, bx + w * 0.06, by + h * 0.30], fill=(40, 40, 40), width=4)
    d.pieslice([bx - w * 0.10, by - h * 0.12, bx + w * 0.10, by + h * 0.10],
               200, 340, fill=(220, 220, 220))
    # drone above it
    dx, dy = x + w * 0.55, y + h * 0.22
    d.rectangle([dx - 12, dy - 3, dx + 12, dy + 3], fill=(30, 30, 30))
    d.ellipse([dx - 18, dy - 6, dx - 6, dy + 2], outline=(30, 30, 30), width=2)
    d.ellipse([dx + 6, dy - 6, dx + 18, dy + 2], outline=(30, 30, 30), width=2)
    d.line([dx, dy + 3, bx, by - h * 0.10], fill=(255, 200, 80), width=1)
    # refinery skyline, flames and smoke
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(20, 24, 40))
    for i, tw in enumerate([0.30, 0.42, 0.55, 0.70, 0.84]):
        tx = x + w * tw
        th = h * (0.22 + 0.08 * (i % 3))
        d.rectangle([tx - 6, y + h * 0.72 - th, tx + 6, y + h * 0.72],
                    fill=(50, 50, 60))
        d.polygon([(tx - 8, y + h * 0.72 - th), (tx, y + h * 0.72 - th - 14),
                   (tx + 8, y + h * 0.72 - th)], fill=(255, 170, 30))
        d.ellipse([tx - 4, y + h * 0.72 - th - 26, tx + 10,
                   y + h * 0.72 - th - 12], fill=(90, 90, 90))
    # workers running from the fire
    person(d, x + w * 0.06, y + h * 0.80, 14, (240, 200, 40))
    person(d, x + w * 0.14, y + h * 0.84, 12, (240, 200, 40))


def scene_stocks(d, x, y, w, h):
    """Shanghai trading floor: red and gold, a green board climbing."""
    d.rectangle([x, y, x + w, y + h], fill=(150, 18, 24))
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(178, 30, 34))
    # big board with rising bars (kept clear of the region label bar)
    bx, by, bw, bh = x + w * 0.30, y + h * 0.26, w * 0.64, h * 0.44
    d.rectangle([bx, by, bx + bw, by + bh], fill=(16, 60, 20),
                outline=GOLD_L, width=2)
    bars = [0.18, 0.26, 0.24, 0.38, 0.34, 0.52, 0.62, 0.78, 0.92]
    bw2 = bw / len(bars)
    for i, v in enumerate(bars):
        bh2 = bh * 0.85 * v
        d.rectangle([bx + 4 + i * bw2, by + bh - 6 - bh2,
                     bx + 4 + (i + 1) * bw2 - 3, by + bh - 6],
                    fill=(40, 200, 90))
    d.rectangle([bx + 4, by + 3, bx + 78, by + 24], fill=(10, 40, 14))
    d.text((bx + 8, by + 4), "+4.2%", font=fnt("sansb", 15),
           fill=(120, 255, 150))
    # cheering traders below
    for i, px in enumerate([0.12, 0.26, 0.44, 0.60, 0.78, 0.90]):
        person(d, x + w * px, y + h * 0.74, 16,
               (240, 220, 180) if i % 2 else (40, 40, 40))
        d.line([x + w * px + 4, y + h * 0.74, x + w * px + 16,
                y + h * 0.62], fill=(232, 190, 150), width=3)


def scene_storm(d, x, y, w, h):
    """Flooded New Jersey street: dark houses, fallen pole, rain."""
    d.rectangle([x, y, x + w, y + h], fill=(48, 64, 88))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(70, 110, 140))
    # dark houses, no lights
    for i, hx in enumerate([0.04, 0.38, 0.70]):
        d.rectangle([x + w * hx, y + h * 0.30, x + w * (hx + 0.24),
                     y + h * 0.58], fill=(28, 28, 38))
        d.polygon([(x + w * hx - 4, y + h * 0.30),
                   (x + w * (hx + 0.12), y + h * 0.16),
                   (x + w * (hx + 0.24) + 4, y + h * 0.30)],
                  fill=(16, 16, 24))
    # fallen power pole across the street
    d.line([x + w * 0.55, y + h * 0.28, x + w * 0.95, y + h * 0.62],
           fill=(60, 40, 20), width=5)
    d.line([x + w * 0.72, y + h * 0.40, x + w * 0.82, y + h * 0.36],
           fill=(60, 40, 20), width=3)
    # tree on a car
    d.rectangle([x + w * 0.10, y + h * 0.66, x + w * 0.34, y + h * 0.80],
                fill=(120, 40, 40))
    d.ellipse([x + w * 0.08, y + h * 0.48, x + w * 0.36, y + h * 0.70],
              fill=(30, 110, 50))
    # rain streaks
    for i in range(14):
        rx = x + w * (0.05 + 0.07 * i)
        d.line([rx, y + h * 0.05, rx - 4, y + h * 0.20],
               fill=(180, 200, 220), width=1)


def scene_kyiv(d, x, y, w, h):
    """Kyiv at night: missile trails, red alarm, dark skyline."""
    d.rectangle([x, y, x + w, y + h], fill=(10, 16, 40))
    for i, (sx, sy) in enumerate([(0.15, 0.12), (0.55, 0.08), (0.85, 0.18)]):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2],
                  fill=WHITE)
    # missile trails arcing down
    d.arc([x + w * 0.10, y - h * 0.30, x + w * 0.70, y + h * 0.75],
          300, 360, fill=(255, 190, 80), width=3)
    d.arc([x + w * 0.45, y - h * 0.20, x + w * 1.05, y + h * 0.85],
          300, 355, fill=(255, 120, 60), width=2)
    # skyline, one building lit
    for i, bw in enumerate([0.22, 0.30, 0.26, 0.34]):
        bx = x + w * (0.02 + i * 0.25)
        bh = h * (0.30 + 0.10 * (i % 2))
        d.rectangle([bx, y + h - bh, bx + w * bw, y + h], fill=(22, 26, 48))
    d.rectangle([x + w * 0.30, y + h * 0.62, x + w * 0.34, y + h * 0.68],
                fill=(255, 220, 100))
    # red alarm beacon
    d.ellipse([x + w * 0.86, y + h * 0.14, x + w * 0.94, y + h * 0.26],
              fill=(255, 40, 40))
    d.ellipse([x + w * 0.88, y + h * 0.17, x + w * 0.92, y + h * 0.23],
              fill=(255, 150, 150))


def scene_wellington(d, x, y, w, h):
    """Wellington parliament: Beehive dome, flags, handshake."""
    d.rectangle([x, y, x + w, y + h], fill=(120, 170, 210))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(90, 130, 80))
    # parliament building with dome
    d.rectangle([x + w * 0.30, y + h * 0.34, x + w * 0.72, y + h * 0.66],
                fill=(228, 220, 200))
    d.pieslice([x + w * 0.40, y + h * 0.10, x + w * 0.62, y + h * 0.42],
               180, 360, fill=(200, 190, 170))
    for i in range(4):
        d.rectangle([x + w * (0.34 + i * 0.10), y + h * 0.40,
                     x + w * (0.36 + i * 0.10), y + h * 0.62],
                    fill=(190, 180, 160))
    # two flags
    for fx in (0.08, 0.86):
        d.line([x + w * fx, y + h * 0.16, x + w * fx, y + h * 0.62],
               fill=(60, 60, 60), width=2)
        d.rectangle([x + w * fx, y + h * 0.16, x + w * (fx + 0.10),
                     y + h * 0.28], fill=(0, 40, 120))
    # handshake figures
    person(d, x + w * 0.38, y + h * 0.68, 16, (30, 60, 120))
    person(d, x + w * 0.52, y + h * 0.68, 16, (140, 30, 30))
    d.line([x + w * 0.44, y + h * 0.76, x + w * 0.54, y + h * 0.76],
           fill=(232, 190, 150), width=3)


def scene_madrid(d, x, y, w, h):
    """Two campaign stages facing off under Spanish flags."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 200, 90))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(170, 30, 30))
    # stages left and right
    for sx, col in [(0.04, (200, 40, 40)), (0.56, (40, 60, 160))]:
        d.rectangle([x + w * sx, y + h * 0.42, x + w * (sx + 0.40),
                     y + h * 0.58], fill=col)
        person(d, x + w * (sx + 0.16), y + h * 0.24, 16, (240, 240, 240))
    # flags between them
    for fx in (0.46, 0.52):
        d.line([x + w * fx, y + h * 0.10, x + w * fx, y + h * 0.42],
               fill=(60, 60, 60), width=2)
        d.rectangle([x + w * fx, y + h * 0.10, x + w * (fx + 0.07),
                     y + h * 0.20], fill=(255, 200, 0))
    # crowd dots
    for i in range(12):
        cx = x + w * (0.05 + 0.08 * i)
        d.ellipse([cx, y + h * 0.68, cx + 6, y + h * 0.68 + 6],
                  fill=(40, 40, 40) if i % 3 else (255, 255, 255))


def scene_gaza(d, x, y, w, h):
    """Rubble and an ambulance: grey dust, white van, red cross."""
    d.rectangle([x, y, x + w, y + h], fill=(150, 140, 130))
    d.rectangle([x, y, x + w, y + h * 0.45], fill=(190, 180, 165))
    # smoke columns
    for sx, sy, r in [(0.18, 0.22, 12), (0.55, 0.16, 15), (0.82, 0.26, 10)]:
        d.ellipse([x + w * sx - r, y + h * sy - r, x + w * sx + r,
                   y + h * sy + r], fill=(120, 115, 105))
    # collapsed walls
    d.polygon([(x + w * 0.05, y + h), (x + w * 0.30, y + h * 0.55),
               (x + w * 0.48, y + h)], fill=(110, 105, 95))
    d.polygon([(x + w * 0.55, y + h), (x + w * 0.80, y + h * 0.62),
               (x + w * 0.97, y + h)], fill=(95, 90, 82))
    # ambulance
    ax, ay = x + w * 0.30, y + h * 0.70
    d.rectangle([ax, ay, ax + w * 0.42, ay + h * 0.22], fill=WHITE)
    d.rectangle([ax + w * 0.30, ay - h * 0.08, ax + w * 0.42, ay + h * 0.22],
                fill=WHITE)
    d.rectangle([ax + w * 0.12, ay + h * 0.05, ax + w * 0.20, ay + h * 0.17],
                fill=(200, 30, 30))
    d.rectangle([ax + w * 0.15, ay + h * 0.02, ax + w * 0.17, ay + h * 0.20],
                fill=(200, 30, 30))
    d.ellipse([ax + w * 0.06, ay + h * 0.20, ax + w * 0.12, ay + h * 0.26],
              fill=BLACK)
    d.ellipse([ax + w * 0.32, ay + h * 0.20, ax + w * 0.38, ay + h * 0.26],
              fill=BLACK)


def scene_hague(d, x, y, w, h):
    """ICC in The Hague: stone court, flags, an empty dock chair."""
    d.rectangle([x, y, x + w, y + h], fill=(168, 188, 205))
    d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(140, 160, 130))
    d.rectangle([x + w * 0.22, y + h * 0.26, x + w * 0.78, y + h * 0.62],
                fill=(226, 220, 205))
    d.polygon([(x + w * 0.18, y + h * 0.26), (x + w * 0.50, y + h * 0.08),
               (x + w * 0.82, y + h * 0.26)], fill=(200, 192, 175))
    for i in range(5):
        d.rectangle([x + w * (0.26 + i * 0.10), y + h * 0.34,
                     x + w * (0.29 + i * 0.10), y + h * 0.60],
                    fill=(190, 182, 165))
    # flags: blue ICC + Philippine sun
    for fx, col in [(0.06, (0, 70, 160)), (0.88, (200, 40, 40))]:
        d.line([x + w * fx, y + h * 0.14, x + w * fx, y + h * 0.60],
               fill=(60, 60, 60), width=2)
        d.rectangle([x + w * fx, y + h * 0.14, x + w * (fx + 0.09),
                     y + h * 0.26], fill=col)
    # empty dock chair with nameplate
    d.rectangle([x + w * 0.42, y + h * 0.66, x + w * 0.58, y + h * 0.70],
                fill=(90, 60, 30))
    d.rectangle([x + w * 0.44, y + h * 0.70, x + w * 0.46, y + h * 0.86],
                fill=(90, 60, 30))
    d.rectangle([x + w * 0.54, y + h * 0.70, x + w * 0.56, y + h * 0.86],
                fill=(90, 60, 30))
    d.rectangle([x + w * 0.42, y + h * 0.86, x + w * 0.58, y + h * 0.90],
                fill=(220, 210, 180))


def scene_niger(d, x, y, w, h):
    """Dawn savanna: guard post, army truck, flag at half-mast."""
    for i, col in enumerate([(240, 170, 90), (232, 150, 70), (220, 130, 60)]):
        d.rectangle([x, y + h * i / 3, x + w, y + h * (i + 1) / 3], fill=col)
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(190, 160, 90))
    d.ellipse([x + w * 0.78, y + h * 0.06, x + w * 0.92, y + h * 0.26],
              fill=(255, 220, 130))
    # guard post hut
    d.rectangle([x + w * 0.08, y + h * 0.42, x + w * 0.34, y + h * 0.64],
                fill=(140, 100, 60))
    d.polygon([(x + w * 0.05, y + h * 0.42), (x + w * 0.21, y + h * 0.28),
               (x + w * 0.37, y + h * 0.42)], fill=(90, 60, 30))
    # thin smoke from the post
    d.ellipse([x + w * 0.28, y + h * 0.16, x + w * 0.36, y + h * 0.28],
              fill=(120, 115, 105))
    # army truck
    d.rectangle([x + w * 0.52, y + h * 0.52, x + w * 0.86, y + h * 0.64],
                fill=(60, 90, 50))
    d.ellipse([x + w * 0.56, y + h * 0.62, x + w * 0.62, y + h * 0.68],
              fill=BLACK)
    d.ellipse([x + w * 0.76, y + h * 0.62, x + w * 0.82, y + h * 0.68],
              fill=BLACK)
    # flag at half-mast
    d.line([x + w * 0.90, y + h * 0.30, x + w * 0.90, y + h * 0.64],
           fill=(60, 60, 60), width=2)
    d.rectangle([x + w * 0.90, y + h * 0.34, x + w * 0.97, y + h * 0.42],
                fill=(255, 120, 40))


def scene_sudan(d, x, y, w, h):
    """Cracked sorghum field in Darfur: WFP sacks, a queue, dusty sky."""
    d.rectangle([x, y, x + w, y + h * 0.45], fill=(232, 196, 120))
    d.rectangle([x, y + h * 0.45, x + w, y + h], fill=(196, 150, 90))
    d.ellipse([x + w * 0.80, y + h * 0.06, x + w * 0.92, y + h * 0.24],
              fill=(255, 230, 150))
    # cracks in the dry earth
    for pts in [[(0.05, 0.55), (0.20, 0.62), (0.32, 0.58), (0.45, 0.66)],
                [(0.55, 0.52), (0.68, 0.60), (0.80, 0.56), (0.95, 0.64)],
                [(0.30, 0.72), (0.42, 0.80), (0.55, 0.76), (0.70, 0.84)]]:
        d.line([(x + w * px, y + h * py) for px, py in pts],
               fill=(120, 85, 50), width=2)
    # WFP sacks
    for i, sx in enumerate([0.06, 0.22, 0.38]):
        d.rounded_rectangle([x + w * sx, y + h * 0.66, x + w * (sx + 0.13),
                             y + h * 0.84], radius=3, fill=(240, 235, 220))
        d.text((x + w * sx + 3, y + h * 0.72), "WFP",
               font=fnt("sansb", 9), fill=BLUE)
    # queue of figures
    for i, px in enumerate([0.60, 0.72, 0.84]):
        person(d, x + w * px, y + h * 0.62, 15,
               (160, 60, 60) if i % 2 else (60, 90, 140))


def scene_bogor(d, x, y, w, h):
    """Pongkor mine mouth in the rain: orange rescuers, floodlights."""
    d.rectangle([x, y, x + w, y + h], fill=(60, 70, 90))
    d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(40, 70, 100))
    # mine entrance arch
    d.pieslice([x + w * 0.28, y + h * 0.22, x + w * 0.72, y + h * 0.78],
               180, 360, fill=(15, 15, 20))
    d.rectangle([x + w * 0.28, y + h * 0.50, x + w * 0.72, y + h * 0.78],
                fill=(15, 15, 20))
    # floodlight beams
    d.polygon([(x + w * 0.06, y + h * 0.30), (x + w * 0.34, y + h * 0.55),
               (x + w * 0.06, y + h * 0.58)], fill=(255, 230, 130))
    d.polygon([(x + w * 0.94, y + h * 0.30), (x + w * 0.66, y + h * 0.55),
               (x + w * 0.94, y + h * 0.58)], fill=(255, 230, 130))
    # orange rescue figures
    for i, px in enumerate([0.10, 0.20, 0.80, 0.88]):
        person(d, x + w * px, y + h * 0.66, 16, (255, 120, 20))
    # PONGKOR sign
    d.rectangle([x + w * 0.32, y + h * 0.08, x + w * 0.68, y + h * 0.20],
                fill=(240, 230, 200))
    d.text((x + w * 0.36, y + h * 0.10), "PONGKOR",
           font=fnt("sansb", 10), fill=INK)
    # rain
    for i in range(10):
        rx = x + w * (0.08 + 0.09 * i)
        d.line([rx, y + h * 0.04, rx - 3, y + h * 0.16],
               fill=(170, 190, 210), width=1)


def scene_nfl(d, x, y, w, h):
    """Bills kicker in the rain at Orchard Park: goalposts, the ball."""
    d.rectangle([x, y, x + w, y + h], fill=(90, 110, 130))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(30, 120, 50))
    d.line([x, y + h * 0.55, x + w, y + h * 0.55], fill=WHITE, width=2)
    # goalposts
    gx = x + w * 0.72
    d.line([gx, y + h * 0.55, gx, y + h * 0.18], fill=(255, 220, 60), width=4)
    d.line([gx - w * 0.10, y + h * 0.18, gx + w * 0.10, y + h * 0.18],
           fill=(255, 220, 60), width=4)
    d.line([gx - w * 0.10, y + h * 0.18, gx - w * 0.10, y + h * 0.34],
           fill=(255, 220, 60), width=3)
    d.line([gx + w * 0.10, y + h * 0.18, gx + w * 0.10, y + h * 0.34],
           fill=(255, 220, 60), width=3)
    # kicker mid-kick + the ball arcing
    person(d, x + w * 0.30, y + h * 0.60, 20, (0, 60, 160))
    d.ellipse([x + w * 0.58, y + h * 0.22, x + w * 0.64, y + h * 0.30],
              fill=(120, 70, 30))
    d.arc([x + w * 0.34, y + h * 0.20, x + w * 0.70, y + h * 0.72],
          300, 350, fill=WHITE, width=2)
    # wet crowd
    for i in range(10):
        cx = x + w * (0.05 + 0.09 * i)
        d.ellipse([cx, y + h * 0.86, cx + 7, y + h * 0.86 + 7],
                  fill=(30, 30, 60) if i % 2 else (200, 200, 220))
    # rain
    for i in range(12):
        rx = x + w * (0.06 + 0.08 * i)
        d.line([rx, y + h * 0.06, rx - 4, y + h * 0.22],
               fill=(190, 205, 220), width=1)


SCENES = {
    "summit": scene_summit, "gulf": scene_gulf, "stocks": scene_stocks,
    "storm": scene_storm, "kyiv": scene_kyiv, "wellington": scene_wellington,
    "madrid": scene_madrid, "gaza": scene_gaza, "hague": scene_hague,
    "niger": scene_niger, "sudan": scene_sudan, "bogor": scene_bogor,
    "nfl": scene_nfl,
}

# ---------------------------------------------------------------- content
LEADS = [
    {
        "region": "Europe", "place": "BRUSSELS", "scene": "summit",
        "headline": "EU summit FAILS: \u20ac2T budget & \u20ac45B Ukraine loan blocked",
        "body": ("27 leaders end 12+ hours in Brussels with no deal on the "
                 "2028\u20132034 budget or the 2027 Ukraine loan; day 2 "
                 "cancelled, talks resume 17\u201318 Dec. 24 of 27 back the "
                 "loan; Hungary, Czechia, Slovakia refuse."),
        "tag": "CONFIRMED/OFFICIAL", "tagcol": BLUE,
        "source": "Reuters, DW, Kommersant UA",
    },
    {
        "region": "Middle East", "place": "GULF", "scene": "gulf",
        "headline": "Gulf heats up: 2 killed in Kuwait; Houthis hit Aramco",
        "body": ("Thu 26 Nov: drone kills 2 Italian technicians at a Kuwait "
                 "air-defence site; Houthi projectile hits Aramco\u2019s "
                 "Jazan refinery, 1 Nepalese worker dead. Italy & Kuwait "
                 "blame Iran; Iran denies, calls it a \u2018false flag\u2019."),
        "tag": "REPORTED", "tagcol": PURPLE,
        "source": "Reuters, CNN, WSJ",
    },
    {
        "region": "Asia", "place": "SHANGHAI", "scene": "stocks",
        "headline": "China stocks surge most in 2+ years as Beijing steps in",
        "body": ("Shanghai +3.7% (3,606), CSI300 +4.2%, STAR 50 +15%, chip "
                 "sub-index +19% (daily record); Nikkei +2.11%, KOSPI "
                 "+4.34%. Industrial profits +20.1% YoY in Oct."),
        "tag": "CONFIRMED", "tagcol": TEAL,
        "source": "Reuters, MarketWatch",
    },
]

TILES = [
    {"region": "N. America", "place": "New Jersey", "scene": "storm",
     "headline": "Storm leaves ~1M in the dark",
     "body": ("Peak 961,000 out Thu; ~736,000 still out Fri. Floods top "
              "Sandy records; 440 flights cut."),
     "tag": "CONFIRMED"},
    {"region": "Europe", "place": "Kyiv", "scene": "kyiv",
     "headline": "Zelenskyy warns of mass strike; Trump: \u2018pull back\u2019",
     "body": ("Kyiv hit overnight: 7 hurt, mall + 2 buildings damaged; "
              "Crimea blackout. Trump sees a deal."),
     "tag": "REPORTED"},
    {"region": "Asia", "place": "Wellington", "scene": "wellington",
     "headline": "Luxon coalition 65/130 \u2014 one seat short",
     "body": ("Final count Fri: National 40, ACT 13, NZ First 12. "
              "Newcomer Opportunity 7 seats holds the balance."),
     "tag": "CONFIRMED"},
    {"region": "Europe", "place": "Madrid", "scene": "madrid",
     "headline": "Spain votes Sunday; S\u00e1nchez defiant",
     "body": ("Campaign ends Fri; polls: PP 31\u201332%, PSOE 31\u201332%; "
              "PP+Vox ~190/350. CIS poll: PSOE 34.4%."),
     "tag": "CONFIRMED"},
    {"region": "Middle East", "place": "Gaza", "scene": "gaza",
     "headline": "Gaza: 19 killed, 48 hurt in 48 hours",
     "body": ("18 killed Thu, 1 died of old wounds; toll since ceasefire "
              "1,705; total 74,772. Fri: 1 in Jabalia."),
     "tag": "REPORTED"},
    {"region": "Europe", "place": "The Hague", "scene": "hague",
     "headline": "Duterte trial opens Monday: 3 counts",
     "body": ("Ex-president, 81, faces 85 killings + 2 attempts "
              "(2011\u20132018) at The Hague; verdict ~2028."),
     "tag": "CONFIRMED"},
    {"region": "Africa", "place": "Niger", "scene": "niger",
     "headline": "Niger & Nigeria: 30 killed in two attacks",
     "body": ("Militants hit a Guard post in SW Niger Thu: 13 dead, 20 "
              "hurt. Gunmen kill 17 in Plateau, Nigeria."),
     "tag": "REPORTED"},
    {"region": "World", "place": "Sudan", "scene": "sudan",
     "headline": "16 hunger hotspots; famine risk in Sudan",
     "body": ("FAO/WFP Fri: hotspots 13 to 16. Sudan: 19.5M (41%) in "
              "crisis or worse; sorghum prices doubled."),
     "tag": "OFFICIAL"},
    {"region": "Asia", "place": "Bogor", "scene": "bogor",
     "headline": "Bogor: 13 dead, 14 still missing",
     "body": ("Basarnas Fri: 13 dead, 14 missing (toll 27). Search "
              "CLOSED Fri 20:00 WIB; police open probe."),
     "tag": "CONFIRMED"},
    {"region": "N. America", "place": "NFL", "scene": "nfl",
     "headline": "NFL: 3 games, 3 last-3-seconds finishes",
     "body": ("Bears 39\u201335 Lions (TD, 0:03); Eagles 39\u201338 Cowboys "
              "(59-yd FG, 0:02); Bills 13\u201310 Chiefs (57-yd FG)."),
     "tag": "CONFIRMED"},
]


# ---------------------------------------------------------------- cards
def draw_lead(d, x, y, w, h, lead, num):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE, width=1)
    SCENES[lead["scene"]](d, x + 1, y + 1, w - 2, 116)
    # number badge + region strip over the scene
    col = REGION_COLOUR[lead["region"]]
    d.rectangle([x + 1, y + 1, x + 25, y + 25], fill=col)
    d.text((x + 8, y + 4), str(num), font=fnt("sansb", 15), fill=WHITE)
    lab = "%s | %s" % (lead["region"].upper(), lead["place"])
    d.rectangle([x + 26, y + 1, x + 26 + int(d.textlength(lab, font=fnt("sansb", 11))) + 12, y + 25],
                fill=(0, 0, 0))
    d.text((x + 32, y + 5), lab, font=fnt("sansb", 11), fill=WHITE)
    # headline + body
    hl = wrap(d, lead["headline"], fnt("sansb", 20), w - 16)
    block(d, x + 8, y + 124, hl[:2], fnt("sansb", 20), INK, 23)
    bl = wrap(d, lead["body"], fnt("sans", 13), w - 16)
    block(d, x + 8, y + 172, bl[:5], fnt("sans", 13), INK, 16)
    # tag chip + source line at the bottom
    chip(d, x + 8, y + h - 24, lead["tag"], lead["tagcol"])
    sw = d.textlength(lead["source"], font=fnt("sans", 10))
    d.text((x + w - 8 - sw, y + h - 22), lead["source"],
           font=fnt("sans", 10), fill=GREY)


def draw_tile(d, x, y, w, h, tile, num):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE, width=1)
    SCENES[tile["scene"]](d, x + 1, y + 1, w - 2, 50)
    col = REGION_COLOUR[tile["region"]]
    d.rectangle([x + 1, y + 1, x + 19, y + 19], fill=col)
    d.text((x + 6, y + 3), str(num), font=fnt("sansb", 12), fill=WHITE)
    hl = wrap(d, tile["headline"], fnt("sansb", 13), w - 12)
    block(d, x + 6, y + 54, hl[:2], fnt("sansb", 13), INK, 15)
    bl = wrap(d, tile["body"], fnt("sans", 10), w - 12)
    block(d, x + 6, y + 86, bl[:3], fnt("sans", 10), INK, 12)
    d.text((x + 6, y + h - 14), tile["place"],
           font=fnt("sansb", 10), fill=col)
    tagw = int(d.textlength(tile["tag"], font=fnt("sansb", 10)) + 12)
    chip(d, x + w - 6 - tagw, y + h - 16, tile["tag"],
         TAG_COLOUR[tile["tag"]])


def draw_brief_header(d):
    d.text((8, 440), "THE DAY IN BRIEF", font=fnt("sansb", 14), fill=INK)
    legend = ["Europe", "N. America", "Asia", "Middle East", "Africa",
              "Latin America", "World"]
    lx = W - 8
    for name in reversed(legend):
        tw = d.textlength(name, font=fnt("sans", 10))
        lx -= tw + 12
        d.ellipse([lx, 445, lx + 7, 452], fill=REGION_COLOUR[name])
        d.text((lx + 9, 442), name, font=fnt("sans", 10), fill=GREY)
        lx -= 4

# ---------------------------------------------------------------- lower half
def draw_date_check(d):
    d.rectangle([8, 748, W - 8, 786], fill=CREAM, outline=GOLD, width=2)
    note = ("DATE CHECK \u2014 Kuwait drone & Jazan refinery attacks were "
            "THU 26 NOV (Iran\u2019s denial, \u2018false flag\u2019 claim, "
            "Riyadh intercepts); ECB\u2019s de Cos chosen THU 26 NOV; "
            "UK\u2013EU treaty text out THU 26 NOV; Cairo tanker blast WED "
            "25 NOV (driver held FRI 27 NOV); chess Game 3 played THU 26 "
            "NOV (draw, 1.5\u20131.5); Macy\u2019s delay announced WED 25 "
            "NOV; AI selloff WED 25 NOV. No 28 Nov stories on this page.")
    lines = wrap(d, note, fnt("sans", 11), W - 28)
    block(d, 16, 752, lines[:3], fnt("sans", 11), INK, 11.5)


def draw_pin(d, cx, cy, num, col, tx=None, ty=None):
    """Numbered map pin; tx/ty is the true spot when the pin is nudged."""
    if tx is not None:
        d.line([cx, cy, tx, ty], fill=(60, 60, 60), width=1)
        d.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], fill=col)
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=col,
              outline=WHITE, width=2)
    label = str(num)
    tw = d.textlength(label, font=fnt("sansb", 12))
    d.text((cx - tw / 2, cy - 7), label, font=fnt("sansb", 12), fill=WHITE)


def draw_map(d):
    x0, y0, mw, mh = 8, 820, 548, 135
    d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=SEA)
    land = {
        "na": [(0.02, 0.15), (0.10, 0.05), (0.20, 0.08), (0.26, 0.18),
               (0.24, 0.30), (0.16, 0.38), (0.08, 0.34), (0.03, 0.25)],
        "gl": [(0.27, 0.02), (0.32, 0.02), (0.33, 0.08), (0.28, 0.09)],
        "sa": [(0.24, 0.45), (0.30, 0.42), (0.34, 0.52), (0.30, 0.68),
               (0.26, 0.62), (0.23, 0.52)],
        "eu": [(0.46, 0.10), (0.52, 0.08), (0.55, 0.16), (0.52, 0.22),
               (0.47, 0.20), (0.44, 0.14)],
        "af": [(0.46, 0.30), (0.54, 0.28), (0.58, 0.38), (0.55, 0.55),
               (0.50, 0.58), (0.46, 0.45)],
        "as": [(0.55, 0.08), (0.75, 0.05), (0.90, 0.12), (0.95, 0.25),
               (0.88, 0.35), (0.75, 0.32), (0.62, 0.28), (0.55, 0.18)],
        "au": [(0.82, 0.72), (0.90, 0.70), (0.93, 0.78), (0.86, 0.82),
               (0.81, 0.77)],
    }
    for pts in land.values():
        fat = [(px, min(0.97, max(0.03, 0.5 + (py - 0.5) * 1.45)))
               for px, py in pts]
        d.polygon([(x0 + px * mw, y0 + py * mh) for px, py in fat],
                  fill=TAN)

    def to_xy(lon, lat):
        return (x0 + (lon + 170) / 360 * mw,
                y0 + (75 - lat) / 130 * mh)

    # (number, region, lon, lat, nudge-to or None)
    pins = [
        (1, "Europe", 4.35, 50.8, (262, 832)),
        (2, "Middle East", 47.5, 29.3, (348, 874)),
        (3, "Asia", 121.5, 31.2, None),
        (4, "N. America", -74.5, 40.2, (140, 868)),
        (5, "Europe", 30.5, 50.4, (318, 838)),
        (6, "Asia", 174.8, -41.3, None),
        (7, "Europe", -3.7, 40.4, (248, 866)),
        (8, "Middle East", 34.5, 31.5, (326, 860)),
        (9, "Europe", 4.3, 52.1, (288, 830)),
        (10, "Africa", 8.0, 13.5, None),
        (11, "Africa", 30.0, 13.0, None),
        (12, "Asia", 106.8, -6.6, None),
        (13, "N. America", -78.9, 42.9, (162, 846)),
    ]
    for num, region, lon, lat, nudge in pins:
        tx, ty = to_xy(lon, lat)
        if nudge is None:
            draw_pin(d, tx, ty, num, REGION_COLOUR[region])
        else:
            draw_pin(d, nudge[0], nudge[1], num, REGION_COLOUR[region],
                     tx, ty)
    # Europe detail inset
    ix, iy, iw, ih = 14, 884, 116, 64
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(250, 248, 240),
                outline=NAVY, width=1)
    d.text((ix + 5, iy + 3), "EUROPE DETAIL", font=fnt("sansb", 8), fill=NAVY)
    d.polygon([(ix + 30, iy + 22), (ix + 60, iy + 16), (ix + 80, iy + 26),
               (ix + 66, iy + 44), (ix + 40, iy + 46), (ix + 28, iy + 34)],
              fill=TAN)
    for num, px, py in [(1, 52, 30), (7, 34, 42), (9, 66, 24)]:
        d.ellipse([ix + px - 7, iy + py - 7, ix + px + 7, iy + py + 7],
                  fill=BLUE, outline=WHITE, width=1)
        tw = d.textlength(str(num), font=fnt("sansb", 9))
        d.text((ix + px - tw / 2, iy + py - 5), str(num),
               font=fnt("sansb", 9), fill=WHITE)


ALSO_ON = [
    "EU summit fails: talks resume 17\u201318 Dec.",
    "24 of 27 back Ukraine loan; 3 refuse.",
    "Kuwait: 2 Italian technicians killed.",
    "Houthis hit Jazan refinery: 1 killed.",
    "Brent $96.57 (+2.1%); up 3.9% on week.",
    "Shanghai +3.7%, CSI300 +4.2%.",
    "STAR 50 +15%, chip +19% (record).",
    "Gold $3,657 (+2.6%), silver +8.1%.",
    "BTC ~$60,422; Fear & Greed 12.",
    "Storm: ~961,000 customers out.",
    "Macy\u2019s parade moves to Saturday.",
    "Zelenskyy warns of mass strike.",
    "Kyiv: 7 hurt; Crimea blackout.",
    "Kushner: Putin wants peace on own terms.",
    "NZ: Luxon 65/130, 1 short.",
    "Spain votes Sunday; S\u00e1nchez defiant.",
    "Gaza: 19 killed, 48 hurt in 48h.",
    "Duterte trial opens Monday.",
    "Niger: 13 soldiers killed; Nigeria: 17.",
    "FAO/WFP: 16 hunger hotspots.",
    "Bogor: 13 dead, 14 missing.",
    "NFL: 3 games decided in final 3 seconds.",
    "Chess Game 3 drawn; 1.5\u20131.5.",
    "De Cos first Spanish ECB president.",
    "Hackers breach Cloud One.",
    "Zara & H&M shift $254m orders to India.",
    "India frees 164 (92 Indonesians) from ring.",
    "Libertadores final Saturday.",
    "UK\u2013EU treaty: 10-year break clause.",
    "Black Friday: shoppers return to malls.",
]


def draw_map_section(d):
    d.text((8, 790), "WHERE IT HAPPENED (PINS 1\u201313)",
           font=fnt("sansb", 13), fill=INK)
    right = "43 STORIES \u00b7 7 REGIONS"
    d.text((W - 8 - d.textlength(right, font=fnt("sansb", 13)), 790),
           right, font=fnt("sansb", 13), fill=NAVY)
    # region count strip across the top of the map
    counts = [("EUROPE 12", BLUE), ("N. AMERICA 7", TEAL),
              ("ASIA 11", RED), ("MIDDLE EAST 5", PURPLE),
              ("AFRICA 4", ORANGE), ("LATIN AMERICA 1", GREEN),
              ("WORLD 3", GREY)]
    seg = 548 / len(counts)
    for i, (lab, col) in enumerate(counts):
        sx = 8 + i * seg
        d.rectangle([sx, 806, sx + seg, 818], fill=col)
        tw = d.textlength(lab, font=fnt("sansb", 9))
        d.text((sx + (seg - tw) / 2, 808), lab, font=fnt("sansb", 9),
               fill=WHITE)
    draw_map(d)
    # ALSO ON, two columns of fifteen
    d.text((564, 804), "ALSO ON 27 NOVEMBER", font=fnt("sansb", 13),
           fill=INK)
    for i, line in enumerate(ALSO_ON):
        col = i // 15
        row = i % 15
        lx = 564 + col * 228
        ly = 819 + row * 9.0
        d.text((lx, ly), "%d. %s" % (i + 1, line), font=fnt("sans", 8),
               fill=INK)


def draw_bottom(d):
    note = ("LEFT OUT \u2014 RSOE \u2018Gaza kill 80\u2019 recycles a May "
            "2025 story (ignored); Facebook \u2018Daily Talk\u2019 market "
            "graphic conflicts with wire closes (not used); DataForgeStudio "
            "gold $3,703 outlier (not used). UK\u2013EU fee: \u2018low "
            "hundreds of millions\u2019 (Minister Hardy) vs \u2018low tens "
            "of millions\u2019 (official). Bogor: 13 vs 14 missing \u2014 "
            "Basarnas Fri: 13 dead, 14 missing.")
    lines = wrap(d, note, fnt("sans", 10), W - 24)
    block(d, 12, 959, lines[:2], fnt("sans", 10), GREY, 10)
    d.text((8, 981),
           "Sources: Reuters, AP, AFP, BBC, CNN, Al Jazeera, WSJ, Fox News, "
           "QNA, FIDE, Chess.com, FIFA, ICC, Kyiv, WFP, ReliefWeb, "
           "Basarnas, PowerOutage.us, KuCoin, Morningstar.",
           font=fnt("sans", 9), fill=GREY)
    d.rectangle([0, 994, W, H], fill=NAVY)
    foot = ("WIRES READ UP TO 01:00 WITA, 28 NOV 2026 (17:00 UTC 27 NOV) "
            "\u2014 BLACK FRIDAY CLOSE 13:00 ET: DOW 50,672 (+1.0%), "
            "S&P 7,264 (+1.1%), NASDAQ 23,945 (+1.5%)")
    centre(d, W / 2, 1005, foot, fnt("sansb", 10), GOLD_L)


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_key_numbers(d)
    for i, lead in enumerate(LEADS):
        draw_lead(d, [8, 346, 684][i], 152, 331, 284, lead, i + 1)
    draw_brief_header(d)
    for i, tile in enumerate(TILES):
        row, col = divmod(i, 5)
        draw_tile(d, 8 + col * 204, 460 + row * 144, 196, 140, tile, i + 1)
    draw_date_check(d)
    draw_map_section(d)
    draw_bottom(d)
    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
