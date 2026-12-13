# -*- coding: utf-8 -*-
"""Quillmoor Cases - A2 pixel toolkit (utomhusmiljoer, startskarm, karta).
Allt ritas med avsikt: inga slumptal, bara deterministiska monster."""
import os
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.join(ROOT, 'assets', 'scenes')
PREV = os.path.join(ROOT, 'assets', '_preview')


def H(s):
    s = s.lstrip('#')
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


# --- palett (GRAFIK-SPEC) ---
N0, N1, N2, N3 = H('12111f'), H('1b1a2e'), H('262544'), H('343a5e')
F0, F1, F2, F3, F4 = H('4b5d67'), H('64798a'), H('8a9ba6'), H('b4c0c4'), H('d8dedb')
PA0, PA1, PA2, PA3, PA4 = H('e9dcc0'), H('d4c19a'), H('b59f78'), H('8c7654'), H('5e4c38')
W0, W1, W2, W3, W4 = H('c9925a'), H('a36b3f'), H('7a4a2c'), H('55301f'), H('3a2018')
G0, G1, G2, G3, G4 = H('fff3c4'), H('ffd98a'), H('f2b134'), H('c9861f'), H('8f5a16')
T0, T1, T2, T3 = H('8fe0c8'), H('3fa796'), H('2a7a72'), H('1d524f')
GR0, GR1 = H('2f6b3e'), H('5c9c4a')
R0, R1, R2, R3 = H('e06a4f'), H('b8433a'), H('7d2a35'), H('f29b8a')
B0, B1, B2, B3 = H('9cc7e8'), H('5a8fc7'), H('3a5f9e'), H('27407a')
L0, L1, L2 = H('a384c4'), H('6b4f8f'), H('452f5e')
WH0, WH1 = H('fbf7ee'), H('e6e0d4')
# enstaka extra toner
GRD = H('1c3b34')   # mork natt-gron
SEA = H('1c2a4a')   # natthav

BAYER = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))


def bay(x, y):
    return BAYER[y & 3][x & 3]


def hsh(a, b=0, c=0):
    """Deterministisk hash 0..255 (for stenformer, inte brus)."""
    v = (a * 73856093) ^ (b * 19349663) ^ (c * 83492791)
    v = (v ^ (v >> 13)) * 1274126177
    return (v ^ (v >> 16)) & 255


