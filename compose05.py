#!/usr/bin/env python3
"""compose05.py — THE WORLD TODAY, Saturday 5 December 2026.
Dense newspaper front page for the make.fun daily news-image bounty
(news-image-20261205). Draws everything fresh with PIL: 3 leads + 13
pictured cards = 16 drawn scenes, a dotted world map from land_grid.txt,
a UTC timeline, ALSO ON briefs and a red DATE CHECK box (4 Dec only).
Deterministic: same input -> byte-identical PNG.
"""
import math
import os
import random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024

# ---------- palette ----------
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (163, 18, 31)
RED_DK = (122, 12, 22)
NAVY = (31, 58, 95)
NAVY_LT = (47, 79, 122)
GOLD = (217, 164, 65)
SKY = (159, 195, 216)
SKY_DK = (110, 150, 180)
SEA = (46, 95, 122)
SAND = (217, 196, 154)
GREY = (107, 107, 107)
GREY_LT = (200, 195, 182)
GREEN = (74, 124, 89)
ORANGE = (224, 112, 32)
CREAM = (238, 230, 210)
BLACK = (15, 15, 15)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, font, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_lines(d, x, y, lines, font, fill=INK, leading=None, align="left", width=None):
    if leading is None:
        leading = font.size + 2
    for ln in lines:
        if align == "center" and width is not None:
            d.text((x + (width - font.getlength(ln)) / 2, y), ln, font=font, fill=fill)
        else:
            d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def fit_font(path, text, size, width):
    """Largest font size <= `size` that fits `text` in `width`."""
    s = size
    while s > 8:
        f = F(path, s)
        if f.getlength(text) <= width:
            return f
        s -= 1
    return F(path, 8)


def starburst(d, cx, cy, r, fill, n=12):
    pts = []
    for i in range(n * 2):
        ang = math.pi * i / n
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def poly(d, pts, fill, outline=None):
    d.polygon(pts, fill=fill, outline=outline)


def rect(d, box, fill, outline=None, width=1):
    d.rectangle(box, fill=fill, outline=outline, width=width)


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def line(d, pts, fill, width=1):
    d.line(pts, fill=fill, width=width)


def circle(d, cx, cy, r, fill, outline=None, width=1):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=width)


# =====================================================================
# SCENES — each draws into (x, y, w, h); one consistent flat style.
# =====================================================================

def scene_riyadh(d, x, y, w, h):
    """Lead 1: night over Riyadh, missile intercepted, burst in the sky."""
    rect(d, [x, y, x + w, y + h], fill=(22, 35, 61))
    for sx, sy in [(0.08, 0.12), (0.3, 0.06), (0.55, 0.15), (0.78, 0.08), (0.92, 0.2)]:
        circle(d, x + w * sx, y + h * sy, 1.5, fill=(220, 220, 200))
    # skyline
    base = y + h
    for bx, bw, bh in [(0.0, 0.14, 0.42), (0.15, 0.1, 0.55), (0.26, 0.12, 0.38),
                       (0.55, 0.11, 0.48), (0.67, 0.13, 0.36), (0.82, 0.1, 0.58),
                       (0.93, 0.07, 0.34)]:
        rect(d, [x + w * bx, base - h * bh, x + w * (bx + bw), base], fill=(12, 20, 38))
        for wy in range(3):
            for wx in range(2):
                rect(d, [x + w * (bx + 0.02 + wx * 0.05), base - h * bh + 4 + wy * 9,
                         x + w * (bx + 0.05 + wx * 0.05), base - h * bh + 9 + wy * 9],
                     fill=GOLD)
    # Kingdom Centre tower with its arch cut-out
    tx, tw, th = x + w * 0.40, w * 0.13, h * 0.78
    rect(d, [tx, base - th, tx + tw, base], fill=(16, 26, 48))
    d.pieslice([tx + tw * 0.18, base - th + th * 0.10, tx + tw * 0.82, base - th + th * 0.42],
               180, 360, fill=(22, 35, 61))
    # missile trail arcing in from top-left + interceptor burst
    pts = []
    for i in range(21):
        t = i / 20
        pts.append((x + w * (0.02 + 0.55 * t), y + h * (0.05 + 0.55 * t * t)))
    line(d, pts, fill=(255, 220, 140), width=3)
    bx, by = x + w * 0.60, y + h * 0.42
    starburst(d, bx, by, 13, fill=(255, 170, 60))
    starburst(d, bx, by, 7, fill=(255, 240, 180))
    circle(d, bx, by, 3, fill=WHITE)
    # small red interceptor dots
    circle(d, x + w * 0.72, y + h * 0.30, 3, fill=RED)
    circle(d, x + w * 0.80, y + h * 0.22, 2.5, fill=RED)


def scene_reko(d, x, y, w, h):
    """Lead 2: Reko Diq open-pit copper-gold mine at dusk."""
    rect(d, [x, y, x + w, y + h], fill=(226, 178, 120))
    circle(d, x + w * 0.82, y + h * 0.20, 13, fill=(240, 200, 110))
    # terraced pit
    for i, (ty, col) in enumerate([(0.42, (176, 122, 74)), (0.54, (158, 104, 60)),
                                  (0.66, (140, 90, 52)), (0.78, (120, 76, 44))]):
        rect(d, [x, y + h * ty, x + w, y + h * (ty + 0.13)], fill=col)
        rect(d, [x, y + h * ty, x + w, y + h * ty + 2], fill=(90, 58, 34))
    # haul road + truck
    line(d, [(x, y + h * 0.80), (x + w * 0.55, y + h * 0.62)], fill=(210, 190, 150), width=5)
    tx, ty = x + w * 0.42, y + h * 0.55
    rect(d, [tx, ty, tx + 26, ty + 12], fill=(232, 180, 40))
    rect(d, [tx + 26, ty + 3, tx + 34, ty + 12], fill=(200, 150, 30))
    circle(d, tx + 7, ty + 13, 4, fill=BLACK)
    circle(d, tx + 27, ty + 13, 4, fill=BLACK)
    # watchtower + fence
    wx, wy = x + w * 0.88, y + h * 0.30
    line(d, [(wx, wy), (wx, wy + 34)], fill=BLACK, width=3)
    rect(d, [wx - 8, wy - 8, wx + 8, wy + 2], fill=(90, 58, 34))
    line(d, [(x, y + h * 0.30), (x + w, y + h * 0.30)], fill=(120, 90, 60), width=2)
    # dust
    ellipse(d, [x + w * 0.55, y + h * 0.60, x + w * 0.72, y + h * 0.72], fill=(220, 200, 160))
    ellipse(d, [x + w * 0.62, y + h * 0.66, x + w * 0.78, y + h * 0.76], fill=(210, 185, 145))


