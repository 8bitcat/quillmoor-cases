# -*- coding: utf-8 -*-
"""Lyktgrand. 264 x 136."""
from lib import *
from parts import *

W, Hh = 264, 136
G = 100
LAMPS = ((91, 102), (164, 102))
LHT = 58


def lamp_center(l):
    return (l[0], l[1] - LHT + 7)


def sky_gap(c):
    bands(c, 0, W - 1, [(0, N1, 0), (14, N2, 10), (40, N3, 14)], y1=G)
    c.px(104, 6, F1)
    c.px(118, 11, F0)
    c.px(111, 3, F0)
    # fjarran takas + skorsten i dimblatt
    for (x0, x1, yt) in ((96, 104, 52), (114, 126, 46)):
        for k in range(8):
            c.hl(x0 + k if x0 < 110 else x0, x1 if x0 < 110 else x1 - k, yt - 8 + k, N2)
        c.rect(x0, yt, x1, 99, N2)
    c.rect(100, 40, 102, 46, N2)
    # torn langt bort
    c.rect(108, 34, 112, 70, N3)
    c.dith(108, 34, 112, 70, F0, 4)
    for k in range(5):
        c.hl(108 + (k // 2 if k < 4 else 2), 112 - (k // 2 if k < 4 else 2), 33 - k, N3)
    c.px(110, 27, N3)
    c.px(110, 40, G3)
    # dimma som tatnar nedat
    c.dith(96, 58, 126, 68, F0, 2)
    c.dith(96, 69, 126, 78, F0, 4)
    c.dith(96, 79, 126, 86, F0, 6)
    # fjarrlykta i grandens djup
    c.glow(110, 72, 10, G3, power=1.0)
    c.glow(110, 72, 5, G2, power=1.2)
    c.vl(110, 74, 86, N1)
    c.rect(109, 70, 111, 73, G1)
    c.px(110, 71, G0)
    c.hl(108, 112, 69, N1)
    c.px(110, 68, N1)
    # grandens golv: trappsteg upp mot dimman
    for i, y in enumerate((86, 89, 92, 96)):
        c.rect(96, y, 126, 99, (N3, N3, N2, N2)[i])
        c.hl(96, 126, y, (F0, F0, N3, N3)[i])
    c.dith(96, 86, 126, 91, F0, 4)
    # varm strimma fran fjarrlyktan pa trappan
    for y, (a, b) in zip((86, 89, 92), ((107, 113), (106, 114), (105, 115))):
        c.hl(a, b, y, G3 if y == 86 else PA3)


def left_house(c, L):
    x0, x1 = 0, 95
    # tak
    tiles(c, x0, 0, x1 + 2, 21, ramp=(N1, L2, L1), lit_fn=lambda x, y: x < 60, moss=((20, 21, 5), (58, 17, 4)))
    c.hl(x0, x1 + 2, 22, N0)
    c.hl(x0, x1 + 2, 23, N2)
    c.hl(x0, x1 + 2, 24, N0)
    c.vl(x1 + 2, 0, 24, N0)
    # skorsten bakom
    # overvaning
    plaster(c, L, x0, 25, x1, 52, top_shadow=3)
    for x in (0, 22, 62, 93):
        beam_v(c, L, x, 25, 52, 3)
    beam_h(c, L, x0, x1, 25, 2)
    beam_d(c, L, 3, 52, 19, 30, 3)
    beam_d(c, L, 90, 52, 80, 30, 3)
    beam_d(c, L, 66, 52, 76, 30, 3)
    window(c, 28, 30, 30, 18, cols=3, rows=2, lit=True)
    c.rect(28, 49, 57, 51, W3)
    c.hl(28, 57, 49, W2)
    for i, x in enumerate(range(29, 57, 3)):
        c.px(x, 48, GR0)
        c.px(x + 1, 48, GR1)
        c.px(x + 1, 47, (R0, R3, GR1)[i % 3])
    # utkragning
    for x in range(x0, x1 + 3):
        c.px(x, 53, L.col('wood', x, 53, 3))
        c.px(x, 54, L.col('wood', x, 54, 2))
        c.px(x, 55, L.col('wood', x, 55, 1))
        c.px(x, 56, N0)
    for x in range(4, x1, 9):
        c.px(x, 54, N0)
        c.px(x, 55, N0)
    # bottenvaning
    plaster(c, L, x0, 57, x1, 99, top_shadow=3)
    for x in (0, 93):
        beam_v(c, L, x, 57, 99, 3)
    beam_v(c, L, 44, 57, 99, 3)
    beam_h(c, L, 3, 43, 72, 2)
    beam_d(c, L, 4, 71, 40, 59, 2)
    beam_d(c, L, 40, 71, 4, 59, 2)
    # sockel
    for y in range(93, 100):
        for x in range(x0, x1 + 1):
            sh = 1 if (y in (96, 99) or (x + (6 if y > 96 else 0)) % 12 == 0) else (3 if y in (93, 97) else 2)
            c.px(x, y, L.col('stone', x, y, sh))
    # porten: stenvalv + dubbelport i tra
    px0, px1 = 50, 85
    arch = {60: 10, 61: 7, 62: 5, 63: 4, 64: 3, 65: 2, 66: 1, 67: 1}

    def inside(x, y):
        if y < 60 or y > 99:
            return False
        ins = arch.get(y, 0)
        return px0 + ins <= x <= px1 - ins
    for y in range(56, 100):
        for x in range(px0 - 4, px1 + 5):
            if inside(x, y):
                continue
            sh = 2
            if x == px0 - 4 or y == 57:
                sh = 3
            if y >= 68 and (y - 68) % 7 == 6:
                sh = 0
            if y < 68 and (x - px0) % 6 == 2 and y > 57:
                sh = 0
            if x == px1 + 4:
                sh = 1
            if y == 56:
                continue
            c.px(x, y, L.col('stone', x, y, sh, thr=0.5))
    mid = (px0 + px1) // 2
    for y in range(60, 100):
        for x in range(px0, px1 + 1):
            if not inside(x, y):
                continue
            rel = (x - px0) % 6
            lit = x > mid + 4
            ramp = (W3, W2, W1, W0) if lit else (W4, W3, W2, W1)
            col = ramp[0] if rel == 5 else (ramp[3] if rel == 0 else (ramp[1] if rel == 4 else ramp[2]))
            if not inside(x, y - 1) or not inside(x, y - 2):
                col = W4
            if not inside(x - 1, y) or not inside(x + 1, y) or not inside(x, y - 1):
                col = N0
            if x in (mid, mid + 1):
                col = N0 if x == mid else W4
            c.px(x, y, col)
    for y in (70, 90):                       # gangjarn
        for (a, b) in ((px0 + 1, px0 + 11), (px1 - 11, px1 - 1)):
            c.hl(a, b, y, N0)
            c.hl(a, b, y + 1, N1)
            c.px(a + 3, y, N3)
            c.px(b - 3, y, N3)
    c.rect(mid - 3, 80, mid - 2, 83, G3)     # portringar
    c.rect(mid + 3, 80, mid + 4, 83, G2)
    c.px(mid + 3, 80, G1)
    c.px(mid - 3, 80, G2)
    for x in (px0 + 3, px0 + 9, px0 + 15, px1 - 3, px1 - 9, px1 - 15):   # nitar
        c.px(x, 97, N3)
        c.px(x, 74, N1)
    c.hl(px0 + 1, px1 - 1, 99, N0)
    # liten nyckelskylt over porten (las-smedens marke): nyckel i jarn
    c.hl(64, 71, 46, N0) if False else None


def right_house(c, L, st):
    x0, x1 = 125, 263
    c.rect(x0 - 2, 0, x1, 3, L2)
    tiles(c, x0 - 2, 0, x1, 3, ramp=(N1, L2, L1), lit_fn=lambda x, y: False)
    c.hl(x0 - 2, x1, 4, N0)
    c.hl(x0 - 2, x1, 5, N2)
    c.hl(x0 - 2, x1, 6, N0)
    c.vl(x0 - 2, 0, 6, N0)
    plaster(c, L, x0, 7, x1, 50, top_shadow=3)
    for x in (125, 170, 214, 261):
        beam_v(c, L, x, 7, 50, 3)
    beam_h(c, L, x0, x1, 42, 2)
    beam_h(c, L, x0, x1, 7, 2)
    beam_d(c, L, 128, 41, 133, 22, 2)
    beam_d(c, L, 258, 41, 253, 22, 2)
    # sma kryss under fonsterbrostningen
    for xa in (128, 173, 217):
        xb = xa + 41 if xa < 217 else 260
        for xs in range(xa + 6, xb - 6, 13):
            beam_v(c, L, xs, 44, 50, 2)
    window(c, 136, 14, 26, 24, cols=3, rows=2, lit=True)
    window(c, 180, 14, 26, 24, cols=3, rows=2, lit=False)
    for (sx0, sx1) in ((174, 179), (206, 211)):
        c.rect(sx0, 14, sx1, 37, T3)
        c.vl(sx0, 14, 37, T2 if sx0 < 190 else GRD)
        c.vl(sx1, 14, 37, N1)
        for y in range(17, 37, 4):
            c.hl(sx0 + 1, sx1 - 1, y, GRD)
        c.hl(sx0, sx1, 38, N0)
    window(c, 226, 16, 22, 22, cols=2, rows=2, lit=True, dim=True)
    # utkragning
    for x in range(x0 - 2, x1 + 1):
        c.px(x, 51, L.col('wood', x, 51, 3))
        c.px(x, 52, L.col('wood', x, 52, 2))
        c.px(x, 53, L.col('wood', x, 53, 1))
        c.px(x, 54, N0)
    for x in range(x0 + 2, x1, 9):
        c.px(x, 52, N0)
        c.px(x, 53, N0)
    # bottenvaning
    plaster(c, L, x0, 55, x1, 99, top_shadow=3)
    for x in (125, 199, 230, 261):
        beam_v(c, L, x, 55, 99, 3)
    for y in range(93, 100):
        for x in range(x0, x1 + 1):
            sh = 1 if (y in (96, 99) or (x + (6 if y > 96 else 0)) % 12 == 0) else (3 if y in (93, 97) else 2)
            c.px(x, y, L.col('stone', x, y, sh))
    # kattfonstret
    window(c, 130, 60, 28, 25, cols=3, rows=2, lit=True, curtains=True, hot=(0.3, 0.7))
    cat_in_window(c, st.get('cat', 0))
    c.rect(129, 86, 158, 88, W3)
    c.hl(129, 158, 86, W1)
    # dorr
    dx0, dx1 = 174, 195
    for y in range(58, 98):
        for x in range(dx0 - 2, dx1 + 3):
            inside = dx0 <= x <= dx1 and y >= 60
            if not inside:
                c.px(x, y, L.col('wood', x, y, 3 if (x == dx0 - 2 or y == 58) else 2))
            else:
                rel = (x - dx0) % 6
                ramp = (W3, W2, W1, W0) if x < dx0 + 9 else (W4, W3, W2, W1)
                col = ramp[0] if rel == 5 else (ramp[3] if rel == 0 else (ramp[1] if rel == 4 else ramp[2]))
                if y < 62:
                    col = W4
                c.px(x, y, col)
    c.rect(dx0 + 5, 64, dx0 + 16, 74, N0)       # ruta i dorren
    c.rect(dx0 + 6, 65, dx0 + 15, 73, G3)
    c.rect(dx0 + 7, 67, dx0 + 14, 73, G2)
    c.vl(dx0 + 10, 65, 73, N0)
    c.vl(dx0 + 11, 65, 73, N0) if False else None
    c.hl(dx0 + 6, dx0 + 15, 69, N0)
    c.rect(dx0 + 2, 78, dx0 + 19, 79, W4)
    c.rect(dx0 + 2, 80, dx0 + 19, 93, W4) if False else None
    c.px(dx1 - 3, 80, G1)
    c.px(dx1 - 3, 81, G2)
    c.px(dx1 - 2, 81, G3)
    # trappsteg
    for (xa, xb, y) in ((dx0 - 4, dx1 + 4, 98), (dx0 - 6, dx1 + 6, 100)):
        for x in range(xa, xb + 1):
            c.px(x, y, L.col('stone', x, y, 3))
            c.px(x, y + 1, L.col('stone', x, y + 1, 1))
    # husnummerbricka? nej - en liten klocka vid dorren
    c.px(198, 66, N0)
    c.hl(196, 198, 65, N0)
    c.px(196, 66, G3)
    c.px(196, 67, G2)
    c.px(196, 68, G4)


CATW = [
    ".n..n....",
    ".nnnn....",
    ".nnnn....",
    "..nn.....",
    ".nnnn....",
    "nnnnnn...",
    "nnnnnn...",
    "nnnnnn...",
    "nnnnnnn..",
]


def cat_in_window(c, f):
    x, y = 144, 74
    spr(c, x, y, CATW, {'n': W4})
    c.px(x + 1, y + 2, G0) if f != 3 else None
    c.px(x + 4, y + 2, G0) if f != 3 else None
    tails = [((7, 8), (8, 7), (9, 6), (9, 5)),
             ((7, 8), (8, 8), (9, 7), (10, 6)),
             ((7, 8), (8, 8), (9, 8), (10, 8)),
             ((7, 8), (8, 8), (9, 7), (10, 6))][f % 4]
    for dx, dy in tails:
        c.px(x + dx, y + dy, W4)


KEY = [
    ".ggg.....",
    "g...g....",
    "g...ggggg",
    "g...g.g.g",
    ".ggg.....",
]


def props(c, L):
    # ladorna (bord-plats 1) vanster
    crate(c, 26, 96, 22, 16, lit=0)
    crate(c, 10, 101, 15, 11, lit=0)
    c.hl(10, 47, 112, N0)
    # lada (bord-plats 2) under vaggplatsen
    crate(c, 202, 96, 26, 16, lit=1)
    c.hl(202, 227, 112, N0)
    # tunna
    barrel(c, 233, 84, 15, 19, lit=1)
    # hangande nyckelskylt (lassmedens marke) fran utkragningen
    c.vl(12, 57, 59, N0)
    c.vl(26, 57, 59, N0)
    c.rect(8, 60, 30, 70, N0)
    c.rect(9, 61, 29, 69, T3)
    c.hl(9, 29, 61, T2)
    c.vl(9, 61, 69, T2)
    spr(c, 15, 63, KEY, {'g': G2})
    c.px(16, 63, G1)
    c.px(15, 64, G1)
    # murgrona pa hogra husets horn
    for (cx, cy, r) in ((259, 97, 3), (261, 90, 3), (258, 83, 3), (261, 76, 3), (259, 69, 2), (262, 62, 3),
                        (259, 56, 2), (262, 48, 2), (256, 91, 2), (255, 99, 2)):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                d = abs(x - cx) + abs(y - cy)
                if d > r + (1 if (x + y) % 2 == 0 else 0):
                    continue
                k = (x * 3 + y * 5) % 7
                col = GRD
                if k in (0, 3) and (x - cx) + (y - cy) <= 0:
                    col = GR0
                if k == 5 and (y - cy) >= 1:
                    col = N1
                c.px(x, y, col)


def manhole(c):
    cx, cy = 116, 119
    for y in range(cy - 5, cy + 6):
        for x in range(cx - 13, cx + 14):
            dx = (x - cx) / 13.0
            dy = (y - cy) / 5.2
            d = dx * dx + dy * dy
            if d <= 1.0:
                if d > 0.7:
                    col = N0 if dy > -0.15 else F0       # jarnring: ljus ovankant
                elif d > 0.5:
                    col = N2 if dy <= 0 else N1
                else:
                    col = N1
                    if (x - cx) % 3 == 0 and abs(y - cy) <= 2:
                        col = N0                          # galler
                    elif (x - cx) % 3 == 1 and abs(y - cy) <= 2:
                        col = N3
                c.px(x, y, col)
    c.hl(cx - 9, cx + 9, cy + 6, N0)


def render(st=None):
    st = st or {}
    c = Cv(W, Hh, N0)
    sky_gap(c)
    L = Light()
    for l in LAMPS:
        cx, cy = lamp_center(l)
        L.add(cx, cy, 40, 40, 3.2)
    L.cold_fn = lambda x, y: 1.0 if y < 60 else (1.0 - min(1.0, (y - 60) / 60.0) * 0.4 if False else 1.0)
    left_house(c, L)
    right_house(c, L, st)
    # mark
    Lg = Light()
    for l in LAMPS:
        Lg.add(l[0], l[1] + 6, 46, 20, 3.5)
    Lg.add(144, 103, 20, 8, 1.6)
    Lg.add(185, 104, 14, 6, 1.5)
    Lg.cold_fn = lambda x, y: max(0.0, 1.5 - (y - G) / 36.0 * 1.4)

    def refl(x, y):
        d = y - G
        v = 0.0
        for l in LAMPS:
            v = max(v, max(0.0, 1 - abs(x - l[0]) / 5.0) * max(0.0, 1 - d / 30.0))
        if 132 <= x <= 156:
            v = max(v, 0.5 * max(0.0, 1 - d / 16.0))
        return v
    cobbles(c, Lg, G, Hh - 1, 110, h0=2.4, grow=0.5, ratio=1.5, refl=refl)
    c.hl(0, 95, G, N0)
    c.hl(127, 263, G, N0)
    manhole(c)
    props(c, L)
    for l in LAMPS:
        street_lamp(c, l[0], l[1], LHT, flame=st.get('flame', 0))
    return c


def build():
    base = render({'cat': 0, 'flame': 0})
    save(base.im, 'street.png')
    anims = []
    lx, ly = lamp_center(LAMPS[0])
    fr = [render({'flame': f}).crop(lx - 3, ly - 5, 7, 10) for f in range(4)]
    save(strip(fr), 'street_flame.png')
    for l in LAMPS:
        cx, cy = lamp_center(l)
        anims.append({"file": "scenes/street_flame.png", "x": cx - 3, "y": cy - 5, "fw": 7, "fh": 10, "n": 4, "fps": 7})
    fr = [render({'cat': f}).crop(143, 73, 13, 11) for f in (0, 1, 2, 1, 0, 0, 3, 0)]
    save(strip(fr), 'street_cat.png')
    anims.append({"file": "scenes/street_cat.png", "x": 143, "y": 73, "fw": 13, "fh": 11, "n": 8, "fps": 3})
    entry = {
        "file": "scenes/street.png", "w": W, "h": Hh, "outdoor": True,
        "spots": [{"id": "s1", "x": 38, "y": 133, "on": "floor"},
                  {"id": "s2", "x": 74, "y": 124, "on": "floor"},
                  {"id": "s3", "x": 156, "y": 131, "on": "floor"},
                  {"id": "s4", "x": 190, "y": 125, "on": "floor"},
                  {"id": "s5", "x": 37, "y": 96, "on": "table"},
                  {"id": "s6", "x": 215, "y": 96, "on": "table"},
                  {"id": "s7", "x": 215, "y": 71, "on": "wall"}],
        "fixtures": [{"id": "door", "x": 46, "y": 57, "w": 44, "h": 43},
                     {"id": "window", "x": 130, "y": 60, "w": 28, "h": 25},
                     {"id": "lamp", "x": 85, "y": 42, "w": 12, "h": 60},
                     {"id": "barrel", "x": 232, "y": 83, "w": 17, "h": 21},
                     {"id": "crate", "x": 26, "y": 96, "w": 22, "h": 17}],
        "lights": [{"x": lamp_center(LAMPS[0])[0], "y": lamp_center(LAMPS[0])[1], "r": 30, "c": "#f2b134"},
                   {"x": lamp_center(LAMPS[1])[0], "y": lamp_center(LAMPS[1])[1], "r": 30, "c": "#f2b134"},
                   {"x": 144, "y": 72, "r": 16, "c": "#ffd98a"},
                   {"x": 110, "y": 72, "r": 9, "c": "#f2b134"}],
        "anims": anims,
    }
    return entry, base