class Cv:
    def __init__(s, w, h, bg=N0):
        s.w, s.h = w, h
        s.im = Image.new('RGB', (w, h), bg)
        s.p = s.im.load()

    def px(s, x, y, c):
        if c is not None and 0 <= x < s.w and 0 <= y < s.h:
            s.p[x, y] = c

    def g(s, x, y):
        if 0 <= x < s.w and 0 <= y < s.h:
            return s.p[x, y]
        return None

    def rect(s, x0, y0, x1, y1, c):
        for y in range(max(0, y0), min(s.h - 1, y1) + 1):
            for x in range(max(0, x0), min(s.w - 1, x1) + 1):
                s.p[x, y] = c

    def hl(s, x0, x1, y, c):
        s.rect(min(x0, x1), y, max(x0, x1), y, c)

    def vl(s, x, y0, y1, c):
        s.rect(x, min(y0, y1), x, max(y0, y1), c)

    def line(s, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        e = dx - dy
        while True:
            s.px(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * e
            if e2 > -dy:
                e -= dy
                x0 += sx
            if e2 < dx:
                e += dx
                y0 += sy

    def shade(s, x0, y0, x1, y1, fn):
        """fn(x,y) -> farg eller None."""
        for y in range(max(0, y0), min(s.h - 1, y1) + 1):
            for x in range(max(0, x0), min(s.w - 1, x1) + 1):
                c = fn(x, y)
                if c is not None:
                    s.p[x, y] = c

    def dith(s, x0, y0, x1, y1, c, lv):
        """Rastrera: lv 0..16 (tal eller fn(x,y))."""
        f = lv if callable(lv) else (lambda x, y: lv)
        for y in range(max(0, y0), min(s.h - 1, y1) + 1):
            for x in range(max(0, x0), min(s.w - 1, x1) + 1):
                if bay(x, y) < f(x, y):
                    s.p[x, y] = c

    def ell(s, cx, cy, rx, ry, c, lv=16):
        for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
            for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
                dx = (x - cx) / (rx + 0.01)
                dy = (y - cy) / (ry + 0.01)
                if dx * dx + dy * dy <= 1.0 and bay(x, y) < lv:
                    s.px(x, y, c)

    def poly(s, pts, c):
        """Fylld konvex/enkel polygon (skanlinje)."""
        ys = [p[1] for p in pts]
        n = len(pts)
        for y in range(int(min(ys)), int(max(ys)) + 1):
            xs = []
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if y0 == y1:
                    if y == y0:
                        xs += [x0, x1]
                    continue
                if min(y0, y1) <= y <= max(y0, y1):
                    xs.append(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
            if xs:
                s.hl(int(round(min(xs))), int(round(max(xs))), y, c)

    def glow(s, cx, cy, r, c, power=1.0, ry=None, only=None, step=2):
        """Rastrerat ljussken i ringar. only = mangd farger som far ersattas."""
        ry = ry or r
        for y in range(int(cy - ry), int(cy + ry) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                dx = (x - cx) / r
                dy = (y - cy) / ry
                d = (dx * dx + dy * dy) ** 0.5
                if d >= 1:
                    continue
                lv = int((1 - d) * 16 * power / step) * step
                if bay(x, y) < lv:
                    if only is not None and s.g(x, y) not in only:
                        continue
                    s.px(x, y, c)

    def blit(s, other, x, y):
        s.im.paste(other.im if isinstance(other, Cv) else other, (x, y))

    def crop(s, x, y, w, h):
        return s.im.crop((x, y, x + w, y + h))


def bands(c, x0, x1, stops, y0=None, y1=None):
    """Vertikala fargband med rastrerad overgang. stops=[(y, farg, overgangshojd)], uppifran."""
    y0 = stops[0][0] if y0 is None else y0
    y1 = c.h - 1 if y1 is None else y1
    for i, (ys, col, tr) in enumerate(stops):
        ye = stops[i + 1][0] - 1 if i + 1 < len(stops) else y1
        c.rect(x0, ys, x1, ye, col)
        if i > 0 and tr > 0:
            prev = stops[i - 1][1]
            for y in range(ys, min(ys + tr, ye + 1)):
                lv = int(16 * (1 - (y - ys + 0.5) / tr))
                lv = (lv // 2) * 2
                c.dith(x0, y, x1, y, prev, lv)


# ---------- material med ljuszoner ----------
# varje material: kall ramp (4 toner: fog/skugga, kropp, ljus, glans) + tre varma ramper
MAT = {
    'cobble': ([(N0, N1, N2, N3), (N0, N2, N3, F0), (N1, N3, F0, F1)],
               [(N1, W4, PA4, PA3), (W4, W3, W1, G3), (W3, G4, G3, G1)]),
    'plaster': ([(N2, N3, F0, F1), (N3, F0, F1, F2), (F0, F1, F2, F3)],
                [(PA4, PA3, PA2, PA1), (PA3, PA2, PA1, PA0), (PA2, PA1, PA0, G0)]),
    'wood': ([(N0, N0, N1, N2), (N0, N1, N2, N3), (N1, N2, N3, F0)],
             [(N1, W4, W3, W2), (W4, W3, W2, W1), (W3, W2, W1, W0)]),
    'stone': ([(N0, N1, N2, N3), (N1, N2, N3, F0), (N2, N3, F0, F1)],
              [(W4, PA4, PA3, PA2), (PA4, PA3, PA2, PA1), (PA3, PA2, PA1, PA0)]),
    'plank': ([(N0, N1, N2, N3), (N1, N2, N3, F0), (N2, N3, F0, F1)],
              [(W4, W3, W2, W1), (W3, W2, W1, W0), (W2, W1, W0, G1)]),
    'grass': ([(N0, N1, GRD, T3), (N1, GRD, T3, GR0), (GRD, T3, GR0, T2)],
              [(GRD, GR0, GR1, H('9bb85a')), (GR0, GR1, H('9bb85a'), G1), (GR1, H('9bb85a'), G1, G0)]),
}


class Light:
    """Varma ljuskallor + kall grundniva. warm(x,y) 0..3, cold(x,y) 0..2."""

    def __init__(s):
        s.src = []      # (x, y, rx, ry, power)
        s.cold_fn = lambda x, y: 1.0

    def add(s, x, y, rx, ry=None, power=3.0):
        s.src.append((x, y, rx, ry or rx, power))

    def warm(s, x, y):
        v = 0.0
        for (lx, ly, rx, ry, pw) in s.src:
            dx = (x - lx) / rx
            dy = (y - ly) / ry
            d = (dx * dx + dy * dy) ** 0.5
            if d < 1:
                v = max(v, (1 - d) * pw)
        return v

    def zone(s, x, y, thr):
        """thr 0..1 (rastertroskel). -> ('w', 0..2) eller ('c', 0..2)"""
        wv = s.warm(x, y)
        wi = int(wv)
        if wv - wi > thr:
            wi += 1
        if wi >= 1:
            return 'w', min(wi, 3) - 1
        cv = s.cold_fn(x, y)
        ci = int(cv)
        if cv - ci > thr:
            ci += 1
        return 'c', max(0, min(ci, 2))

    def col(s, mat, x, y, sh, thr=None):
        if thr is None:
            thr = (bay(x, y) + 0.5) / 16.0
        k, z = s.zone(x, y, thr)
        cold, warm = MAT[mat]
        return (warm if k == 'w' else cold)[z][max(0, min(3, sh))]


def cobbles(c, L, y0, y1, vx, x0=0, x1=None, h0=2.0, grow=0.24, ratio=1.5, refl=None, sheen=None, mat='cobble', soft_far=False):
    """Kullersten i perspektiv, rundade stenar. Varje sten far EN ljuszon (hela stenar skiftar ton).
    refl(x,y) 0..1: varm spegling pa blot sten (stenens ovansida glanser).
    sheen(x,y) 0..1: kallt manblank."""
    x1 = c.w - 1 if x1 is None else x1
    y = y0
    i = 0
    TH = (0.125, 0.625, 0.375, 0.875)
    cold, warm = MAT[mat]
    while y <= y1:
        h = max(2, int(h0 + i * grow))
        w = max(3, int(round(h * ratio)))
        var_w = max(0, w // 4)
        xa = vx - 60 * w + ((w // 2) if (i & 1) else 0)
        k = 0
        while xa <= x1:
            sw = w + ((hsh(i, k, 1) % 3) - 1) * var_w
            xb = xa + sw
            k += 1
            if xb < x0:
                xa = xb
                continue
            cx, cy = (xa + xb) // 2, y + h // 2
            kind, z = L.zone(cx, cy, TH[(i * 3 + k) & 3])
            ramp = (warm if kind == 'w' else cold)[z]
            var = hsh(i, k, 7) % 9
            big = h >= 4 and sw >= 5
            for yy in range(y, min(y + h, y1 + 1)):
                ry = yy - y
                for xx in range(max(xa, x0), min(xb, x1 + 1)):
                    rx = xx - xa
                    lx, ly = sw - 2, h - 2          # sista sten-kolumn/rad
                    if ry == h - 1 or rx == sw - 1:
                        sh = 0
                    elif big and (rx in (0, lx)) and (ry in (0, ly)):
                        sh = 0
                    elif h >= 7 and sw >= 9 and ((rx in (1, lx - 1) and ry == ly) or (rx == lx and ry == ly - 1)):
                        sh = 0
                    elif ry == 0:
                        sh = 3 if rx <= lx - 2 else 2
                    elif big and (ry == ly or rx == lx):
                        sh = 1
                    elif big and rx == 0:
                        sh = 3 if ry <= h // 2 - 1 else 2
                    elif h >= 6 and ry == 1 and 1 <= rx <= max(1, sw // 3):
                        sh = 3
                    elif h >= 5 and ry == ly - 1 and rx >= sw // 2:
                        sh = 1
                    else:
                        sh = 2
                    if soft_far and h <= 3:
                        # sma stenar langst bort: ingen glansrad, mjukare fog -> lugnare yta
                        if sh == 3 and hsh(i, k, 3) % 4 != 0:
                            sh = 2
                        if sh == 0 and ry == h - 1 and h == 2:
                            sh = 1
                    if var == 0 and sh >= 2 and h >= 3:
                        sh -= 1          # morkare sten
                    elif var == 4 and sh == 1:
                        sh = 2           # flatare sten
                    col = ramp[sh]
                    thr = (bay(xx, yy) + 0.5) / 16.0
                    if refl is not None and sh >= 2:
                        rv = refl(xx, yy)
                        if rv > 0:
                            if sh == 3 and (rv > 0.3 or (rv > 0.12 and (xx + yy) % 2 == 0)):
                                col = G0 if rv > 0.75 else (G1 if rv > 0.45 else G2)
                            elif sh == 2 and rv > thr + 0.25:
                                col = warm[min(2, (z + 1) if kind == 'w' else 0)][2]
                    if sheen is not None and kind == 'c' and sh >= 2:
                        sv = sheen(xx, yy)
                        if sv > 0:
                            if sh == 3 and sv > thr * 0.8:
                                col = F2 if sv > 0.6 else F1
                            elif sh == 2 and sv > thr + 0.3:
                                col = cold[2][2]
                    c.px(xx, yy, col)
            xa = xb
        y += h
        i += 1


def save(im, name):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    im.save(p)
    return p


def preview(im, name, scale=3, marks=None):
    """marks: lista av ('spot',x,y) / ('rect',x,y,w,h,farg)"""
    os.makedirs(PREV, exist_ok=True)
    big = im.convert('RGB').resize((im.width * scale, im.height * scale), Image.NEAREST)
    if marks:
        from PIL import ImageDraw
        d = ImageDraw.Draw(big)
        for m in marks:
            if m[0] == 'spot':
                _, x, y = m
                d.rectangle([(x - 12) * scale, (y - 24) * scale, (x + 12) * scale - 1, y * scale - 1], outline=(0, 255, 120))
                d.line([(x - 3) * scale, y * scale, (x + 3) * scale, y * scale], fill=(255, 255, 255))
            else:
                _, x, y, w, h, col = m
                d.rectangle([x * scale, y * scale, (x + w) * scale - 1, (y + h) * scale - 1], outline=col)
    p = os.path.join(PREV, name)
    big.save(p)
    return p


def strip(frames):
    w, h = frames[0].size
    out = Image.new('RGB', (w * len(frames), h))
    for i, f in enumerate(frames):
        out.paste(f, (i * w, 0))
    return out