def scene_tunnel(d, x, y, w, h):
    """Lead 3: Jikeng tunnel mouth, flames and smoke, bus behind a truck."""
    rect(d, [x, y, x + w, y + h], fill=(168, 178, 158))
    # hillside
    poly(d, [(x, y + h * 0.55), (x + w * 0.30, y + h * 0.10), (x + w * 0.70, y + h * 0.10),
             (x + w, y + h * 0.55), (x + w, y + h), (x, y + h)], fill=(110, 128, 100))
    # tunnel mouth (dark arch)
    mx, mw = x + w * 0.30, w * 0.40
    d.pieslice([mx, y + h * 0.18, mx + mw, y + h * 0.95], 180, 360, fill=(20, 20, 20))
    rect(d, [mx, y + h * 0.55, mx + mw, y + h * 0.95], fill=(20, 20, 20))
    # flames inside
    for fx, fr, fc in [(0.40, 12, (255, 140, 30)), (0.50, 16, (255, 190, 60)),
                       (0.60, 11, (255, 120, 20))]:
        starburst(d, x + w * fx, y + h * 0.72, fr, fill=fc, n=8)
    # smoke billowing out
    for sx, sy, sr in [(0.52, 0.30, 12), (0.60, 0.20, 15), (0.70, 0.28, 11), (0.64, 0.10, 13)]:
        circle(d, x + w * sx, y + h * sy, sr, fill=(90, 90, 90))
        circle(d, x + w * sx, y + h * sy, sr - 5, fill=(120, 120, 120))
    # road + bus + truck
    rect(d, [x, y + h * 0.88, x + w, y + h], fill=(70, 70, 70))
    for i in range(6):
        rect(d, [x + w * (0.05 + i * 0.16), y + h * 0.93, x + w * (0.11 + i * 0.16), y + h * 0.95],
             fill=(240, 220, 120))
    # truck (front) + bus (behind)
    rect(d, [x + w * 0.62, y + h * 0.68, x + w * 0.78, y + h * 0.86], fill=(200, 60, 40))
    rect(d, [x + w * 0.78, y + h * 0.72, x + w * 0.86, y + h * 0.86], fill=(180, 50, 35))
    rect(d, [x + w * 0.18, y + h * 0.64, x + w * 0.52, y + h * 0.86], fill=(240, 220, 90))
    for wx in range(4):
        rect(d, [x + w * (0.21 + wx * 0.08), y + h * 0.68, x + w * (0.26 + wx * 0.08), y + h * 0.76],
             fill=(120, 180, 210))
    circle(d, x + w * 0.24, y + h * 0.87, 4, fill=BLACK)
    circle(d, x + w * 0.46, y + h * 0.87, 4, fill=BLACK)


def scene_gambia(d, x, y, w, h):
    """Card 4: marble voting — drums in party colours, marble dropping, bell."""
    rect(d, [x, y, x + w, y + h], fill=CREAM)
    # three ballot drums
    cols = [(34, 139, 34), (255, 200, 40), (200, 30, 30)]
    for i, col in enumerate(cols):
        dx = x + w * (0.08 + i * 0.30)
        rect(d, [dx, y + h * 0.42, dx + w * 0.22, y + h * 0.92], fill=col)
        rect(d, [dx - 2, y + h * 0.38, dx + w * 0.22 + 2, y + h * 0.46], fill=(60, 60, 60))
        circle(d, dx + w * 0.11, y + h * 0.62, w * 0.045, fill=WHITE)
    # hand dropping a marble (simple sleeve + hand)
    hx, hy = x + w * 0.50, y + h * 0.10
    rect(d, [hx - 4, hy, hx + 10, hy + 16], fill=NAVY)
    ellipse(d, [hx - 6, hy + 14, hx + 12, hy + 26], fill=(222, 178, 140))
    # marble arc into middle drum
    for i, t in enumerate([0.0, 0.33, 0.66, 1.0]):
        mx = hx + (x + w * 0.50 - hx) * t
        my = hy + 26 + 14 * t * t
        circle(d, mx, my, 4, fill=(40, 90, 180))
    # bell above middle drum
    bx, by = x + w * 0.50, y + h * 0.30
    d.pieslice([bx - 8, by - 8, bx + 8, by + 8], 180, 360, fill=GOLD)
    rect(d, [bx - 2, by + 6, bx + 2, by + 10], fill=GOLD)
    # queue of voters (simple heads)
    for i, vx in enumerate([0.10, 0.22, 0.78, 0.90]):
        circle(d, x + w * vx, y + h * 0.86, 6, fill=(120, 80, 50) if i % 2 else (90, 60, 40))
        rect(d, [x + w * vx - 7, y + h * 0.92, x + w * vx + 7, y + h], fill=(70, 70, 110) if i % 2 else GREEN)


def scene_tanker(d, x, y, w, h):
    """Card 5: oil tanker burning off Fujairah."""
    rect(d, [x, y, x + w, y + h], fill=(188, 214, 228))
    circle(d, x + w * 0.85, y + h * 0.18, 9, fill=(245, 220, 130))
    # sea
    rect(d, [x, y + h * 0.62, x + w, y + h], fill=SEA)
    for i in range(5):
        line(d, [(x + w * (0.05 + i * 0.18), y + h * (0.72 + (i % 2) * 0.08)),
                 (x + w * (0.15 + i * 0.18), y + h * (0.72 + (i % 2) * 0.08))],
             fill=(200, 225, 235), width=2)
    # tanker hull
    rect(d, [x + w * 0.08, y + h * 0.48, x + w * 0.92, y + h * 0.66], fill=(140, 40, 32))
    rect(d, [x + w * 0.72, y + h * 0.34, x + w * 0.86, y + h * 0.48], fill=(220, 220, 210))
    rect(d, [x + w * 0.76, y + h * 0.26, x + w * 0.80, y + h * 0.34], fill=(90, 90, 90))
    # fire on deck + smoke
    starburst(d, x + w * 0.30, y + h * 0.44, 12, fill=(255, 150, 40), n=8)
    starburst(d, x + w * 0.30, y + h * 0.44, 6, fill=(255, 220, 120), n=8)
    for sx, sy, sr in [(0.30, 0.28, 9), (0.36, 0.16, 11), (0.44, 0.22, 8)]:
        circle(d, x + w * sx, y + h * sy, sr, fill=(70, 70, 70))
    # small rescue boat
    rect(d, [x + w * 0.60, y + h * 0.74, x + w * 0.74, y + h * 0.80], fill=(255, 140, 40))
    rect(d, [x + w * 0.63, y + h * 0.68, x + w * 0.68, y + h * 0.74], fill=(255, 140, 40))


