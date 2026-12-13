# -*- coding: utf-8 -*-
"""Quillmoor Cases - A1 inomhusmiljoer. Gemensamt ritbibliotek (Pillow).

Tanken: vagg och golv ritas i neutrala toner ur fargramper och ljussatts sedan
i band (relight) sa att varmt ljus moter kalla bla skuggor. Mobler ritas
efterat med ett valt ljussteg (with lit(n)).
"""
import math
import os
from contextlib import contextmanager
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SCENES = os.path.join(ROOT, 'assets', 'scenes')
PREVIEW = os.path.join(ROOT, 'assets', '_preview')


def hx(s):
    s = s.lstrip('#')
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


OUTL = hx('1b1a2e')
INK = hx('12111f')
NIGHT1 = hx('262544')
NIGHT2 = hx('343a5e')
FOG1 = hx('4b5d67')
FOG2 = hx('64798a')
FOG3 = hx('8a9ba6')
FOG4 = hx('b4c0c4')
FOG5 = hx('d8dedb')
F_CORE = hx('fff3c4')
F_LIGHT = hx('ffd98a')
F_GOLD = hx('f2b134')
F_ORANGE = hx('e8853a')
F_RED = hx('e06a4f')
F_DEEP = hx('b8433a')
F_EMBER = hx('7d2a35')


class G:
    shift = 0.0


@contextmanager
def lit(n):
    old = G.shift
    G.shift = old + n
    try:
        yield
    finally:
        G.shift = old