def scene_tianwen(d, x, y, w, h):
    """Card 6: Tianwen-2 sampling the asteroid Kamo'oalewa."""
    rect(d, [x, y, x + w, y + h], fill=(8, 10, 24))
    for sx, sy in [(0.1, 0.15), (0.25, 0.08), (0.45, 0.2), (0.7, 0.1), (0.9, 0.25), (0.6, 0.05)]:
        circle(d, x + w * sx, y + h * sy, 1.2, fill=WHITE)
    # asteroid (irregular grey rock, lower right)
    ax, ay = x + w * 0.62, y + h * 0.68
    poly(d, [(ax - 26, ay - 6), (ax - 12, ay - 18), (ax + 8, ay - 16), (ax + 24, ay - 4),
             (ax + 20, ay + 12), (ax + 2, ay + 18), (ax - 18, ay + 12)], fill=(150, 145, 135))
    poly(d, [(ax - 12, ay - 18), (ax + 8, ay - 16), (ax + 2, ay - 2), (ax - 14, ay - 2)],
         fill=(180, 175, 165))
    for cx, cy, cr in [(-8, 4, 3), (10, 6, 4), (0, 10, 2)]:
        circle(d, ax + cx, ay + cy, cr, fill=(120, 115, 105))
    # spacecraft with solar panels + sampling arm
    sx, sy = x + w * 0.30, y + h * 0.30
    rect(d, [sx - 12, sy - 8, sx + 12, sy + 8], fill=(220, 190, 90))
    rect(d, [sx - 34, sy - 5, sx - 12, sy + 5], fill=(60, 100, 180))
    rect(d, [sx + 12, sy - 5, sx + 34, sy + 5], fill=(60, 100, 180))
    line(d, [(sx + 12, sy - 5), (sx - 12, sy - 5)], fill=(60, 100, 180), width=2)
    # arm reaching down to the rock
    line(d, [(sx, sy + 8), (ax - 6, ay - 16)], fill=(220, 190, 90), width=3)
    circle(d, ax - 6, ay - 16, 4, fill=(255, 240, 180))
    # dust puffs at contact
    for px, py, pr in [(-14, -20, 3), (2, -22, 2), (8, -14, 2)]:
        circle(d, ax + px, ay + py, pr, fill=(200, 195, 185))
    # Earth far away (small blue disc)
    circle(d, x + w * 0.88, y + h * 0.14, 7, fill=(70, 130, 200))
    d.pieslice([x + w * 0.88 - 7, y + h * 0.14 - 7, x + w * 0.88 + 7, y + h * 0.14 + 7],
               200, 330, fill=(120, 200, 120))


def scene_mi6(d, x, y, w, h):
    """Card 7: MI6 chief warns on AI at the Doha Forum."""
    rect(d, [x, y, x + w, y + h], fill=(214, 196, 178))
    # Doha skyline (West Bay towers)
    base = y + h
    for bx, bw, bh, col in [(0.02, 0.10, 0.45, (90, 80, 100)), (0.14, 0.08, 0.60, (70, 60, 85)),
                            (0.24, 0.09, 0.50, (90, 80, 100)), (0.78, 0.09, 0.55, (70, 60, 85)),
                            (0.89, 0.09, 0.42, (90, 80, 100))]:
        rect(d, [x + w * bx, base - h * bh, x + w * (bx + bw), base], fill=col)
    # twisted tower
    poly(d, [(x + w * 0.60, base), (x + w * 0.64, base - h * 0.62), (x + w * 0.70, base - h * 0.62),
             (x + w * 0.66, base)], fill=(60, 52, 75))
    # screen with AI robot head
    sx, sy, sw, sh = x + w * 0.36, y + h * 0.08, w * 0.28, h * 0.42
    rect(d, [sx, sy, sx + sw, sy + sh], fill=(20, 30, 50))
    rect(d, [sx + sw * 0.30, sy + sh * 0.22, sx + sw * 0.70, sy + sh * 0.62], fill=(200, 210, 220))
    circle(d, sx + sw * 0.42, sy + sh * 0.40, 3, fill=RED)
    circle(d, sx + sw * 0.58, sy + sh * 0.40, 3, fill=RED)
    line(d, [(sx + sw * 0.38, sy + sh * 0.52), (sx + sw * 0.62, sy + sh * 0.52)], fill=INK, width=2)
    # podium + speaker silhouette
    px, py = x + w * 0.50, y + h * 0.78
    poly(d, [(px - 16, py + 16), (px - 10, py - 6), (px + 10, py - 6), (px + 16, py + 16)], fill=(70, 40, 50))
    circle(d, px, py - 14, 8, fill=(222, 178, 140))
    rect(d, [px - 9, py - 7, px + 9, py + 2], fill=(40, 40, 60))
    line(d, [(px - 12, py - 4), (px - 20, py - 14)], fill=BLACK, width=2)
    circle(d, px - 20, py - 14, 3, fill=BLACK)


def scene_forthood(d, x, y, w, h):
    """Card 8: Fort Hood — flag at half-mast over the base gate."""
    rect(d, [x, y, x + w, y + h], fill=(196, 214, 228))
    circle(d, x + w * 0.85, y + h * 0.16, 10, fill=(245, 225, 140))
    # flagpole + US flag at half-mast
    fx = x + w * 0.18
    line(d, [(fx, y + h * 0.10), (fx, y + h * 0.95)], fill=(80, 80, 80), width=3)
    rect(d, [fx, y + h * 0.22, fx + w * 0.30, y + h * 0.44], fill=WHITE)
    for i in range(4):
        rect(d, [fx, y + h * (0.22 + i * 0.055), fx + w * 0.30, y + h * (0.245 + i * 0.055)], fill=RED)
    rect(d, [fx, y + h * 0.22, fx + w * 0.13, y + h * 0.33], fill=NAVY)
    # base gate + sign
    gx, gy, gw = x + w * 0.52, y + h * 0.55, w * 0.42
    rect(d, [gx, gy, gx + gw, gy + h * 0.12], fill=(120, 100, 80))
    rect(d, [gx, gy + h * 0.12, gx + 4, y + h * 0.95], fill=(90, 75, 60))
    rect(d, [gx + gw - 4, gy + h * 0.12, gx + gw, y + h * 0.95], fill=(90, 75, 60))
    f = F(SANS_B, 9)
    d.text((gx + gw / 2 - f.getlength("FORT HOOD") / 2, gy + 2), "FORT HOOD", font=f, fill=WHITE)
    # low building + fence
    rect(d, [x + w * 0.52, y + h * 0.78, x + w * 0.94, y + h * 0.95], fill=(170, 150, 120))
    for i in range(3):
        rect(d, [x + w * (0.56 + i * 0.12), y + h * 0.82, x + w * (0.62 + i * 0.12), y + h * 0.90],
             fill=(60, 70, 90))
    line(d, [(x, y + h * 0.95), (x + w, y + h * 0.95)], fill=(90, 80, 60), width=2)


def scene_machado(d, x, y, w, h):
    """Card 9: Machado's convoy pelted with stones on the road to Portuguesa."""
    rect(d, [x, y, x + w, y + h], fill=(190, 210, 225))
    # hills + shrine
    poly(d, [(x, y + h * 0.55), (x + w * 0.25, y + h * 0.30), (x + w * 0.55, y + h * 0.55)], fill=GREEN)
    poly(d, [(x + w * 0.45, y + h * 0.55), (x + w * 0.75, y + h * 0.28), (x + w, y + h * 0.55)], fill=(90, 140, 90))
    # basilica silhouette (white, domed) on the hill
    bx, by = x + w * 0.78, y + h * 0.30
    rect(d, [bx - 14, by, bx + 14, by + 16], fill=WHITE)
    d.pieslice([bx - 9, by - 10, bx + 9, by + 8], 180, 360, fill=WHITE)
    rect(d, [bx - 1, by - 16, bx + 1, by - 8], fill=WHITE)
    # road
    poly(d, [(x, y + h), (x + w * 0.30, y + h * 0.55), (x + w * 0.70, y + h * 0.55), (x + w, y + h)],
         fill=(110, 110, 110))
    line(d, [(x + w * 0.50, y + h * 0.62), (x + w * 0.50, y + h * 0.95)], fill=(240, 220, 120), width=2)
    # convoy: three cars
    for i, (cx, col) in enumerate([(0.28, WHITE), (0.44, (70, 120, 200)), (0.60, (200, 60, 50))]):
        carx, cary = x + w * cx, y + h * 0.72
        rect(d, [carx, cary, carx + w * 0.13, cary + 10], fill=col)
        rect(d, [carx + 4, cary - 6, carx + w * 0.13 - 6, cary], fill=col)
        circle(d, carx + 5, cary + 11, 3, fill=BLACK)
        circle(d, carx + w * 0.13 - 5, cary + 11, 3, fill=BLACK)
    # stones flying in from the side
    for sx, sy in [(0.12, 0.62), (0.18, 0.55), (0.08, 0.70), (0.22, 0.68)]:
        circle(d, x + w * sx, y + h * sy, 2.5, fill=(90, 90, 90))
        line(d, [(x + w * (sx - 0.05), y + h * (sy + 0.04)), (x + w * sx, y + h * sy)],
             fill=(90, 90, 90), width=1)


def scene_gaza(d, x, y, w, h):
    """Card 10: flooded tent camp in Gaza — tents half under brown water, rain."""
    rect(d, [x, y, x + w, y + h], fill=(168, 172, 178))
    # rain streaks
    for i in range(10):
        rx = x + w * (0.05 + i * 0.09)
        ry = y + h * (0.05 + (i % 3) * 0.12)
        line(d, [(rx, ry), (rx - 3, ry + 10)], fill=(220, 225, 230), width=1)
    # tents (back row)
    for i, tx in enumerate([0.06, 0.30, 0.54, 0.76]):
        poly(d, [(x + w * tx, y + h * 0.55), (x + w * (tx + 0.09), y + h * 0.32),
                 (x + w * (tx + 0.18), y + h * 0.55)], fill=(210, 205, 195))
    # flood water
    rect(d, [x, y + h * 0.58, x + w, y + h], fill=(122, 96, 62))
    for i in range(4):
        line(d, [(x + w * (0.05 + i * 0.22), y + h * (0.68 + (i % 2) * 0.1)),
                 (x + w * (0.16 + i * 0.22), y + h * (0.68 + (i % 2) * 0.1))],
             fill=(160, 140, 100), width=2)
    # tents (front row, half submerged)
    for i, tx in enumerate([0.12, 0.44, 0.72]):
        poly(d, [(x + w * tx, y + h * 0.78), (x + w * (tx + 0.08), y + h * 0.58),
                 (x + w * (tx + 0.16), y + h * 0.78)], fill=(225, 220, 208))
        rect(d, [x + w * (tx + 0.06), y + h * 0.70, x + w * (tx + 0.10), y + h * 0.78], fill=(60, 55, 50))
    # a figure wading with a bundle on the head
    fx, fy = x + w * 0.86, y + h * 0.72
    circle(d, fx, fy - 12, 5, fill=(90, 60, 40))
    rect(d, [fx - 4, fy - 7, fx + 4, fy + 8], fill=(140, 60, 60))
    ellipse(d, [fx - 6, fy - 20, fx + 6, fy - 14], fill=(220, 200, 140))


def scene_sharaa(d, x, y, w, h):
    """Card 11: rebuilding in Syria — cranes over new blocks, Doha towers behind."""
    rect(d, [x, y, x + w, y + h], fill=(214, 200, 170))
    # distant Doha towers
    for bx, bw, bh in [(0.70, 0.08, 0.42), (0.80, 0.07, 0.52), (0.89, 0.08, 0.38)]:
        rect(d, [x + w * bx, y + h * 0.95 - h * bh, x + w * (bx + bw), y + h * 0.95], fill=(130, 120, 135))
    # new apartment blocks
    for i, (bx, bh) in enumerate([(0.04, 0.42), (0.20, 0.55), (0.38, 0.46)]):
        rect(d, [x + w * bx, y + h * 0.95 - h * bh, x + w * (bx + 0.14), y + h * 0.95], fill=(240, 232, 210))
        for wy in range(3):
            for wx in range(2):
                rect(d, [x + w * (bx + 0.02 + wx * 0.06), y + h * 0.95 - h * bh + 6 + wy * 11,
                         x + w * (bx + 0.05 + wx * 0.06), y + h * 0.95 - h * bh + 12 + wy * 11],
                     fill=(90, 110, 140))
    # cranes
    for cx in [0.16, 0.44]:
        line(d, [(x + w * cx, y + h * 0.95), (x + w * cx, y + h * 0.10)], fill=(200, 160, 40), width=3)
        line(d, [(x + w * (cx - 0.10), y + h * 0.10), (x + w * (cx + 0.12), y + h * 0.10)],
             fill=(200, 160, 40), width=3)
        line(d, [(x + w * (cx + 0.12), y + h * 0.10), (x + w * (cx + 0.12), y + h * 0.22)],
             fill=(120, 100, 60), width=1)
        rect(d, [x + w * (cx + 0.10), y + h * 0.22, x + w * (cx + 0.14), y + h * 0.26], fill=(120, 100, 60))
    # Syrian flag on a pole
    fx = x + w * 0.62
    line(d, [(fx, y + h * 0.20), (fx, y + h * 0.95)], fill=(80, 80, 80), width=2)
    rect(d, [fx, y + h * 0.20, fx + 26, y + h * 0.26], fill=(0, 120, 60))
    rect(d, [fx, y + h * 0.26, fx + 26, y + h * 0.32], fill=WHITE)
    rect(d, [fx, y + h * 0.32, fx + 26, y + h * 0.38], fill=(20, 20, 20))
    for sx in [8, 15]:
        starburst(d, fx + sx, y + h * 0.29, 2.5, fill=RED, n=5)