class Ramp:
    """Fargramp mork->ljus. Mellantoner laggs in automatiskt (halva steg)."""

    def __init__(self, cols, base, lo=1, hi=None):
        coarse = [hx(c) for c in cols]
        fine = []
        for i, c in enumerate(coarse):
            fine.append(c)
            if i < len(coarse) - 1:
                n = coarse[i + 1]
                fine.append(tuple((a + b) // 2 for a, b in zip(c, n)))
        self.c = fine
        self.base = base * 2
        self.lo = lo * 2
        self.hi = (hi * 2) if hi is not None else len(fine) - 1

    def __call__(self, i=0.0, fixed=False):
        k = int(round(self.base + (i + (0 if fixed else G.shift)) * 2))
        k = max(0, min(len(self.c) - 1, k))
        return self.c[k]


WOOD = Ramp(['12111f', '1b1a2e', '2b1b24', '3a2018', '55301f', '7a4a2c', 'a36b3f', 'c9925a', 'ecc07c'], 4)
PLAS = Ramp(['1b1a2e', '262544', '343a5e', '4b5d67', '6c6a68', '8c7654', 'b59f78', 'd4c19a', 'e9dcc0'], 5)
STONE = Ramp(['12111f', '1b1a2e', '262544', '343a5e', '4b5d67', '64798a', '8a9ba6', 'b4c0c4', 'd8dedb'], 4)
BRICK = Ramp(['12111f', '1b1a2e', '2b1b2e', '452f5e', '7d2a35', 'b8433a', 'e06a4f', 'f29b8a'], 4)
IRON = Ramp(['12111f', '1b1a2e', '262544', '343a5e', '4b5d67', '64798a', '8a9ba6', 'b4c0c4'], 3)
GOLD = Ramp(['3a2018', '5e3a14', '8f5a16', 'c9861f', 'f2b134', 'ffd98a', 'fff3c4'], 3)
PARCH = Ramp(['3a2018', '5e4c38', '8c7654', 'b59f78', 'd4c19a', 'e9dcc0', 'fbf7ee'], 4)
TEAL = Ramp(['12111f', '1b1a2e', '17363c', '1d524f', '2a7a72', '3fa796', '8fe0c8'], 3)
GREEN = Ramp(['12111f', '1b1a2e', '1d3a34', '2f6b3e', '5c9c4a', '9ccf7a'], 3)
RED = Ramp(['12111f', '1b1a2e', '452f5e', '7d2a35', 'b8433a', 'e06a4f', 'f29b8a'], 3)
BLUE = Ramp(['12111f', '1b1a2e', '262544', '27407a', '3a5f9e', '5a8fc7', '9cc7e8'], 3)
PURP = Ramp(['12111f', '1b1a2e', '2c2348', '452f5e', '6b4f8f', 'a384c4', 'cdb6e0'], 3)
WHITE = Ramp(['262544', '343a5e', '64798a', '8a9ba6', 'b4c0c4', 'e6e0d4', 'fbf7ee'], 4)
COPPER = Ramp(['2b1b24', '55301f', '8a4a30', 'b8653f', 'e08a5a', 'f4cfa8'], 3)
TERRA = Ramp(['12111f', '1b1a2e', '2b1b24', '4a2a26', '7a3f2e', 'a8553a', 'c97a55', 'e8a57c'], 4)
ALL_RAMPS = [TERRA, WOOD, PLAS, STONE, BRICK, IRON, GOLD, PARCH, TEAL, GREEN, RED, BLUE, PURP, WHITE, COPPER]


class Canvas:
    def __init__(self, w, h, bg=OUTL):
        self.im = Image.new('RGB', (w, h), bg)
        self.px = self.im.load()
        self.d = ImageDraw.Draw(self.im)
        self.w = w
        self.h = h

    def copy(self):
        c = Canvas.__new__(Canvas)
        c.im = self.im.copy()
        c.px = c.im.load()
        c.d = ImageDraw.Draw(c.im)
        c.w = self.w
        c.h = self.h
        return c

    def p(self, x, y, col):
        x = int(x); y = int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[x, y] = col

    def get(self, x, y):
        x = max(0, min(self.w - 1, int(x))); y = max(0, min(self.h - 1, int(y)))
        return self.px[x, y]

    def rect(self, x, y, w, h, col):
        if w <= 0 or h <= 0:
            return
        self.d.rectangle([x, y, x + w - 1, y + h - 1], fill=col)

    def hl(self, x, y, w, col):
        self.rect(x, y, w, 1, col)

    def vl(self, x, y, h, col):
        self.rect(x, y, 1, h, col)

    def frame(self, x, y, w, h, col):
        self.hl(x, y, w, col); self.hl(x, y + h - 1, w, col)
        self.vl(x, y, h, col); self.vl(x + w - 1, y, h, col)

    def box(self, x, y, w, h, fill, out=OUTL):
        self.rect(x, y, w, h, fill)
        self.frame(x, y, w, h, out)

    def line(self, x0, y0, x1, y1, col):
        self.d.line([x0, y0, x1, y1], fill=col)

    def ell(self, cx, cy, rx, ry, col, out=None):
        self.d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col, outline=out)

    def poly(self, pts, col, out=None):
        self.d.polygon(pts, fill=col, outline=out)

    def art(self, x, y, rows, pal):
        """Rita liten handritad bild. rows = strangar, pal = tecken -> farg. '.' = tom."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.' and ch != ' ':
                    self.p(x + i, y + j, pal[ch])

    def crop(self, x, y, w, h):
        return self.im.crop((x, y, x + w, y + h))


# ---------------------------------------------------------------- ljus

def _lut(ramps):
    lut = {}
    for r in ramps:
        for i, col in enumerate(r.c):
            if col not in lut:
                lut[col] = (r, i)
    return lut


def relight(c, rect, ramps, lights, amb=0.0, lo=-99, hi=99, band=0.12):
    """Ljussatt en yta i band. lights = [(x, y, radie, styrka, yskala)].
    Styrka i hela rampsteg. Bandens kant rastreras i tva steg (25 % / 50 %)."""
    lut = _lut(ramps)
    x0, y0, x1, y1 = rect
    for y in range(max(0, y0), min(c.h, y1)):
        for x in range(max(0, x0), min(c.w, x1)):
            col = c.px[x, y]
            e = lut.get(col)
            if e is None:
                continue
            r, i = e
            if i <= r.lo:
                continue
            v = amb
            for (lx, ly, rad, pw, ys) in lights:
                d = math.hypot(x - lx, (y - ly) / ys) / rad
                if d < 1:
                    v += pw * (1 - d)
            v = max(lo, min(hi, v))
            f = math.floor(v)
            fr = v - f
            if fr >= 1.0 - band:
                if (x + y) % 2 == 0:
                    f += 1
            k = i + int(f) * 2
            k = max(r.lo + 1, min(r.hi, k))
            c.px[x, y] = r.c[k]


def tint(c, pts, ramps, delta):
    """Flytta fargen delta rampsteg for givna punkter (skuggor / ljusflackar)."""
    lut = _lut(ramps)
    for (x, y) in pts:
        if 0 <= x < c.w and 0 <= y < c.h:
            e = lut.get(c.px[x, y])
            if e is None:
                continue
            r, i = e
            if i <= r.lo:
                continue
            k = max(r.lo + 1, min(r.hi, i + int(round(delta * 2))))
            c.px[x, y] = r.c[k]


def ell_pts(cx, cy, rx, ry, dither=False):
    pts = []
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            d = ((x - cx) / float(rx)) ** 2 + ((y - cy) / float(ry)) ** 2
            if d <= 0.7 or (d <= 1.0 and (not dither or (x + y) % 2 == 0)):
                pts.append((x, y))
    return pts


def rect_pts(x, y, w, h):
    return [(i, j) for j in range(y, y + h) for i in range(x, x + w)]


def shadow(c, cx, cy, rx, ry, ramps, delta=-1):
    tint(c, ell_pts(cx, cy, rx, ry, dither=True), ramps, delta)


# ---------------------------------------------------------------- ytor

def floor_planks(c, y0, y1, ramp=WOOD, tone=0.5, rows=(4, 5, 6, 7, 8, 8), x0=0, x1=None):
    x1 = c.w if x1 is None else x1
    y = y0
    for ri, rh in enumerate(rows):
        if y >= y1:
            break
        rh = min(rh, y1 - y)
        period = 34 + ri * 9
        off = (ri * 23 + 7) % period
        x = x0 - off
        bi = 0
        while x < x1:
            t = tone
            if (bi + ri) % 3 == 0:
                t += 0.5
            if (bi * 2 + ri) % 5 == 0:
                t -= 0.5
            xa = max(x0, x); xb = min(x1, x + period)
            c.rect(xa, y, xb - xa, rh, ramp(t))
            c.hl(xa, y, xb - xa, ramp(t - 1.5))
            if rh >= 5:
                c.hl(xa, y + 1, xb - xa, ramp(t + 0.5))
            if x >= x0:
                c.vl(x, y, rh, ramp(t - 1.5))
                if rh >= 6:
                    c.p(x + 2, y + 2, ramp(t - 1))
            if rh >= 6:
                gx = x + 6 + (bi * 7) % 9
                gy = y + rh // 2 + (bi % 2)
                gl = period // 2
                for k in range(gl):
                    if x0 <= gx + k < x1:
                        c.p(gx + k, gy + (1 if k > gl * 2 // 3 else 0), ramp(t - 0.5))
            if rh >= 8 and (bi + ri) % 4 == 1:
                kx = x + period - 12
                if x0 <= kx and kx + 3 < x1:
                    c.hl(kx, y + rh - 4, 3, ramp(t - 1)); c.p(kx + 1, y + rh - 3, ramp(t - 1))
            x += period
            bi += 1
        y += rh


def floor_tiles(c, y0, y1, ra, rb, rows=(4, 5, 6, 7, 8, 8), ta=0, tb=0, grout=None):
    """Rutgolv i perspektiv: raderna blir hogre och rutorna bredare framat."""
    y = y0
    cx = c.w // 2
    for ri, rh in enumerate(rows):
        if y >= y1:
            break
        rh = min(rh, y1 - y)
        tw = 14 + ri * 4
        n = c.w // tw + 3
        for k in range(-n, n):
            x = cx + k * tw - tw // 2
            a = (k + ri) % 2 == 0
            r, t = (ra, ta) if a else (rb, tb)
            c.rect(x, y, tw, rh, r(t))
            c.hl(x, y, tw, r(t + 0.5))
            c.vl(x, y, rh, r(t + 0.5))
            c.hl(x, y + rh - 1, tw, r(t - 0.5))
            if grout is not None:
                c.vl(x + tw - 1, y, rh, grout)
        if grout is not None:
            c.hl(0, y + rh - 1, c.w, grout)
        y += rh


def floor_checker(c, y0, y1, ra, rb, ta=0, tb=0, rows=(4, 5, 6, 7, 8, 8), w0=13.0, grow=0.034, cx=None):
    """Rutgolv i riktigt perspektiv: fogarna stralar mot en flyktpunkt, raderna blir hogre framat."""
    cx = c.w / 2.0 if cx is None else cx
    y = y0
    for ri, rh in enumerate(rows):
        if y >= y1:
            break
        rh = min(rh, y1 - y)
        for j in range(rh):
            yy = y + j
            sc = w0 * (1 + grow * (yy - y0))
            for x in range(c.w):
                u = (x - cx) / sc
                col = int(math.floor(u))
                a = (col + ri) % 2 == 0
                r, t = (ra, ta) if a else (rb, tb)
                fr = u - col
                tt = t
                if j == 0:
                    tt = t + 0.5
                elif j == rh - 1:
                    tt = t - 0.5
                if fr * sc < 1.0:
                    tt = t - 1 if not a else t + 0.5
                c.p(x, yy, r(tt))
        y += rh


def floor_flags(c, y0, y1, ramp=STONE, tone=0, rows=(5, 6, 7, 9, 11), x0=0, x1=None):
    """Stenhallar: breda, lagda i forband, rundade horn."""
    x1 = c.w if x1 is None else x1
    y = y0
    wl = [26, 34, 22, 30, 38, 24, 32]
    for ri, rh in enumerate(rows):
        if y >= y1:
            break
        rh = min(rh, y1 - y)
        x = x0 - (ri * 13) % 20
        bi = ri * 2
        while x < x1:
            w = wl[bi % len(wl)] + ri * 3
            t = tone + [0, 0.5, 0, -0.5, 0, 0.5, -0.5][(bi + ri) % 7]
            c.rect(x, y, w, rh, ramp(t))
            c.hl(x, y, w, ramp(tone - 1.5)); c.vl(x, y, rh, ramp(tone - 1.5))
            c.hl(x + 1, y + 1, w - 2, ramp(t + 0.5))
            c.p(x + 1, y + 1, ramp(tone - 1.5)); c.p(x + w - 1, y + 1, ramp(tone - 1.5))
            if rh >= 7 and bi % 3 == 0:
                # spricka
                c.line(x + w // 3, y + 2, x + w // 3 + 3, y + rh - 2, ramp(t - 0.5))
            x += w
            bi += 1
        y += rh


def stones(c, x0, y0, w, h, ramp=STONE, tone=0, courses=(7, 6, 8, 6, 7, 8), widths=(11, 8, 13, 9, 10, 7, 12), mortar=-2):
    """Murade stenar i skift, var och en med ljus kant uppe/vanster och skugga nere/hoger."""
    c.rect(x0, y0, w, h, ramp(tone + mortar))
    y = y0
    ci = 0
    tones = [0, 0.5, 0, -0.5, 0, 0, 0.5, -0.5, 0]
    while y < y0 + h:
        ch = courses[ci % len(courses)]
        ch = min(ch, y0 + h - y)
        x = x0 - (ci * 5) % 7
        bi = ci * 3
        while x < x0 + w:
            bw = widths[bi % len(widths)]
            xa = max(x0, x); xb = min(x0 + w, x + bw)
            if xb - xa >= 2 and ch >= 3:
                t = tone + tones[(bi + ci) % len(tones)]
                c.rect(xa, y, xb - xa - 1, ch - 1, ramp(t))
                c.hl(xa, y, xb - xa - 1, ramp(t + 0.5))
                c.vl(xa, y, ch - 1, ramp(t + 0.5))
                c.hl(xa + 1, y + ch - 2, xb - xa - 2, ramp(t - 0.5))
                c.vl(xb - 2, y + 1, ch - 2, ramp(t - 0.5))
                # rundade horn
                c.p(xa, y, ramp(tone + mortar)); c.p(xb - 2, y + ch - 2, ramp(tone + mortar))
            x += bw
            bi += 1
        y += ch
        ci += 1


def bricks(c, x0, y0, w, h, ramp=BRICK, tone=0, bh=4, bw=9, mortar=-1.5):
    c.rect(x0, y0, w, h, ramp(tone + mortar))
    row = 0
    y = y0
    tones = [0, 0, 0.5, 0, -0.5, 0, 0, -0.5, 0.5]
    while y < y0 + h:
        x = x0 - (bw // 2 if row % 2 else 0)
        bi = row * 4
        while x < x0 + w:
            xa = max(x0, x); xb = min(x0 + w, x + bw)
            hh = min(bh, y0 + h - y)
            if xb - xa >= 2 and hh >= 2:
                t = tone + tones[(bi + row) % len(tones)]
                c.rect(xa, y, xb - xa - 1, hh - 1, ramp(t))
                c.hl(xa, y, xb - xa - 1, ramp(t + 0.5))
            x += bw
            bi += 1
        y += bh
        row += 1


def beam_h(c, x, y, w, h, ramp=WOOD, tone=-1):
    """Liggande bjalke med adring."""
    c.rect(x, y, w, h, ramp(tone))
    c.hl(x, y, w, ramp(tone + 0.5))
    c.hl(x, y + h - 1, w, ramp(tone - 1))
    if h >= 5:
        for k in range(0, w, 37):
            gl = 19 + (k // 37 % 3) * 5
            c.hl(x + k + 4, y + h // 2 - 1, min(gl, max(0, w - k - 4)), ramp(tone - 0.5))
            c.hl(x + k + 4 + gl // 2, y + h // 2 + 1, min(gl // 2, max(0, w - k - 4 - gl // 2)), ramp(tone + 0.5))


def beam_v(c, x, y, w, h, ramp=WOOD, tone=-1):
    c.rect(x, y, w, h, ramp(tone))
    c.vl(x, y, h, ramp(tone + 0.5))
    c.vl(x + w - 1, y, h, ramp(tone - 1))
    if w >= 4:
        for k in range(6, h - 8, 23):
            c.vl(x + w // 2, y + k, 11, ramp(tone - 0.5))


def wainscot(c, x0, x1, y0, y1, ramp=WOOD, tone=-0.5, board=8, rail=3):
    """Brostpanel: staende brador med list overst och sockel nederst."""
    c.rect(x0, y0, x1 - x0, y1 - y0, ramp(tone))
    x = x0
    i = 0
    while x < x1:
        t = tone + (0.5 if i % 3 == 1 else 0)
        c.rect(x, y0 + rail, board, y1 - y0 - rail, ramp(t))
        c.vl(x, y0 + rail, y1 - y0 - rail, ramp(t + 0.5))
        c.vl(x + board - 1, y0 + rail, y1 - y0 - rail, ramp(t - 1))
        if i % 2 == 0:
            c.vl(x + board // 2, y0 + rail + 5, 9, ramp(t - 0.5))
        else:
            c.vl(x + board // 2 - 1, y0 + rail + 11, 7, ramp(t - 0.5))
        x += board
        i += 1
    # list
    c.rect(x0, y0, x1 - x0, rail, ramp(tone + 0.5))
    c.hl(x0, y0, x1 - x0, ramp(tone + 1.5))
    c.hl(x0, y0 + rail, x1 - x0, ramp(tone - 1.5))
    # sockel
    c.rect(x0, y1 - 3, x1 - x0, 3, ramp(tone - 0.5))
    c.hl(x0, y1 - 3, x1 - x0, ramp(tone + 0.5))
    c.hl(x0, y1 - 1, x1 - x0, ramp(tone - 1.5))


# ---------------------------------------------------------------- fonster

def night_sky(c, x, y, w, h, fog_from=0.62, moon=None, stars=(), masts=(), beacon=None, sea=None):
    """Nattvy i ett fonster: himmel i band, dimma nertill, mane, master, fyr."""
    c.rect(x, y, w, h, NIGHT1)
    h1 = int(h * 0.38)
    c.rect(x, y + h1, w, h - h1, NIGHT2)
    for i in range(x, x + w):
        if (i + y + h1) % 2 == 0:
            c.p(i, y + h1 - 1, NIGHT2)
    for (sx, sy) in stars:
        c.p(x + sx, y + sy, hx('9cc7e8'))
    if moon:
        mx, my, mr = moon
        c.ell(x + mx, y + my, mr, mr, FOG5)
        c.ell(x + mx + 1, y + my + 1, mr - 2, mr - 2, FOG4)
        c.ell(x + mx - 1, y + my - 1, mr - 2, mr - 2, FOG5)
        c.p(x + mx + 1, y + my + 1, FOG4); c.p(x + mx - 2, y + my, FOG4)
        # molnslinga framfor manen
        c.hl(x + mx - mr - 3, y + my + mr - 2, mr * 2 + 5, NIGHT2)
        c.hl(x + mx - mr + 1, y + my + mr - 3, mr + 2, NIGHT2)
    hf = int(h * fog_from)
    if sea is not None:
        c.rect(x, y + sea, w, h - sea, hx('27407a'))
        for k in range(0, w, 7):
            c.hl(x + k + (sea % 3), y + sea + 2, 3, hx('3a5f9e'))
            c.hl(x + k + 3, y + sea + 5, 4, hx('3a5f9e'))
    for (mx, mtop, mbot, yards) in masts:
        c.vl(x + mx, y + mtop, mbot - mtop, OUTL)
        for (yy, half) in yards:
            c.hl(x + mx - half, y + yy, half * 2 + 1, OUTL)
            c.p(x + mx - half, y + yy + 1, OUTL); c.p(x + mx + half, y + yy + 1, OUTL)
        c.line(x + mx, y + mtop + 1, x + mx + 5, y + mbot - 1, OUTL)
    if beacon:
        bx, by = beacon
        c.rect(x + bx, y + by, 2, h - by, OUTL)
        c.rect(x + bx, y + by - 2, 2, 2, F_GOLD)
        c.p(x + bx - 1, y + by - 1, F_LIGHT); c.p(x + bx + 2, y + by - 1, F_LIGHT)
    # dimma
    if sea is None:
        c.rect(x, y + hf, w, h - hf, FOG1)
        for i in range(x, x + w):
            if (i + y + hf) % 2 == 0:
                c.p(i, y + hf - 1, FOG1)
        # dimslingor, formade
        c.hl(x + 2, y + hf + 2, w // 3, FOG2)
        c.hl(x + 4, y + hf + 3, w // 4, FOG2)
        c.hl(x + w // 2, y + hf + 5, w // 3, FOG2)
        c.hl(x + w // 2 + 3, y + hf + 4, w // 5, FOG2)
        # master skymtar i dimman
        for (mx, mtop, mbot, yards) in masts:
            if mbot > hf:
                c.vl(x + mx, y + hf, mbot - hf, NIGHT2)


def glass_glint(c, x, y, n=3):
    for k in range(n):
        c.p(x + n - 1 - k, y + k, hx('5a8fc7'))


def window_frame(c, x, y, w, h, cols=3, rows=2, ramp=WOOD, tone=-1, sill=True, lead=False):
    """Ram runt glaset (x,y,w,h = yttermatt). Glaset ska redan vara ritat."""
    fr = ramp(tone)
    hi = ramp(tone + 1)
    lo = ramp(tone - 1)
    for k in range(2):
        c.frame(x + k, y + k, w - 2 * k, h - 2 * k, fr)
    c.hl(x, y, w, hi); c.vl(x, y, h, hi)
    c.hl(x + 2, y + h - 2, w - 4, hi)
    c.vl(x + w - 1, y, h, lo); c.hl(x, y + h - 1, w, lo)
    c.hl(x + 2, y + 2, w - 4, lo); c.vl(x + 2, y + 2, h - 4, lo)
    gw = w - 4; gh = h - 4
    mc = OUTL if lead else fr
    for i in range(1, cols):
        xx = x + 2 + gw * i // cols
        c.vl(xx, y + 2, gh, mc)
    for j in range(1, rows):
        yy = y + 2 + gh * j // rows
        c.hl(x + 2, yy, gw, mc)
    if sill:
        c.rect(x - 2, y + h, w + 4, 2, ramp(tone + 1))
        c.hl(x - 2, y + h, w + 4, ramp(tone + 2))
        c.hl(x - 1, y + h + 2, w + 2, ramp(tone - 1.5))


def curtain(c, x, y, w, h, ramp=RED, tone=0, side='l', tie=None):
    """Draperi med veck. side = vilken sida det hanger pa (styr hur det smalnar)."""
    for j in range(h):
        if tie is not None and j > tie:
            ww = max(3, w - 2 - (j - tie) // 9)
        elif tie is not None:
            ww = w - (2 * j // max(1, tie)) if j > tie - 3 else w
        else:
            ww = w
        xx = x if side == 'l' else x + w - ww
        for i in range(ww):
            f = (i + (0 if side == 'l' else 1)) % 4
            t = tone + (0.5 if f == 0 else (-1 if f == 3 else (0 if f == 1 else -0.5)))
            c.p(xx + i, y + j, ramp(t))
    if tie is not None:
        ww = w - 2
        xx = x if side == 'l' else x + 2
        c.hl(xx, y + tie, ww, GOLD(0)); c.hl(xx, y + tie + 1, ww, GOLD(-1))
    # fall nertill
    for i in range(0, w, 2):
        pass


# ---------------------------------------------------------------- rekvisita

def barrel(c, x, yb, w=18, h=24, ramp=WOOD, tone=0.5, lid=True):
    """Staende tunna. x = vansterkant, yb = underkant (exklusive)."""
    y0 = yb - h
    cx2 = 2 * x + w - 1
    for j in range(h):
        t = j / float(h - 1)
        bulge = 1 - (2 * t - 1) ** 2
        inset = int(round((1 - bulge) * 2.2))
        xa = x + inset; xb = x + w - 1 - inset
        ww = xb - xa + 1
        for i in range(ww):
            u = i / float(ww - 1)
            if u < 0.12:
                tt = tone + 0.5
            elif u < 0.4:
                tt = tone + 1
            elif u < 0.7:
                tt = tone
            else:
                tt = tone - 1
            c.p(xa + i, y0 + j, ramp(tt))
        # stavfogar
        for s in range(1, 5):
            sx = xa + int(round(ww * s / 5.0))
            c.p(sx, y0 + j, ramp(tone - 1 if s < 3 else tone - 1.5))
        c.p(xa, y0 + j, OUTL); c.p(xb, y0 + j, OUTL)
    # band
    for hy in (2, 3, h // 2 - 1, h - 5, h - 4):
        t = hy / float(h - 1)
        inset = int(round((1 - (1 - (2 * t - 1) ** 2)) * 2.2))
        xa = x + inset; xb = x + w - 1 - inset
        c.hl(xa + 1, y0 + hy, xb - xa - 1, IRON(0))
        c.hl(xa + 2, y0 + hy, 4, IRON(1.5))
        c.p(xb - 2, y0 + hy, IRON(-1))
    c.hl(x + 3, yb - 1, w - 6, OUTL)
    if lid:
        c.hl(x + 3, y0 - 1, w - 6, OUTL)
        c.hl(x + 2, y0, w - 4, ramp(tone + 1.5))
        c.hl(x + 3, y0 + 1, w - 6, ramp(tone + 0.5))
        c.p(x + 2, y0, OUTL); c.p(x + w - 3, y0, OUTL)
        c.hl(x + 5, y0, w - 12, ramp(tone + 2))


def crate(c, x, yb, w=22, h=18, ramp=WOOD, tone=0.5, brace=True, lidtop=True):
    """Tralada med brador, hornlister och snedstag."""
    y0 = yb - h
    c.rect(x, y0, w, h, ramp(tone))
    n = max(2, h // 5)
    for k in range(n):
        yy = y0 + h * k // n
        t = tone + (0.5 if k % 2 == 0 else 0)
        c.rect(x, yy, w, h * (k + 1) // n - h * k // n, ramp(t))
        c.hl(x, yy, w, ramp(t + 0.5))
        c.hl(x, y0 + h * (k + 1) // n - 1, w, ramp(tone - 1))
    if brace:
        for k in range(w - 6):
            yy = y0 + 2 + (h - 5) * k // max(1, w - 7)
            c.p(x + 3 + k, yy, ramp(tone + 1)); c.p(x + 3 + k, yy + 1, ramp(tone - 0.5))
    # hornlister
    c.rect(x, y0, 3, h, ramp(tone + 1)); c.vl(x + 2, y0, h, ramp(tone - 0.5))
    c.rect(x + w - 3, y0, 3, h, ramp(tone)); c.vl(x + w - 3, y0, h, ramp(tone - 1))
    c.frame(x, y0, w, h, OUTL)
    for (nx, ny) in ((x + 1, y0 + 2), (x + 1, yb - 3), (x + w - 2, y0 + 2), (x + w - 2, yb - 3)):
        c.p(nx, ny, IRON(1))
    if lidtop:
        c.hl(x + 1, y0, w - 2, ramp(tone + 2))


def sack(c, x, yb, w=16, h=18, ramp=PARCH, tone=-0.5, tied=True):
    """Sack med hopsnord topp (krus ovanfor snoret), runda axlar och veck."""
    y0 = yb - h
    half = w / 2.0
    cx = x + half - 0.5
    ty = None
    for j in range(h):
        t = j / float(h - 1)
        if t < 0.09:
            hw = half * 0.42
        elif t < 0.15:
            hw = half * 0.26
            ty = j
        elif t < 0.36:
            u = (t - 0.15) / 0.21
            hw = half * (0.3 + 0.7 * math.sin(u * math.pi / 2))
        elif t > 0.94:
            hw = half - 1
        else:
            hw = half
        xa = int(round(cx - hw + 0.5)); xb = int(round(cx + hw - 0.5))
        for i in range(xa, xb + 1):
            u = (i - xa) / float(max(1, xb - xa))
            tt = tone + (1 if u < 0.28 else (0 if u < 0.68 else -1))
            c.p(i, y0 + j, ramp(tt))
        c.p(xa, y0 + j, OUTL); c.p(xb, y0 + j, OUTL)
    c.hl(x + 2, yb - 1, w - 4, OUTL)
    c.hl(int(cx - half * 0.42 + 1), y0 - 1, int(half * 0.84), OUTL)
    if tied and ty is not None:
        c.hl(int(round(cx - half * 0.26 + 0.5)), y0 + ty, int(round(half * 0.52)) , WOOD(1))
    # veck fran snoret
    c.vl(int(cx) + 2, y0 + int(h * 0.3), int(h * 0.3), ramp(tone - 0.5))
    c.vl(int(cx) - 2, y0 + int(h * 0.26), int(h * 0.18), ramp(tone + 1.5))
    c.vl(x + w - 4, y0 + int(h * 0.6), int(h * 0.25), ramp(tone - 1.5))


def candle(c, x, yb, h=7, holder=True, lit_=True, frame=0):
    """Ljus i massingsstake. x = ljusets mitt, yb = underkant."""
    if holder:
        c.hl(x - 3, yb - 1, 7, GOLD(0)); c.hl(x - 2, yb - 2, 5, GOLD(1)); c.p(x - 3, yb - 1, GOLD(-1))
        c.p(x + 3, yb - 1, GOLD(-1.5)); c.p(x - 2, yb - 2, GOLD(2))
        yb -= 2
    c.rect(x - 1, yb - h, 3, h, PARCH(1, True))
    c.vl(x - 1, yb - h, h, PARCH(2, True)); c.vl(x + 1, yb - h, h, PARCH(0, True))
    c.p(x + 1, yb - h + 1, PARCH(1.5, True)); c.p(x + 1, yb - h + 2, PARCH(1.5, True))
    c.p(x, yb - h - 1, OUTL)
    if lit_:
        candle_flame(c, x, yb - h - 1, frame)


CANDLE_FRAMES = [
    [".o.", ".o.", "oyo", "oco", "ycy", ".y."],
    ["...", ".o.", "oyo", "oco", "ycy", ".y."],
    ["o..", ".o.", ".yo", "oco", "ycy", ".y."],
    ["..o", ".o.", "oy.", "oco", "ycy", ".y."],
]


def candle_flame(c, x, yb, frame=0, big=False):
    rows = CANDLE_FRAMES[frame % 4]
    pal = {'o': F_GOLD, 'y': F_LIGHT, 'c': F_CORE}
    c.art(x - 1, yb - len(rows), rows, pal)


def flame(c, cx, base_y, w, h, t, n, tongues=None, layers=None):
    """Eld: flera tungor i lager (rott ytterst, vitgult innerst). t = ruta, n = antal rutor."""
    ph = 2 * math.pi * t / float(n)
    if tongues is None:
        tongues = [(-0.55, 0.55, 0.3), (0.0, 1.0, 1.9), (0.5, 0.68, 3.4), (-0.2, 0.8, 4.6), (0.25, 0.5, 5.5)]
    if layers is None:
        layers = [(F_DEEP, 1.0), (F_RED, 0.86), (F_ORANGE, 0.72), (F_GOLD, 0.58), (F_LIGHT, 0.4), (F_CORE, 0.22)]
    for (col, sc) in layers:
        for (xo, hr, p) in tongues:
            hh = h * hr * sc * (0.86 + 0.14 * math.sin(ph + p))
            ww = w * 0.2 * (0.55 + 0.45 * sc) * sc ** 0.5
            n_rows = int(round(hh))
            for dy in range(n_rows):
                tt = dy / float(max(1, n_rows))
                half = ww * (1 - tt) ** 0.75 * (1 + 0.18 * math.sin(tt * 5 + ph * 2 + p))
                xc = cx + xo * w / 2.0 * (1 - 0.25 * tt) + math.sin(tt * 3.2 + ph + p) * 1.5 * tt * (w / 18.0)
                xa = int(round(xc - half)); xb = int(round(xc + half))
                if xb >= xa:
                    c.hl(xa, base_y - dy, xb - xa + 1, col)


def sparks(c, cx, base_y, w, h, t, n, pts=None):
    """Nagra fa gnistor som stiger i fasta banor."""
    if pts is None:
        pts = [(-0.3, 0.0), (0.35, 0.33), (0.05, 0.66)]
    for (xo, p) in pts:
        u = ((t / float(n)) + p) % 1.0
        y = base_y - int(h * (0.6 + 0.5 * u))
        x = cx + int(round(xo * w + math.sin(u * 6.28) * 2))
        c.p(x, y, F_LIGHT if u < 0.5 else F_GOLD)


def lantern(c, x, y, chain=6, frame=0, lit_=True):
    """Hanglykta i jarn med varmt glas. x = mitt, y = ovankant pa kedjan."""
    for k in range(chain):
        c.p(x, y + k, IRON(1) if k % 2 == 0 else IRON(-1))
    y += chain
    c.hl(x - 2, y, 5, IRON(0)); c.hl(x - 3, y + 1, 7, IRON(-1)); c.p(x - 2, y, IRON(1.5))
    # glas
    c.rect(x - 3, y + 2, 7, 8, F_GOLD)
    c.rect(x - 2, y + 3, 5, 6, F_LIGHT)
    c.rect(x - 1, y + 5, 3, 3, F_CORE)
    if frame % 2 == 1:
        c.p(x, y + 4, F_CORE); c.p(x - 1, y + 8, F_LIGHT)
    c.vl(x - 3, y + 2, 8, IRON(-1)); c.vl(x + 3, y + 2, 8, IRON(-1)); c.vl(x, y + 2, 2, IRON(-1))
    c.hl(x - 3, y + 10, 7, IRON(-1)); c.hl(x - 2, y + 11, 5, IRON(0)); c.p(x, y + 12, IRON(-1))


def remap(c, pts, src, dst, delta=0):
    """Byt material-ramp for givna punkter (t.ex. manljus pa tragolv: WOOD -> STONE)."""
    lut = {col: i for i, col in enumerate(src.c)}
    for (x, y) in pts:
        if 0 <= x < c.w and 0 <= y < c.h:
            i = lut.get(c.px[x, y])
            if i is None:
                continue
            k = max(dst.lo + 1, min(len(dst.c) - 1, i + int(round(delta * 2))))
            c.px[x, y] = dst.c[k]


def bookshelf(c, x, y, w, h, shelf_ys, seed=0, gaps=None, tone=0, hmax=11):
    """Bokhylla: stomme, krona, hyllplan och bocker. shelf_ys = hyllplanens ovankant.
    gaps = {radindex: [(x0, x1), ...]} dar inga bocker stalls."""
    gaps = gaps or {}
    c.rect(x, y, w, h, WOOD(tone - 2))
    # gavlar
    for gx in (x, x + w - 3):
        c.rect(gx, y, 3, h, WOOD(tone)); c.vl(gx, y, h, WOOD(tone + 1)); c.vl(gx + 2, y, h, WOOD(tone - 1))
    # krona
    c.rect(x - 1, y, w + 2, 4, WOOD(tone + 0.5)); c.hl(x - 1, y, w + 2, WOOD(tone + 1.5)); c.hl(x - 1, y + 3, w + 2, WOOD(tone - 1.5))
    for k in range(x + 2, x + w - 2, 4):
        c.p(k, y + 2, WOOD(tone - 0.5))
    prev = y + 4
    for ri, sy in enumerate(shelf_ys):
        c.hl(x + 3, prev, w - 6, INK)                      # skugga under planet ovanfor
        xx = x + 3
        segs = sorted(gaps.get(ri, []))
        cur = xx
        k = 0
        for (g0, g1) in segs + [(x + w - 3, x + w - 3)]:
            if g0 > cur:
                book_row(c, cur, sy, g0 - cur, seed=seed + ri * 5 + k * 3, hmax=min(hmax, sy - prev - 2))
            cur = max(cur, g1)
            k += 1
        c.rect(x + 3, sy, w - 6, 2, WOOD(tone + 0.5)); c.hl(x + 3, sy, w - 6, WOOD(tone + 1.5)); c.hl(x + 3, sy + 1, w - 6, WOOD(tone - 0.5))
        prev = sy + 2
    # sockel
    if prev < y + h:
        c.rect(x, prev, w, y + h - prev, WOOD(tone)); c.hl(x, prev, w, WOOD(tone + 1)); c.hl(x, y + h - 1, w, OUTL)
        if y + h - prev >= 6:
            c.rect(x + 4, prev + 2, w - 8, y + h - prev - 4, WOOD(tone - 0.5)); c.hl(x + 4, prev + 2, w - 8, WOOD(tone - 1.5))
    c.vl(x - 1, y + 4, h - 4, OUTL); c.vl(x + w, y + 4, h - 4, OUTL)


def book_row(c, x, yb, w, specs=None, seed=0, hmax=11):
    """Bocker med olika ryggar. Varje bok ritas for hand efter en mall (bredd, hojd, ramp, dekor)."""
    lib_specs = [
        (3, 10, RED, 'band'), (2, 9, TEAL, 'plain'), (4, 11, WOOD, 'label'), (3, 8, BLUE, 'band2'),
        (2, 10, PURP, 'plain'), (3, 11, GREEN, 'dot'), (4, 9, PARCH, 'label'), (3, 10, BLUE, 'band'),
        (2, 8, RED, 'plain'), (3, 11, TEAL, 'band2'), (4, 10, PURP, 'dot'), (3, 9, WOOD, 'band'),
        (2, 11, GOLD, 'plain'), (3, 10, GREEN, 'label'), (3, 8, RED, 'band2'), (4, 11, BLUE, 'dot'),
    ]
    xx = x
    i = seed
    while xx < x + w:
        bw, bh, r, deco = lib_specs[i % len(lib_specs)]
        bh = min(hmax, bh + (hmax - 11))
        if xx + bw > x + w:
            break
        lean = (i % 11 == 7) and xx + bw + 3 <= x + w
        if lean:
            # lutande bok
            for j in range(bh):
                off = (bh - 1 - j) // 3
                c.hl(xx + off, yb - bh + j + 1 - 1, bw, r(0))
                c.p(xx + off, yb - bh + j, r(1))
                c.p(xx + off + bw - 1, yb - bh + j, r(-1))
            xx += bw + 3
            i += 1
            continue
        y0 = yb - bh
        c.rect(xx, y0, bw, bh, r(0))
        c.vl(xx, y0, bh, r(1))
        if bw >= 3:
            c.vl(xx + bw - 1, y0, bh, r(-1))
        c.hl(xx, y0, bw, r(1))
        dc = GOLD(1) if r is not GOLD else WOOD(0)
        if deco == 'band':
            c.hl(xx, y0 + 2, bw, dc)
        elif deco == 'band2':
            c.hl(xx, y0 + 2, bw, dc); c.hl(xx, yb - 3, bw, dc)
        elif deco == 'label' and bw >= 3:
            c.rect(xx + 1, y0 + 3, bw - 2, 3, PARCH(1))
        elif deco == 'dot':
            c.p(xx + bw // 2, y0 + bh // 2, dc)
        xx += bw
        i += 1
    return xx


def bottle(c, x, yb, ramp=TEAL, h=9, w=4, cork=True):
    y0 = yb - h
    c.rect(x, y0 + 3, w, h - 3, ramp(0))
    c.vl(x, y0 + 3, h - 3, ramp(1)); c.vl(x + w - 1, y0 + 3, h - 3, ramp(-1))
    c.rect(x + w // 2 - 1 + (w % 2), y0 + 1, 2 - (w % 2) + (w % 2), 2, ramp(0))
    c.p(x + 1, y0 + 4, ramp(2))
    if cork:
        c.hl(x + w // 2 - 1 + (w % 2), y0, 1 + (0 if w % 2 else 1), PARCH(-1))
    c.hl(x + 1, yb - 3, w - 2, PARCH(1))


def mug(c, x, yb, foam=True):
    """Tennstop med ora."""
    rows = [
        ".wwww..",
        "hmmmds.",
        "hmmmd.s",
        "hmmmd.s",
        "hmmmds.",
        ".dddd..",
    ]
    pal = {'w': WHITE(1) if foam else IRON(1), 'h': IRON(2), 'm': IRON(1), 'd': IRON(0), 's': IRON(0)}
    c.art(x, yb - 6, rows, pal)


def rope_coil(c, cx, yb, r=7, ramp=PARCH, tone=-0.5):
    """Hoprullat rep (liggande)."""
    for k in range(3):
        yy = yb - 2 - k * 2
        rr = r - k
        c.hl(cx - rr, yy, rr * 2 + 1, ramp(tone + 0.5 - 0.5 * (k % 2)))
        c.hl(cx - rr, yy + 1, rr * 2 + 1, ramp(tone - 0.5))
        c.p(cx - rr - 1, yy, OUTL); c.p(cx + rr + 1, yy, OUTL); c.p(cx - rr - 1, yy + 1, OUTL); c.p(cx + rr + 1, yy + 1, OUTL)
        for i in range(cx - rr + 1, cx + rr, 3):
            c.p(i, yy, ramp(tone + 1.5)); c.p(i + 1, yy + 1, ramp(tone - 1))
    c.hl(cx - r, yb, r * 2 + 1, OUTL)
    c.hl(cx - r + 3, yb - 7, r * 2 - 5, OUTL)


def picture(c, x, y, w, h, kind='ship', ramp=GOLD):
    """Liten tavla i ram."""
    c.rect(x, y, w, h, ramp(-1))
    c.hl(x, y, w, ramp(0.5)); c.vl(x, y, h, ramp(0.5))
    c.hl(x, y + h - 1, w, ramp(-2)); c.vl(x + w - 1, y, h, ramp(-2))
    ix, iy, iw, ih = x + 2, y + 2, w - 4, h - 4
    if kind == 'ship':
        c.rect(ix, iy, iw, ih, hx('5a8fc7'))
        c.rect(ix, iy + ih - 3, iw, 3, hx('27407a'))
        c.hl(ix + 1, iy + ih - 3, 3, hx('9cc7e8')); c.hl(ix + iw - 4, iy + ih - 2, 3, hx('3a5f9e'))
        mx = ix + iw // 2
        c.hl(mx - 3, iy + ih - 4, 7, WOOD(-1)); c.hl(mx - 2, iy + ih - 3, 5, WOOD(-1))
        c.vl(mx, iy + 1, ih - 5, WOOD(-1))
        c.rect(mx + 1, iy + 2, 3, 3, WHITE(1)); c.rect(mx - 3, iy + 3, 3, 2, WHITE(0.5))
    elif kind == 'hill':
        c.rect(ix, iy, iw, ih, hx('9cc7e8'))
        c.rect(ix, iy + ih - 3, iw, 3, GREEN(0)); c.hl(ix + 2, iy + ih - 4, iw - 5, GREEN(0))
        c.hl(ix + 3, iy + ih - 5, iw - 8, GREEN(1))
        c.rect(ix + iw - 4, iy + 1, 2, 2, F_LIGHT)
    elif kind == 'fish':
        c.rect(ix, iy, iw, ih, PARCH(1))
        cy = iy + ih // 2
        c.hl(ix + 2, cy, iw - 5, TEAL(0)); c.hl(ix + 3, cy - 1, iw - 7, TEAL(1)); c.hl(ix + 3, cy + 1, iw - 7, TEAL(-0.5))
        c.p(ix + iw - 3, cy - 1, TEAL(0)); c.p(ix + iw - 3, cy + 1, TEAL(0)); c.p(ix + 3, cy - 1, OUTL)


def keyart(c, x, y, tag=None):
    """Nyckel som hanger pa en krok: ring, skaft, ax."""
    c.p(x, y - 1, IRON(1))
    c.hl(x - 1, y, 3, GOLD(0)); c.p(x - 1, y + 1, GOLD(0)); c.p(x + 1, y + 1, GOLD(-1)); c.hl(x - 1, y + 2, 3, GOLD(-1))
    c.p(x - 1, y, GOLD(1.5))
    c.vl(x, y + 3, 4, GOLD(0)); c.p(x + 1, y + 5, GOLD(-1)); c.p(x + 1, y + 6, GOLD(0))
    if tag is not None:
        c.p(x - 2, y + 2, PARCH(-1))
        c.rect(x - 3, y + 3, 2, 3, tag(1)); c.p(x - 3, y + 3, tag(2)); c.p(x - 2, y + 5, tag(0))


def shelf_board(c, x, y, w, ramp=WOOD, tone=1, brackets=True):
    """Vagghylla: skiva med ljus ovankant och konsoler."""
    c.rect(x, y, w, 2, ramp(tone)); c.hl(x, y, w, ramp(tone + 1)); c.hl(x, y + 2, w, ramp(tone - 2))
    c.p(x, y + 1, ramp(tone - 1)); c.p(x + w - 1, y + 1, ramp(tone - 1))
    if brackets:
        for bx in (x + 3, x + w - 5):
            c.vl(bx, y + 3, 4, ramp(tone - 1)); c.p(bx + 1, y + 3, ramp(tone - 1)); c.p(bx + 1, y + 4, ramp(tone - 1))
            c.p(bx - 1, y + 3, ramp(tone - 1.5))


def nail(c, x, y):
    c.p(x, y, IRON(2)); c.p(x, y + 1, IRON(-1)); c.p(x + 1, y + 1, OUTL)


def pendulum(c, x, y, length, ang, bob=2):
    """Pendel: stang + rund lins. ang i pixlar utslag vid linsen."""
    ex = x + ang
    ey = y + length
    c.line(x, y, ex, ey, GOLD(-1))
    c.ell(ex, ey, bob, bob, GOLD(0))
    c.p(ex - 1, ey - 1, GOLD(1.5))
    c.p(ex + bob - 1, ey + bob - 1, GOLD(-1))


def clock_face(c, cx, cy, r, hour=10, minute=2, ramp=PARCH, rim=GOLD, ticks=True):
    """Urtavla med visare. hour/minute i tolftedelar (0-11)."""
    c.ell(cx, cy, r, r, rim(-1))
    c.ell(cx, cy, r - 1, r - 1, ramp(1, True))
    if r >= 4:
        c.ell(cx, cy, r - 1, r - 1, ramp(1, True), rim(0))
        c.p(cx - r + 1, cy - r + 2, rim(1.5)) if r >= 5 else None
    if ticks and r >= 4:
        for k in range(4):
            a = k * math.pi / 2
            c.p(int(round(cx + (r - 2) * math.sin(a))), int(round(cy - (r - 2) * math.cos(a))), WOOD(-1, True))
    for (val, ln) in ((hour, max(1, r - 3)), (minute, max(2, r - 2))):
        a = val * math.pi / 6
        ex = int(round(cx + ln * math.sin(a))); ey = int(round(cy - ln * math.cos(a)))
        c.line(cx, cy, ex, ey, OUTL)
    c.p(cx, cy, RED(1, True))


# ---------------------------------------------------------------- utdata

def save_scene(name, canvas):
    os.makedirs(SCENES, exist_ok=True)
    p = os.path.join(SCENES, name + '.png')
    canvas.im.save(p)
    return p


def save_strip(name, frames):
    w, h = frames[0].size
    strip = Image.new('RGB', (w * len(frames), h))
    for i, f in enumerate(frames):
        strip.paste(f, (i * w, 0))
    os.makedirs(SCENES, exist_ok=True)
    strip.save(os.path.join(SCENES, name + '.png'))
    return strip


def anim_from(base, rect, n, draw, name, fps):
    """Gor en animationsremsa genom att rita varje ruta pa en kopia av bakgrunden
    och klippa ut rutan - da passar remsan pixelperfekt over bakgrunden."""
    x, y, w, h = rect
    frames = []
    for t in range(n):
        cc = base.copy()
        draw(cc, t, n)
        frames.append(cc.crop(x, y, w, h))
    save_strip(name, frames)
    return {"file": "scenes/%s.png" % name, "x": x, "y": y, "fw": w, "fh": h, "n": n, "fps": fps}


def finish(name, base, anims, meta):
    """Spara bakgrund (med ruta 0 av varje animation inbakad) och remsorna."""
    final = base.copy()
    out = []
    for a in anims:
        a['draw'](final, 0, a['n'])
    for a in anims:
        out.append(anim_from(base, a['rect'], a['n'], a['draw'], name + '_' + a['id'], a['fps']))
    save_scene(name, final)
    entry = {"file": "scenes/%s.png" % name, "w": final.w, "h": final.h}
    entry.update(meta)
    entry["anims"] = out
    return final, entry