def scene_belgium(d, x, y, w, h):
    """Card 12: Brussels — Atomium over a budget table with a EUR 10bn gap."""
    rect(d, [x, y, x + w, y + h], fill=(200, 212, 224))
    # Atomium (spheres + tubes)
    cx, cy = x + w * 0.26, y + h * 0.34
    pts = [(cx, cy - 18), (cx - 18, cy - 8), (cx + 18, cy - 8), (cx - 12, cy + 12), (cx + 12, cy + 12)]
    for ax, ay in pts:
        for bx, by in pts:
            if (ax, ay) != (bx, by):
                line(d, [(ax, ay), (bx, by)], fill=(140, 150, 160), width=1)
    for ax, ay in pts:
        circle(d, ax, ay, 7, fill=(210, 220, 230), outline=(120, 130, 140), width=1)
    # government building
    bx, by, bw = x + w * 0.58, y + h * 0.52, w * 0.38
    rect(d, [bx, by, bx + bw, y + h * 0.92], fill=(150, 140, 120))
    poly(d, [(bx - 4, by), (bx + bw / 2, by - 12), (bx + bw + 4, by)], fill=(110, 100, 85))
    for i in range(3):
        rect(d, [bx + 4 + i * (bw - 8) / 3, by + 8, bx + 10 + i * (bw - 8) / 3, y + h * 0.92],
             fill=(220, 215, 200))
    # budget paper with a red gap
    px, py = x + w * 0.62, y + h * 0.12
    rect(d, [px, py, px + w * 0.30, py + 16], fill=WHITE, outline=(120, 120, 120), width=1)
    line(d, [(px + 3, py + 5), (px + w * 0.30 - 3, py + 5)], fill=INK, width=1)
    line(d, [(px + 3, py + 10), (px + w * 0.18, py + 10)], fill=INK, width=1)
    line(d, [(px + 3, py + 14), (px + w * 0.22, py + 14)], fill=RED, width=2)


def scene_f16(d, x, y, w, h):
    """Card 13: two jets over the Gulf — one trailing smoke after the F-16 went down."""
    rect(d, [x, y, x + w, y + h], fill=(150, 190, 220))
    circle(d, x + w * 0.85, y + h * 0.16, 10, fill=(245, 228, 150))
    # sea below
    rect(d, [x, y + h * 0.72, x + w, y + h], fill=SEA)
    for i in range(4):
        line(d, [(x + w * (0.05 + i * 0.22), y + h * (0.80 + (i % 2) * 0.06)),
                 (x + w * (0.15 + i * 0.22), y + h * (0.80 + (i % 2) * 0.06))],
             fill=(200, 225, 235), width=2)
    # ship silhouette
    rect(d, [x + w * 0.68, y + h * 0.62, x + w * 0.88, y + h * 0.70], fill=(60, 60, 70))
    # jet 1 (upper, banking away)
    jx, jy = x + w * 0.30, y + h * 0.30
    poly(d, [(jx - 22, jy + 6), (jx + 14, jy - 2), (jx + 24, jy + 2), (jx + 10, jy + 6),
             (jx - 6, jy + 12)], fill=(120, 125, 135))
    poly(d, [(jx + 2, jy - 2), (jx + 10, jy - 12), (jx + 14, jy - 2)], fill=(100, 105, 115))
    # jet 2 (lower, trailing smoke)
    jx2, jy2 = x + w * 0.62, y + h * 0.48
    poly(d, [(jx2 - 20, jy2 + 6), (jx2 + 12, jy2 - 2), (jx2 + 22, jy2 + 2), (jx2 + 8, jy2 + 6),
             (jx2 - 6, jy2 + 12)], fill=(90, 95, 105))
    for i, (sx, sy, sr) in enumerate([(0.42, 0.52, 7), (0.36, 0.56, 9), (0.30, 0.60, 8)]):
        circle(d, x + w * sx, y + h * sy, sr, fill=(80, 80, 80))
    # small orange flash at jet 2
    starburst(d, jx2 + 24, jy2 + 2, 6, fill=(255, 160, 50), n=8)


def scene_moscow(d, x, y, w, h):
    """Card 14: Moscow — St Basil's domes, Kremlin wall, two summoned envoys' flags."""
    rect(d, [x, y, x + w, y + h], fill=(228, 190, 150))
    circle(d, x + w * 0.82, y + h * 0.18, 11, fill=(240, 200, 110))
    # Kremlin wall
    rect(d, [x, y + h * 0.72, x + w, y + h * 0.95], fill=(160, 60, 45))
    for i in range(6):
        rect(d, [x + w * (0.03 + i * 0.16), y + h * 0.66, x + w * (0.09 + i * 0.16), y + h * 0.72],
             fill=(160, 60, 45))
    # St Basil's domes
    domes = [(0.18, 0.34, 12, RED), (0.32, 0.26, 14, (30, 120, 80)), (0.46, 0.34, 12, GOLD),
             (0.58, 0.28, 13, (40, 90, 160))]
    for dx, dy, dr, col in domes:
        cx, cy = x + w * dx, y + h * dy
        circle(d, cx, cy, dr, fill=col)
        poly(d, [(cx - dr, cy), (cx, cy - dr - 6), (cx + dr, cy)], fill=col)
        rect(d, [cx - dr * 0.7, cy, cx + dr * 0.7, y + h * 0.72], fill=(235, 225, 205))
    # two flags on poles (UK + France, simplified)
    for i, fx in enumerate([0.72, 0.86]):
        px = x + w * fx
        line(d, [(px, y + h * 0.40), (px, y + h * 0.95)], fill=(80, 80, 80), width=2)
        if i == 0:  # Union Jack (simplified)
            rect(d, [px, y + h * 0.40, px + 22, y + h * 0.54], fill=(30, 60, 140))
            line(d, [(px, y + h * 0.47), (px + 22, y + h * 0.47)], fill=WHITE, width=3)
            line(d, [(px + 11, y + h * 0.40), (px + 11, y + h * 0.54)], fill=WHITE, width=3)
            line(d, [(px, y + h * 0.47), (px + 22, y + h * 0.47)], fill=RED, width=1)
            line(d, [(px + 11, y + h * 0.40), (px + 11, y + h * 0.54)], fill=RED, width=1)
        else:  # Tricolore
            rect(d, [px, y + h * 0.40, px + 7, y + h * 0.54], fill=(30, 60, 140))
            rect(d, [px + 7, y + h * 0.40, px + 15, y + h * 0.54], fill=WHITE)
            rect(d, [px + 15, y + h * 0.40, px + 22, y + h * 0.54], fill=RED)


def scene_storm(d, x, y, w, h):
    """Card 15: weekend storm — tornado over the plains, snow on the Rockies."""
    rect(d, [x, y, x + w, y + h], fill=(120, 135, 155))
    # Rockies (snow-capped) behind
    for bx, bw, bh in [(0.55, 0.22, 0.55), (0.72, 0.20, 0.65), (0.88, 0.14, 0.45)]:
        poly(d, [(x + w * bx, y + h * 0.95), (x + w * (bx + bw / 2), y + h * (0.95 - bh)),
                 (x + w * (bx + bw), y + h * 0.95)], fill=(90, 100, 120))
        poly(d, [(x + w * (bx + bw / 2 - 0.05), y + h * (0.95 - bh)),
                 (x + w * (bx + bw / 2), y + h * (0.95 - bh - 0.06)),
                 (x + w * (bx + bw / 2 + 0.05), y + h * (0.95 - bh))], fill=WHITE)
    # plains
    rect(d, [x, y + h * 0.80, x + w, y + h], fill=(110, 150, 90))
    # storm clouds
    for cx, cy, cr in [(0.20, 0.18, 14), (0.32, 0.12, 18), (0.48, 0.18, 13), (0.62, 0.10, 15)]:
        circle(d, x + w * cx, y + h * cy, cr, fill=(70, 75, 85))
        circle(d, x + w * cx, y + h * cy, cr - 6, fill=(95, 100, 110))
    # tornado funnel
    tx = x + w * 0.34
    poly(d, [(tx - 16, y + h * 0.28), (tx + 16, y + h * 0.28), (tx + 5, y + h * 0.82),
             (tx - 5, y + h * 0.82)], fill=(150, 155, 165))
    poly(d, [(tx - 16, y + h * 0.28), (tx + 16, y + h * 0.28), (tx + 10, y + h * 0.45),
             (tx - 10, y + h * 0.45)], fill=(120, 125, 135))
    ellipse(d, [tx - 14, y + h * 0.80, tx + 14, y + h * 0.88], fill=(130, 120, 100))
    # lightning
    poly(d, [(x + w * 0.70, y + h * 0.24), (x + w * 0.64, y + h * 0.44), (x + w * 0.69, y + h * 0.44),
             (x + w * 0.62, y + h * 0.62), (x + w * 0.70, y + h * 0.40), (x + w * 0.66, y + h * 0.40)],
         fill=(255, 230, 80))
    # rain streaks
    for i in range(6):
        rx = x + w * (0.06 + i * 0.08)
        line(d, [(rx, y + h * 0.40), (rx - 2, y + h * 0.52)], fill=(200, 205, 215), width=1)


def scene_doordash(d, x, y, w, h):
    """Card 16: DoorDash courier on a scooter, phone flashing a breach alert."""
    rect(d, [x, y, x + w, y + h], fill=(210, 200, 185))
    # street + buildings
    rect(d, [x, y + h * 0.70, x + w, y + h], fill=(120, 118, 110))
    for bx, bw, bh in [(0.02, 0.16, 0.42), (0.80, 0.16, 0.50)]:
        rect(d, [x + w * bx, y + h * 0.70 - h * bh, x + w * (bx + bw), y + h * 0.70], fill=(150, 140, 125))
        for wy in range(2):
            rect(d, [x + w * (bx + 0.03), y + h * 0.70 - h * bh + 6 + wy * 12,
                     x + w * (bx + 0.06), y + h * 0.70 - h * bh + 12 + wy * 12], fill=(90, 100, 120))
    # scooter + rider
    sx, sy = x + w * 0.30, y + h * 0.66
    circle(d, sx - 14, sy + 8, 6, fill=BLACK)
    circle(d, sx + 16, sy + 8, 6, fill=BLACK)
    line(d, [(sx - 14, sy + 8), (sx + 16, sy + 8)], fill=(200, 50, 50), width=4)
    line(d, [(sx + 14, sy + 8), (sx + 18, sy - 8)], fill=(200, 50, 50), width=3)
    line(d, [(sx - 2, sy + 8), (sx - 4, sy - 10)], fill=(200, 50, 50), width=3)
    # rider
    circle(d, sx - 2, sy - 20, 6, fill=(222, 178, 140))
    rect(d, [sx - 8, sy - 14, sx + 4, sy + 2], fill=(30, 90, 140))
    rect(d, [sx - 14, sy - 12, sx - 6, sy - 2], fill=RED)  # delivery box on back
    # big phone with alert
    px, py, pw, ph = x + w * 0.62, y + h * 0.14, w * 0.26, h * 0.62
    rect(d, [px, py, px + pw, py + ph], fill=(25, 25, 30))
    rect(d, [px + 3, py + 3, px + pw - 3, py + ph - 3], fill=(240, 240, 235))
    # food bag on the phone screen
    rect(d, [px + pw * 0.25, py + ph * 0.42, px + pw * 0.75, py + ph * 0.68], fill=(220, 90, 40))
    rect(d, [px + pw * 0.35, py + ph * 0.36, px + pw * 0.65, py + ph * 0.44], fill=(200, 70, 30))
    # red warning triangle
    tx, ty = px + pw / 2, py + ph * 0.20
    poly(d, [(tx, ty - 9), (tx + 10, ty + 7), (tx - 10, ty + 7)], fill=RED)
    f = F(SANS_B, 11)
    d.text((tx - f.getlength("!") / 2, ty - 5), "!", font=f, fill=WHITE)


# =====================================================================
# MAP
# =====================================================================
# Pin anchors (grid col, row) — each sits exactly on a land dot.
# Hand-tuned for clear separation (min centre distance 20.4 px at
# 9.5 x 9.0 dot spacing, 18 px pins) while staying near the true place.
PINS = {
    1: (42, 9),    # Riyadh — Saudi coalition response
    2: (43, 7),    # Reko Diq, Pakistan
    3: (52, 10),   # Fujian, China
    4: (29, 11),   # Banjul, Gambia
    5: (43, 11),   # Fujairah / Gulf of Oman
    6: (54, 8),    # Beijing — Tianwen-2
    7: (40, 8),    # Doha — MI6 / Doha Forum
    8: (13, 9),    # Fort Hood, Texas
    9: (14, 12),   # Portuguesa, Venezuela
    10: (37, 10),  # Gaza
    11: (37, 7),   # Damascus — al-Sharaa
    12: (33, 6),   # Brussels
    13: (41, 6),   # Tehran — F-16 claim
    14: (40, 4),   # Moscow
    15: (16, 5),   # Ohio Valley — US storm
    16: (9, 7),    # San Francisco — DoorDash
}


def load_grid():
    grid = []
    with open(os.path.join(HERE, "land_grid.txt")) as fh:
        for line in fh:
            line = line.strip()
            if line:
                grid.append(line)
    return grid


def draw_map(d, x0, y0, pin_x, pin_y):
    """Dotted world map, 21 Nov style: navy dots r=1.6 on the 64x26 grid,
    rows 0-20 only (the tail rows 21-25 fall outside the panel, as in the
    4 Dec entry). Pins sit exactly on land dots."""
    grid = load_grid()
    dx, dy = 9.5, 9.0
    for r in range(0, 20):
        row = grid[r]
        for c in range(64):
            if row[c] == "1":
                px = x0 + dx * c
                py = y0 + dy * r
                circle(d, px, py, 1.6, fill=NAVY)
    pin_r = 9
    for num, (c, r) in sorted(PINS.items()):
        px = pin_x(c)
        py = pin_y(r)
        circle(d, px, py, pin_r, fill=RED, outline=(120, 10, 20), width=1)
        f = F(SANS_B, 10)
        t = str(num)
        d.text((px - f.getlength(t) / 2, py - 7), t, font=f, fill=WHITE)


# =====================================================================
# CONTENT
# =====================================================================

LEADS = [
    dict(num=0, kicker="SAUDI ARABIA · YEMEN", head="RIYADH HITS BACK AT HOUTHIS",
         body="The Saudi-led coalition launched a \u201cdecisive military response\u201d after "
              "Houthi missiles and drones targeted Riyadh and a Red Sea port. The Houthis "
              "threatened Riyadh\u2019s Al Faisaliah Tower.",
         scene=scene_riyadh),
    dict(num=0, kicker="PAKISTAN · BALOCHISTAN", head="GUNMEN SEIZE MINE, TAKE 30 HOSTAGE",
         body="Militants stormed Barrick\u2019s Reko Diq copper-gold camp, killing five and "
              "holding about two dozen workers, including Australians and South Africans. "
              "Troops rescued 950 people.",
         scene=scene_reko),
    dict(num=0, kicker="CHINA · FUJIAN", head="TUNNEL FIRE KILLS 26",
         body="A truck tyre caught fire in the Jikeng tunnel, trapping a bus and other "
              "vehicles in thick smoke. Most of the dead were bus passengers. The driver "
              "was detained.",
         scene=scene_tunnel),
]

CARDS_ROW1 = [
    dict(num=4, kicker="GAMBIA · VOTE", head="BARROW SEEKS THIRD TERM",
         body="Gambians voted with marbles in drums as Barrow sought a third term.",
         scene=scene_gambia),
    dict(num=5, kicker="GULF OF OMAN", head="THIRD TANKER HIT OFF FUJAIRAH",
         body="An India-flagged tanker with 33 crew was struck off Fujairah.",
         scene=scene_tanker),
    dict(num=6, kicker="SPACE · CHINA", head="TIANWEN-2 GRABS ASTEROID SAMPLE",
         body="China\u2019s probe sampled Kamo\u2019oalewa, the smallest body ever sampled.",
         scene=scene_tianwen),
    dict(num=7, kicker="DOHA FORUM · MI6", head="SPY CHIEF WARNS OF AI PERIL",
         body="MI6 chief Metreweli called AI risks \u201cpotentially catastrophic\u201d.",
         scene=scene_mi6),
    dict(num=8, kicker="UNITED STATES · TEXAS", head="FIRING SQUAD FOR FORT HOOD KILLER",
         body="Nidal Hasan was due to face a firing squad at 1pm CT \u2014 the first since 1961.",
         scene=scene_forthood),
    dict(num=9, kicker="VENEZUELA", head="STONES THROWN AT MACHADO CONVOY",
         body="Maria Corina Machado\u2019s convoy was pelted with stones on the road to a shrine.",
         scene=scene_machado),
    dict(num=10, kicker="GAZA", head="FLOODS SWAMP 12 CAMPS",
         body="Storms flooded 12 camps, affecting 4,000, as WHO warned of meningitis.",
         scene=scene_gaza),
]

CARDS_ROW2 = [
    dict(num=11, kicker="SYRIA · DOHA", head="SHARAA: 3M SYRIANS HAVE RETURNED",
         body="Al-Sharaa: over 3m displaced Syrians have returned.",
         scene=scene_sharaa),
    dict(num=12, kicker="BELGIUM", head="DE WEVER CALLS MONDAY BUDGET TALKS",
         body="Coalition partners meet Monday over a \u20ac10bn budget gap.",
         scene=scene_belgium),
    dict(num=13, kicker="IRAN · GULF", head="TEHRAN: F-16 DOWNED BY FRIENDLY FIRE",
         body="Iran said the US F-16 was shot down by another US fighter.",
         scene=scene_f16),
    dict(num=14, kicker="RUSSIA", head="MOSCOW SUMMONS UK, FRENCH ENVOYS",
         body="Russia summoned the UK and French envoys over a fake transcript.",
         scene=scene_moscow),
    dict(num=15, kicker="UNITED STATES", head="STORM THREATENS TORNADOES, SNOW",
         body="Weekend storm brings tornadoes to the Plains, snow to Rockies.",
         scene=scene_storm),
    dict(num=16, kicker="UNITED STATES · TECH", head="DOORDASH HIT BY AI-ASSISTED BREACH",
         body="DoorDash disclosed a breach carried out with AI help, as AI security scares "
              "mount.",
         scene=scene_doordash),
]

TIMELINE = [
    ("03:59", "Tianwen-2 samples asteroid Kamo\u2019oalewa"),
    ("08:00", "Gambia polls open; 1.1m voters cast marbles in drums"),
    ("~10:00", "India-flagged tanker hit off Fujairah; 33 crew safe"),
    ("~12:00", "MI6 chief warns of \u201cpotentially catastrophic\u201d AI risks, Doha"),
    ("17:00", "Gambia polls close after nine hours of voting"),
    ("~17:30", "Stones thrown at Machado convoy in Portuguesa"),
    ("19:00", "Fort Hood execution due, 1pm CT \u2014 first since 1961"),
    ("EVENING", "Saudi coalition announces \u201cdecisive military response\u201d"),
]

ALSO_ON = [
    "Alibaba open-sources Qwen4-35B, a 1m-token-context model",
    "Google makes MedGemma 2 generally available",
    "Anthropic fast-tracked into the Nasdaq-100",
    "MiniMax\u2019s M4 model lifts its Hong Kong shares 19%",
    "Shijiazhuang and Russian Railways open a cross-border freight route",
    "Christians in Nazareth prepare for Christmas, hope for a new government",
    "Cloudflare pulls its critical-systems deadline forward to Q1 2027",
    "NYT: US has lost 69 drones since the Iran war began",
    "Iran has struck 15+ commercial ships leaving Hormuz under US protection",
    "Trump speaks with Israeli opposition leader Gadi Eisenkot",
    "QatarEnergy: Hormuz disruption delays North Field West expansion",
    "Nuclear ban treaty review ends: elimination \u201cthe only guarantee\u201d",
]

DATE_CHECK = [
    ("US JOBS", "Employers cut 6,000 jobs in November, the Labor Dept said."),
    ("F-16 DOWN", "US fighter crashes near Hormuz; pilot rescued by a drone boat."),
    ("WALTZ NAMED", "Trump picks UN envoy Mike Waltz as press secretary, starting 1 Jan."),
    ("LAGARDE TO WEF", "World Economic Forum offers its chair to the ECB chief."),
    ("AI STOCKS SLIDE", "S&P 500 falls 1.47% as Nvidia delays its 10-Q filing."),
    ("TANKER HIT", "Panama-flagged tanker attacked off Fujairah; three crew hurt."),
    ("JOHN WAYNE FOREST", "Trump renames a California national forest for the actor."),
]


# =====================================================================
# LAYOUT
# =====================================================================

MARGIN = 12
CONTENT_W = W - 2 * MARGIN  # 1000


def draw_badge(d, x, y, num):
    """Red numbered pin badge on a card scene (top-left corner)."""
    r = 9
    circle(d, x + r + 2, y + r + 2, r, fill=RED, outline=(120, 10, 20), width=1)
    f = F(SANS_B, 10)
    t = str(num)
    d.text((x + r + 2 - f.getlength(t) / 2, y + r + 2 - 7), t, font=f, fill=WHITE)


def draw_lead(d, x, y, w, lead):
    scene_h = 98
    lead["scene"](d, x, y, w, scene_h)
    ky = y + scene_h + 4
    kf = F(SANS_B, 10)
    d.text((x, ky), lead["kicker"], font=kf, fill=RED)
    hy = ky + 14
    hf = F(SERIF_B, 19)
    lines = wrap(lead["head"], hf, w)
    assert len(lines) <= 2, f"lead headline too long: {lead['head']}"
    text_lines(d, x, hy, lines, hf, leading=21)
    by = hy + 42
    bf = F(SERIF, 11)
    blines = wrap(lead["body"], bf, w)
    assert len(blines) <= 3, f"lead body too long ({len(blines)} lines): {lead['body']}"
    text_lines(d, x, by, blines, bf, leading=13)


def draw_card(d, x, y, w, card, scene_h, kicker_size, head_size, body_size, body_lines=3):
    card["scene"](d, x, y, w, scene_h)
    draw_badge(d, x, y, card["num"])
    ky = y + scene_h + 4
    kf = F(SANS_B, kicker_size)
    d.text((x, ky), card["kicker"], font=kf, fill=RED)
    hy = ky + kicker_size + 4
    hf = F(SERIF_B, head_size)
    hlines = wrap(card["head"], hf, w)
    assert len(hlines) <= 2, f"card headline too long: {card['head']}"
    text_lines(d, x, hy, hlines, hf, leading=head_size + 2)
    by = hy + 2 * (head_size + 2)
    bf = F(SERIF, body_size)
    blines = wrap(card["body"], bf, w)
    assert len(blines) <= body_lines, (
        f"card body too long ({len(blines)} lines, max {body_lines}): {card['body']}")
    text_lines(d, x, by, blines, bf, leading=body_size + 2)


def rule(d, y, x0=MARGIN, x1=W - MARGIN, width=1):
    d.line([(x0, y), (x1, y)], fill=INK, width=width)


def compose():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    rect(d, [0, 0, W, 6], fill=RED)
    f_title = F(SERIF_B, 64)
    title = "THE WORLD TODAY"
    d.text(((W - f_title.getlength(title)) / 2, 10), title, font=f_title, fill=INK)
    f_side = F(SANS, 10)
    d.text((MARGIN, 34), "ONE DAY \u00b7 ONE PAGE", font=f_side, fill=GREY)
    rt = "THE WORLD IN FULL"
    d.text((W - MARGIN - f_side.getlength(rt), 34), rt, font=f_side, fill=GREY)
    f_date = F(SANS_B, 15)
    dt = "SATURDAY 5 DECEMBER 2026"
    d.text(((W - f_date.getlength(dt)) / 2, 76), dt, font=f_date, fill=RED)
    rule(d, 96)

    # ---- leads ----
    lead_w = 326
    lead_xs = [MARGIN, MARGIN + 337, MARGIN + 674]
    for lx, lead in zip(lead_xs, LEADS):
        draw_lead(d, lx, 100, lead_w, lead)
    rule(d, 304)

    # ---- cards row 1: 7 across ----
    r1_y, r1_scene_h = 310, 50
    r1_w = 136
    for i, card in enumerate(CARDS_ROW1):
        cx = MARGIN + i * 143
        draw_card(d, cx, r1_y, r1_w, card, r1_scene_h, 8, 11, 9, body_lines=3)

    # ---- cards row 2: 6 across ----
    r2_y, r2_scene_h = 434, 56
    r2_w = 160
    for i, card in enumerate(CARDS_ROW2):
        cx = MARGIN + i * 168
        draw_card(d, cx, r2_y, r2_w, card, r2_scene_h, 8, 12, 9, body_lines=3)
    rule(d, 560)

    # ---- map + DATE CHECK ----
    map_y0 = 586
    f_h = F(SERIF_B, 19)
    d.text((MARGIN, 564), "WHERE IT HAPPENED", font=f_h, fill=INK)
    f_sub = F(SANS, 9)
    sub = "16 stories, pinned \u00b7 navy dots are land"
    d.text((612 - f_sub.getlength(sub), 566), sub, font=f_sub, fill=GREY)
    draw_map(d, 13.5, map_y0, lambda c: 13.5 + 9.5 * c, lambda r: map_y0 + 9.0 * r)

    # DATE CHECK box (x 628-1012, y 562-758)
    bx0, bx1, by0, by1 = 628, W - MARGIN, 562, 758
    rect(d, [bx0, by0, bx1, by1], fill=(250, 244, 236), outline=RED, width=2)
    rect(d, [bx0, by0, bx1, by0 + 26], fill=RED)
    f_dc = F(SANS_B, 13)
    dct = "DATE CHECK \u2014 YESTERDAY, 4 DEC"
    d.text((bx0 + (bx1 - bx0 - f_dc.getlength(dct)) / 2, by0 + 6), dct, font=f_dc, fill=WHITE)
    f_intro = F(SERIF_I, 10)
    d.text((bx0 + 10, by0 + 32), "Not today\u2019s news \u2014 what happened the day before.",
           font=f_intro, fill=GREY)
    iy = by0 + 48
    for title, body in DATE_CHECK:
        f_t = F(SANS_B, 10)
        d.text((bx0 + 10, iy), title, font=f_t, fill=INK)
        f_b = F(SERIF, 9)
        d.text((bx0 + 10, iy + 11), body, font=f_b, fill=INK)
        iy += 21
    rule(d, 760)

    # ---- timeline + ALSO ON ----
    f_sec = F(SERIF_B, 15)
    d.text((MARGIN, 766), "THE DAY IN UTC \u2014 SATURDAY 5 DECEMBER", font=f_sec, fill=INK)
    d.text((516, 766), "ALSO ON", font=f_sec, fill=INK)
    rule(d, 786)
    ty = 792
    for t, text in TIMELINE:
        f_t = F(SANS_B, 10)
        d.text((MARGIN, ty), t, font=f_t, fill=RED)
        f_x = F(SERIF, 10)
        d.text((MARGIN + 64, ty), text, font=f_x, fill=INK)
        ty += 26
    ay = 792
    for item in ALSO_ON:
        rect(d, [516, ay + 4, 522, ay + 10], fill=RED)
        f_a = F(SERIF, 10)
        d.text((528, ay), item, font=f_a, fill=INK)
        ay += 17.5
    # footer
    f_f = F(SANS, 8)
    d.text((MARGIN, 1006),
           "All times UTC. Sources: Reuters, AP, AFP, Al Jazeera, CNSA, BLS, UKMTO, SpaceNews.",
           font=f_f, fill=GREY)

    return img


def main():
    img = compose()
    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
