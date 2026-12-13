# -*- coding: utf-8 -*-
"""Startskarmen: The Inkhorn utifran, natt. 264 x 300."""
import math
from lib import *
from parts import *

W, Hh = 264, 300
G = 192            # forsta markraden
GXC = 121          # gavelns mitt (121/122)
LAMP = (142, 166)  # lyktglasets mitt
LH = (31, 133)     # fyrens lampa

FEATHER = [
    "............ww.",
    "..........wwwew",
    ".........wwweww",
    "........wwweww.",
    ".......wwwewww.",
    "......ww.ewww..",
    ".....wwwewww...",
    ".....wwewww....",
    "....wwewww.....",
    "....wew.w......",
    "...wwew........",
    "...sew.........",
    "..se...........",
    "..s............",
    ".gs............",
    ".g.............",
    "o..............",
]


def sky(c):
    bands(c, 0, W - 1, [(0, N0, 0), (30, N1, 14), (92, N2, 16), (138, N3, 16)], y1=G)
    # stjarnor: fa och placerade (Karlavagnen-lik rad + enstaka)
    for (x, y, col) in ((24, 14, F1), (61, 9, F0), (97, 22, F2), (133, 12, F0), (171, 19, F1), (208, 8, F0),
                        (238, 27, F2), (14, 46, F0), (79, 44, F0), (226, 55, F0), (252, 78, F0), (8, 84, F0),
                        (150, 40, N3), (190, 62, N3), (110, 66, N3), (40, 70, N3)):
        c.px(x, y, col)
    for (x, y) in ((97, 22), (238, 27)):   # tva blinkande kors
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            c.px(x + dx, y + dy, N3)


def moon_clouds(c):
    mx, my = 46, 108
    c.glow(mx, my, 30, N3, power=1.0, only={N2, N1})
    c.glow(mx, my, 19, F0, power=0.9, only={N2, N3})
    moon(c, mx, my, 9)
    # moln framfor/bredvid manen, rim-belysta
    cumulus(c, [(38, 115, 9, 4), (50, 113, 8, 5), (61, 114, 9, 4), (72, 116, 8, 3), (28, 117, 7, 3)], 118,
            N3, rim=F2, under=N2)
    cumulus(c, [(64, 101, 7, 3), (73, 102, 6, 3), (81, 103, 5, 2)], 104, N3, rim=F0, under=N2)
    cloud(c, [(118, 6, 30), (119, 2, 40), (120, 0, 36), (121, 4, 24)], N3, rim=F0)
    # lugna molnstrimmor hogre upp (svaga)
    cloud(c, [(74, 150, 190), (75, 140, 214), (76, 146, 200)], N2)
    cloud(c, [(58, 0, 34), (59, 0, 52), (60, 0, 40)], N2)
    cloud(c, [(84, 216, 263), (85, 204, 263), (86, 222, 263)], N2)
    cloud(c, [(126, 60, 84), (127, 56, 86)], N3)


def cumulus(c, blobs, ybase, body, rim, under):
    cover = set()
    for (cx, cy, rx, ry) in blobs:
        for y in range(cy - ry, ybase + 1):
            for x in range(cx - rx - 1, cx + rx + 2):
                dx = (x - cx) / (rx + 0.3)
                dy = (y - cy) / (ry + 0.3) if y < cy else 0
                if dx * dx + dy * dy <= 1:
                    cover.add((x, y))
    for (x, y) in cover:
        col = body
        if (x, y - 1) not in cover:
            col = rim
        elif y >= ybase - 1 or (y == ybase - 2 and bay(x, y) < 8):
            col = under
        c.px(x, y, col)
    xs = [p[0] for p in cover]
    c.hl(min(xs) - 3, max(xs) + 4, ybase + 1, under)
    c.hl(min(xs) + 6, max(xs) + 9, ybase + 2, under)


def beam(c, f):
    """Fyrens svepande sken. f 0..7"""
    lx, ly = LH
    if f is None:
        return
    sky_cols = {N1, N2, N3}

    def wedge(ang, length, spread, col, pw):
        ca, sa = math.cos(ang), math.sin(ang)
        for y in range(ly - 22, ly + 14):
            for x in range(lx - 20, lx + 62):
                dx, dy = x - lx, y - ly
                t = dx * ca + dy * sa
                if t <= 1 or t > length:
                    continue
                s = abs(-dx * sa + dy * ca)
                wdt = 1.0 + t * spread
                if s > wdt:
                    continue
                lv = int(16 * pw * (1 - t / length) * (1 - 0.6 * s / wdt) / 2) * 2
                if bay(x, y) < lv and c.g(x, y) in sky_cols:
                    c.px(x, y, col)
    if f == 0:
        wedge(-0.10, 62, 0.11, F0, 1.5)
        wedge(-0.10, 40, 0.07, F1, 1.3)
        wedge(-0.10, 16, 0.05, F2, 1.2)
    elif f == 1:
        wedge(0.03, 48, 0.17, F0, 1.5)
        wedge(0.03, 30, 0.11, F1, 1.3)
        wedge(0.03, 12, 0.08, F2, 1.2)
    elif f == 2:
        wedge(0.12, 30, 0.32, F0, 1.5)
        wedge(0.12, 18, 0.26, F1, 1.4)
    elif f == 3:       # rakt mot oss: blixt
        c.glow(lx, ly, 17, F0, power=1.4, only=sky_cols)
        c.glow(lx, ly, 11, F1, power=1.4, only=sky_cols | {F0})
        c.glow(lx, ly, 6, F3, power=1.5, only=sky_cols | {F0, F1})
    elif f == 4:
        wedge(math.pi - 0.14, 17, 0.32, F0, 1.5)
        wedge(math.pi - 0.14, 10, 0.26, F1, 1.4)
    elif f == 5:
        wedge(math.pi + 0.05, 17, 0.17, F0, 1.4)
        wedge(math.pi + 0.05, 9, 0.1, F1, 1.2)
    # 6, 7: skenet pekar bort


def far(c, st):
    lx, ly = LH
    # hav
    c.rect(0, 168, 90, 183, N2)
    c.hl(0, 90, 168, N3)
    for (y, x0, x1, col) in ((169, 38, 55, F1), (170, 42, 51, F3), (171, 36, 46, F0), (171, 50, 58, F0),
                             (172, 41, 53, F1), (173, 44, 49, F0), (174, 38, 44, N3), (174, 48, 57, F0),
                             (176, 42, 52, N3), (178, 45, 50, F0), (179, 36, 42, N3), (173, 60, 70, N3),
                             (175, 6, 18, N3), (177, 60, 74, N3), (171, 70, 82, N3), (180, 8, 22, N3),
                             (176, 22, 30, N3), (172, 2, 10, N3)):
        c.hl(x0, x1, y, col)
    # udden med fyren
    hd = [(168, 0, 50), (167, 0, 47), (166, 0, 45), (165, 0, 44), (164, 2, 42), (163, 8, 40), (162, 14, 39),
          (161, 20, 38), (160, 24, 37)]
    for (y, x0, x1) in hd:
        c.hl(x0, x1, y, N1 if y > 163 else N2)
    c.hl(25, 36, 160, N3)
    # fyrtornet
    for y in range(138, 161):
        t = (y - 138) / 22.0
        xa = lx - 2 - int(t * 1.6)
        xb = lx + 2 + int(t * 1.6)
        band = (y - 138) // 5 % 2 == 1
        for x in range(xa, xb + 1):
            lit = x <= xa + 1
            col = (N2 if not lit else N3) if band else (F0 if not lit else F2)
            if x == xb:
                col = N2 if not band else N1
            c.px(x, y, col)
    c.hl(lx - 4, lx + 4, 137, N1)          # galleri
    c.hl(lx - 4, lx + 4, 136, N1)
    c.px(lx - 4, 135, N1)
    c.px(lx + 4, 135, N1)
    on = st.get('beam') not in (6, 7)
    c.rect(lx - 2, 131, lx + 2, 135, G2 if on else G3)       # lamprum
    c.rect(lx - 1, 132, lx + 1, 134, G1 if on else G2)
    if st.get('beam') in (2, 3, 4):
        c.rect(lx - 1, 132, lx + 1, 134, G0)
        c.px(lx, 133, WH0)
    c.vl(lx - 3, 131, 135, N1)
    c.vl(lx + 3, 131, 135, N1)
    c.hl(lx - 3, lx + 3, 130, N1)          # hatt
    c.hl(lx - 2, lx + 2, 129, N1)
    c.hl(lx - 1, lx + 1, 128, N1)
    c.px(lx, 127, N1)
    c.px(lx, 126, N1)
    c.px(lx - 2, 129, N3)
    c.px(lx - 3, 130, N3)
    # fjarran stad pa andra sidan viken
    roofs = [(53, 162, 6, 3), (60, 160, 7, 4), (68, 163, 5, 2), (73, 159, 8, 4), (81, 161, 6, 3)]
    for (x, yt, w, rh) in roofs:
        c.rect(x, yt + rh, x + w - 1, 168, N2)
        for i in range(rh):
            c.hl(x + (rh - 1 - i), x + w - 1 - (rh - 1 - i), yt + i, N2)
    for (x, y, col) in ((56, 165, G3), (63, 164, G3), (84, 165, G4), (76, 164, G4)):
        c.px(x, y, col)
    c.rect(52, 166, 90, 168, N2)
    # skutor: skrov + master + ra + vant
    for (mx, top, hull) in ((47, 132, 7), (58, 124, 10), (72, 129, 9)):
        c.vl(mx, top, 170, N1)
        c.hl(mx - 4, mx + 4, top + 7, N1)
        c.hl(mx - 5, mx + 5, top + 16, N1)
        if top < 130:
            c.hl(mx - 3, mx + 3, top + 3, N1)
        c.px(mx + 1, top, N1)            # vimpel
        c.px(mx + 2, top + 1, N1)
        # vant (tunn sned lina, varannan pixel)
        for k in range(0, 170 - top - 8):
            if k % 2 == 0:
                c.px(mx - 1 - k // 5, top + 8 + k, N1)
                c.px(mx + 1 + k // 5, top + 8 + k, N1)
        c.hl(mx - hull, mx + hull, 170, N1)
        c.hl(mx - hull + 1, mx + hull - 1, 171, N1)
        c.hl(mx - hull + 2, mx + hull - 3, 172, N0)
    # beslagna segel pa raerna
    for (x0, x1, y) in ((55, 61, 139), (70, 74, 144)):
        c.hl(x0, x1, y, N3)
    # dimma pa vattnet
    c.dith(0, 160, 90, 163, F0, 2)
    c.dith(0, 164, 90, 167, F0, 4)
    c.dith(0, 168, 90, 169, F0, 6)
    c.dith(22, 170, 90, 172, F0, 2)
    # fyrens lampa (alltid lite glod)
    c.glow(lx, ly, 6, G3, power=0.9, only={N1, N2, N3, F0})


def smoke(c, f):
    if f is None:
        return
    sk = {N0, N1, N2, N3}
    for i in range(5):
        u = i + f / 6.0
        y = 79 - u * 10.5
        x = 203 + u * 3.0 + (0.0, 1.5, 3.0, 1.5, 0.0, -1.0)[int(u * 2) % 6] * 0.5
        r = 2.0 + u * 1.15
        solid = u < 2.2
        lv = 16 if solid else max(0, int((14 - (u - 2.2) * 4.6) / 2) * 2)
        if lv <= 4:
            continue
        body = N3 if u < 3.4 else N2
        if u < 1:
            body = F0 if False else N3
        for yy in range(int(y - r) - 1, int(y + r) + 2):
            for xx in range(int(x - r * 1.3) - 1, int(x + r * 1.3) + 2):
                dx = (xx - x) / (r * 1.3)
                dy = (yy - y) / r
                d = dx * dx + dy * dy
                if d > 1 or c.g(xx, yy) not in sk:
                    continue
                edge = d > 0.55
                if (edge and not solid and bay(xx, yy) >= lv - 4) or bay(xx, yy) >= lv:
                    continue
                col = body
                if (dx + dy * 1.4) < -0.75 and u < 3.0:
                    col = F0          # manbelyst kant uppe till vanster
                elif (dx + dy * 1.4) > 0.7 and solid:
                    col = N2
                c.px(xx, yy, col)


def seawall(c):
    # lag kajmur framfor hamnutsikten
    c.rect(0, 184, 87, 191, N2)
    c.hl(0, 87, 183, F0)
    c.hl(0, 87, 184, N3)
    for x in range(0, 88):
        if x % 14 == 6:
            c.px(x, 183, N3)
    for row, y in enumerate((187, 190)):
        c.hl(0, 87, y, N1)
    for x in range(0, 88):
        if (x % 12) == 3:
            c.vl(x, 185, 186, N1)
        if (x % 12) == 9:
            c.vl(x, 188, 189, N1)
    # pollare med kattig: Blot sitter pa muren
    c.rect(70, 178, 74, 183, N1)
    c.hl(69, 75, 177, N1)
    c.hl(70, 74, 176, N1)
    c.px(70, 176, F0)
    c.px(69, 177, F0)
    c.vl(70, 178, 182, N3)


CAT = [
    "..n...n......",
    "..nn.nn......",
    "..nnnnn......",
    "..nynyn......",
    "..nnnnn......",
    "...nnnn......",
    "...nnnnn.....",
    "..nnnnnnn....",
    "..nnnnnnn....",
    "..nnnnnnnn...",
    "..nwnnnnnn...",
]


def cat(c, f):
    x, y = 36, 172
    spr(c, x, y, CAT, {'n': N0, 'y': G2, 'w': WH1})
    c.px(x + 2, y, N3)       # manljus pa orat
    c.px(x + 2, y + 6, N3)
    tails = [((10, 10), (11, 10), (12, 9), (13, 8), (13, 7)),
             ((10, 10), (11, 10), (12, 10), (13, 9), (14, 8)),
             ((10, 10), (11, 10), (12, 10), (13, 10), (14, 10)),
             ((10, 10), (11, 10), (12, 10), (13, 9), (14, 8))][(f or 0) % 4]
    for dx, dy in tails:
        c.px(x + dx, y + dy, N0)


def neighbour(c):
    x0 = 236
    c.rect(x0, 112, 263, 191, N2)
    # tak
    tiles(c, x0, 92, 263, 111, ramp=(N0, N1, N2))
    c.hl(x0, 263, 112, N0)
    c.hl(x0, 263, 113, N1)
    # korsvirke i morker
    for y in (114, 148, 151):
        c.hl(x0, 263, y, N1)
    c.hl(x0, 263, 149, N0)
    c.hl(x0, 263, 150, N0)
    for x in (241, 252, 262):
        c.vl(x, 114, 191, N1)
    c.line(242, 147, 251, 116, N1)
    window(c, 244, 124, 8, 14, cols=1, rows=2, lit=False, sill=N3)
    window(c, 254, 160, 9, 16, cols=1, rows=2, lit=True, curtains=False, dim=True, frame=(N1, N0), sill=N3)
    c.rect(243, 166, 250, 191, N0)
    c.rect(244, 168, 249, 191, N1)
    c.rect(x0, 186, 263, 191, N1)
    c.hl(x0, 263, 186, N3)


def sign(c, sw):
    """Skylten med fjaderpenna. sw = skjuv -2..2 (gungning)."""
    px_, py_ = 70, 134            # upphangningens mitt
    # arm (jarn) fran gavelns vanstra stolpe
    c.hl(56, 86, 132, N0)
    c.hl(57, 86, 133, N1)
    c.px(55, 131, N0)
    c.px(54, 130, N0)
    c.px(54, 129, N0)
    c.px(55, 128, N0)
    c.px(56, 129, N0)
    c.hl(57, 85, 131, F0)         # manljus pa armen
    # strava med kroll
    for k in range(10):
        c.px(86 - k, 144 - k, N0)
        c.px(85 - k, 144 - k, N1)
    c.px(76, 134, N0)

    def sx(y):
        return int(round(sw * (y - py_) / 26.0))
    bx, by, bw, bh = 59, 139, 23, 25
    # kedjor
    for cx in (63, 77):
        for y in range(134, 139):
            c.px(cx + sx(y), y, N0 if y % 2 == 0 else N3)
    # brada
    for j in range(bh):
        y = by + j
        inset = 0
        if j >= bh - 6:
            inset = (j - (bh - 7)) * 2 - 1
        xa, xb = bx + inset, bx + bw - 1 - inset
        o = sx(y)
        for x in range(xa, xb + 1):
            e = min(x - xa, xb - x, j, (bh - 1 - j) if inset == 0 else 99)
            if inset > 0:
                e = min(x - xa, xb - x)
            if e == 0 or (inset > 0 and e <= 1):
                col = N0
            elif e == 1 or (inset > 0 and e <= 3):
                col = G1 if (x - xa <= 1 + (2 if inset else 0) or j == 1) else G3
            elif e == 2 and inset == 0:
                col = G3 if (x - xa == 2 or j == 2) else G4
            else:
                col = T2 if (x - xa) + j < 16 else T3
            c.px(x + o, y, col)
    # fjaderpennan
    key = {'w': WH0, 'e': F3, 's': PA2, 'g': G2, 'o': N0}
    for j, row in enumerate(FEATHER):
        y = by + 3 + j
        o = sx(y)
        for i, ch in enumerate(row):
            col = key.get(ch)
            if col is not None:
                c.px(bx + 4 + i + o, y, col)
    # blackplump under pennspetsen
    y = by + 20
    c.px(bx + 6 + sx(y), y, N0)


def inn(c, st):
    L = Light()
    lit_a = st.get('win', 0) not in (6, 7)
    L.add(LAMP[0], LAMP[1], 38, 33, 3.4)

    def cold(x, y):
        v = 1.0
        if y < 151 and x < 158:
            v = 2.0 if x < 112 else (2.0 - (x - 112) / 12.0 if x < 124 else 1.0)
        if x > 212:
            v = max(0.0, v - (x - 212) / 18.0)
        return v
    L.cold_fn = cold

    # ---------- vingens tak ----------
    tiles(c, 150, 102, 237, 117, ramp=(N1, L2, L1), lit_fn=lambda x, y: x < 200,
          moss=((166, 117, 5), (214, 113, 4), (184, 109, 3)))
    c.hl(150, 237, 100, N1)
    c.hl(150, 237, 101, L2)
    for x in range(152, 237, 6):          # nockpannor
        c.px(x, 100, L1)
        c.px(x + 5, 101, N1)
    c.vl(237, 100, 119, N1)
    c.vl(238, 101, 119, N0)
    # takfot / hangranna
    c.hl(156, 238, 118, N0)
    c.hl(156, 238, 119, N2)
    c.hl(156, 238, 120, N0)
    # ---------- skorsten ----------
    cx0, cx1 = 197, 208
    for y in range(87, 104):
        for x in range(cx0, cx1 + 1):
            r = (y - 87) // 3
            rr = (y - 87) % 3
            o = 3 if r % 2 else 0
            if rr == 2 or (x - cx0 + o) % 6 == 5:
                col = N1
            else:
                col = R2 if x < cx0 + 4 else L2
                if x == cx0 and rr == 0:
                    col = R1
            c.px(x, y, col)
    c.hl(cx0 - 1, cx1 + 1, 86, N1)
    c.hl(cx0 - 1, cx1 + 1, 85, N3)
    c.rect(cx0 + 2, 82, cx0 + 4, 84, R2)
    c.rect(cx0 + 7, 82, cx0 + 9, 84, L2)
    c.px(cx0 + 2, 82, R1)
    c.hl(cx0 + 2, cx0 + 4, 81, N1)
    c.hl(cx0 + 7, cx0 + 9, 81, N1)
    c.hl(cx0 - 1, cx1 + 1, 104, N1)

    # ---------- vingens overvaning ----------
    plaster(c, L, 158, 121, 235, 150, top_shadow=3)
    beam_h(c, L, 158, 235, 121, 2)
    for x in (158, 195, 233):
        beam_v(c, L, x, 121, 150, 3)
    # bjalkar runt fonstren + krokta stravor
    beam_h(c, L, 161, 232, 147, 2)
    for x in (163, 190, 192, 199):
        pass
    # knaband i hornen
    for k in range(5):
        c.px(161 + k, 127 - k + 0, L.col('wood', 161, 127, 2)) if False else None
    # fonster A (tands/slacks) och B (morkt med luckor)
    st_a = st.get('win', 0)
    window(c, 166, 127, 22, 19, cols=2, rows=2, lit=lit_a, curtains=True)
    if st_a == 3:                  # nagon gar forbi innanfor (huvud + axlar)
        for (x0, x1, y) in ((175, 178, 132), (174, 179, 133), (174, 179, 134), (174, 179, 135), (175, 178, 136),
                            (176, 177, 137), (173, 180, 138), (172, 181, 139), (171, 182, 140), (171, 182, 141),
                            (171, 182, 142), (171, 182, 143), (171, 182, 144)):
            c.hl(x0, x1, y, W3)
        c.vl(176, 128, 144, W4)
        c.hl(167, 186, 136, W4)
    window(c, 205, 127, 22, 19, cols=2, rows=2, lit=False)
    # luckor pa B
    for (sx0, sx1) in ((200, 204), (227, 231)):
        c.rect(sx0, 127, sx1, 145, T3)
        c.vl(sx0, 127, 145, T2 if sx0 < 210 else GRD)
        c.vl(sx1, 127, 145, N1)
        for y in (130, 134, 138, 142):
            c.hl(sx0 + 1, sx1 - 1, y, GRD)
        c.hl(sx0, sx1, 127, T2)
        c.hl(sx0, sx1, 146, N0)
    # ---------- gavelhusets overvaning ----------
    plaster(c, L, 86, 121, 157, 150, top_shadow=2)
    for x in (86, 155):
        beam_v(c, L, x, 121, 150, 3)
    beam_v(c, L, 104, 124, 150, 2)
    beam_v(c, L, 138, 124, 150, 2)
    beam_d(c, L, 89, 150, 101, 126, 3)
    beam_d(c, L, 152, 150, 140, 126, 3)
    beam_h(c, L, 106, 137, 147, 2)
    window(c, 109, 126, 26, 20, cols=3, rows=2, lit=True, curtains=True)
    # blomlada under gavelfonstret
    c.rect(109, 147, 134, 149, W3)
    c.hl(109, 134, 147, W2)
    for i, x in enumerate(range(110, 134, 3)):
        c.px(x, 146, GR0)
        c.px(x + 1, 146, GR1 if i % 2 else GR0)
        c.px(x + 1, 145, R0 if i % 3 == 0 else (R3 if i % 3 == 1 else GR1))

    # ---------- gavelspetsen ----------
    def half(y):
        return 1 + (y - 92) * 37.0 / 28.0

    def tri(x, y):
        hw = half(y)
        return 121.5 - hw <= x <= 121.5 + hw
    for y in range(92, 121):
        for x in range(82, 162):
            if tri(x, y):
                c.px(x, y, L.col('plaster', x, y, 2 if (y - 92) > (abs(x - 121.5)) * 0.757 + 5 else 1))
    beam_h(c, L, 86, 157, 121, 3)
    # hanbjalke, kungsstolpe ovanfor, solfjaderstravor nedanfor
    hw = int(half(106))
    beam_h(c, L, 122 - hw + 1, 121 + hw - 1, 105, 2)
    beam_v(c, L, 120, 95, 104, 3)
    for k in range(14):                    # stravor ut mot takfoten
        y = 120 - k
        xl = 106 - int(k * 0.9)
        xr = 136 + int(k * 0.9)
        if tri(xl - 1, y):
            c.px(xl, y, L.col('wood', xl, y, 3))
            c.px(xl + 1, y, L.col('wood', xl + 1, y, 2))
        if tri(xr + 2, y):
            c.px(xr, y, L.col('wood', xr, y, 3))
            c.px(xr + 1, y, L.col('wood', xr + 1, y, 1))
    beam_v(c, L, 107, 107, 120, 2)
    beam_v(c, L, 135, 107, 120, 2)
    # vindsfonster (morkt, manglimt)
    c.rect(115, 108, 128, 119, N0)
    c.rect(116, 109, 127, 118, N1)
    c.hl(115, 128, 108, N2)
    c.vl(121, 109, 118, N0)
    c.vl(122, 109, 118, N0)
    c.hl(116, 127, 113, N0)
    for (x, y, col) in ((117, 110, F0), (118, 110, N3), (117, 111, N3), (124, 115, N2), (125, 114, N2),
                        (126, 115, N2), (118, 116, N2), (119, 115, N2)):
        c.px(x, y, col)
    c.hl(114, 129, 120, F0)
    # takkant med tegel (vanster manbelyst, hoger i skugga)
    for y in range(88, 122):
        hw2 = half(y + 3)
        xl = int(round(121.5 - hw2))
        xr = int(round(121.5 + hw2))
        notch = (y % 4 == 3)
        for i in range(5):
            c.px(xl - 1 + i, y, ((L1 if not notch else N1), L1 if i == 1 and not notch else L2, L2, N1, N0)[i])
            c.px(xr + 1 - i, y, ((N0 if not notch else N0), N1 if notch else L2, N2, N1, N0)[i])
    c.rect(120, 87, 123, 89, L2)
    c.hl(120, 122, 87, L1)
    c.vl(123, 87, 89, N1)
    # spira
    c.vl(121, 79, 85, N2)
    c.vl(122, 79, 85, N0)
    c.rect(120, 82, 123, 83, N2)
    c.px(120, 82, F0)
    c.px(121, 78, F0)
    c.px(121, 79, N3)

    extras_roof(c, st)
    # putsskador: blottat tegel och sprickor (placerade)
    for pts in (((148, 127), (149, 128), (149, 129), (150, 130), (150, 131)),
                ((163, 141), (163, 142), (164, 143), (164, 144)),
                ((221, 160), (222, 161), (222, 162))):
        for (x, y) in pts:
            c.px(x, y, L.col('plaster', x, y, 1))
    # ---------- utkragning (jetty) ----------
    for x in range(84, 238):
        c.px(x, 151, L.col('wood', x, 151, 3))
        c.px(x, 152, L.col('wood', x, 152, 2))
        c.px(x, 153, L.col('wood', x, 153, 1))
        c.px(x, 154, N0)
    for x in range(88, 236, 9):           # bjalkandar
        c.px(x, 152, N0)
        c.px(x + 1, 152, L.col('wood', x, 152, 3))
        c.px(x, 153, N0)

    # ---------- bottenvaning ----------
    plaster(c, L, 86, 155, 235, 191, top_shadow=3)
    for x in (86, 155, 233):
        beam_v(c, L, x, 155, 191, 3)
    beam_v(c, L, 209, 155, 183, 3)
    # kryss-fack ovanfor tunnan
    beam_h(c, L, 212, 232, 168, 2)
    beam_d(c, L, 212, 157, 230, 167, 2)
    beam_d(c, L, 230, 157, 212, 167, 2)
    # stensockel
    for y in range(184, 192):
        for x in range(86, 236):
            r = (y - 184) // 4
            o = 6 if r else 0
            if y in (187, 191) or (x + o) % 12 == 0:
                sh = 1
            elif y in (184, 188):
                sh = 3
            else:
                sh = 2
            c.px(x, y, L.col('stone', x, y, sh))
    # stort fonster med blyrutor
    window(c, 164, 159, 43, 23, cols=4, rows=2, lit=True, curtains=True, hot=(0.5, 0.8))
    # silhuetter i skankrummet: flaskor och ett ljus pa fonsterbradan
    for (x0, x1, y0) in ((174, 175, 174), (178, 180, 172), (192, 193, 175)):
        c.rect(x0, y0, x1, 180, W3)
        c.px(x0, y0 - 1, W3)
    c.vl(179, 169, 171, W3)
    c.rect(186, 177, 187, 180, WH0)
    c.px(186, 175, G0)
    c.px(186, 176, WH0)
    c.hl(165, 205, 170, W4)
    # blomlada
    c.rect(164, 183, 206, 186, W3)
    c.hl(164, 206, 183, W1)
    c.hl(164, 206, 186, W4)
    for i, x in enumerate(range(165, 205, 4)):
        c.px(x, 182, GR0)
        c.px(x + 1, 182, GR1)
        c.px(x + 2, 182, GR0)
        c.px(x + 1, 181, (R0, G1, R3, GR1)[i % 4])
        if i % 2 == 0:
            c.px(x + 2, 181, GR1)
    # litet fonster vanster om dorren
    window(c, 91, 164, 12, 15, cols=2, rows=2, lit=True, curtains=False)

    # ---------- dorren ----------
    dx0, dx1 = 110, 133
    arch = {158: 8, 159: 5, 160: 3, 161: 2, 162: 1, 163: 1}

    def in_door(x, y):
        if y < 158 or y > 189:
            return False
        ins = arch.get(y, 0)
        return dx0 + ins <= x <= dx1 - ins
    # stenomfattning
    for y in range(155, 190):
        for x in range(dx0 - 3, dx1 + 4):
            if in_door(x, y):
                continue
            sh = 2
            if y == 155 or x == dx0 - 3:
                sh = 3
            if y >= 164 and (y - 164) % 6 == 5:
                sh = 0                       # fogar i posterna
            if y < 164 and (x in (113, 117, 126, 130) or (x in (120, 123))):
                sh = 0                       # valvstenar + slutsten
            if x == dx1 + 3:
                sh = 1
            c.px(x, y, L.col('stone', x, y, sh, thr=0.5))
    c.hl(121, 122, 156, L.col('stone', 121, 156, 3, thr=0.5))
    # dorrblad: fyra plankor, lyktan lyser fran hoger
    for y in range(158, 190):
        for x in range(dx0, dx1 + 1):
            if not in_door(x, y):
                continue
            rel = x - dx0
            p = rel // 6
            ramp = ((W4, W3, W2, W1), (W4, W3, W2, W1), (W3, W2, W1, W0), (W3, W2, W1, W0))[p]
            if rel % 6 == 5:
                col = ramp[0]
            elif rel % 6 == 0:
                col = ramp[3]
            elif rel % 6 == 4:
                col = ramp[1]
            else:
                col = ramp[2]
            ins = arch.get(y, 0)
            if not in_door(x, y - 1) or not in_door(x, y - 2):
                col = W4                     # skugga under valvet
            if not in_door(x - 1, y) or not in_door(x + 1, y):
                col = N0
            if not in_door(x, y - 1):
                col = N0
            c.px(x, y, col)
    # adring: nagra korta streck per planka
    for (x, y0, y1) in ((113, 170, 176), (119, 178, 184), (126, 164, 169), (131, 181, 186), (125, 180, 183),
                        (114, 181, 185)):
        c.vl(x, y0, y1, W3 if x < 122 else W2)
    # sparkplat
    c.hl(dx0 + 1, dx1 - 1, 187, N1)
    c.hl(dx0 + 1, dx1 - 1, 188, N0)
    c.hl(dx0 + 1, dx1 - 1, 186, N3)
    for x in (113, 119, 125, 131):
        c.px(x, 187, F0)
    # gangjarn
    for y in (166, 180):
        c.hl(dx0 + 1, dx0 + 9, y, N0)
        c.hl(dx0 + 1, dx0 + 8, y + 1, N1)
        c.px(dx0 + 10, y + 1, N0)
        c.px(dx0 + 10, y - 1, N0)
        c.px(dx0 + 2, y, N3)
        c.px(dx0 + 6, y, N3)
    # gallerlucka med varmt ljus
    c.rect(118, 167, 125, 174, N0)
    c.rect(119, 168, 124, 173, G2)
    c.rect(119, 169, 124, 172, G1)
    c.vl(121, 168, 173, N0)
    c.vl(123, 168, 173, N0)
    c.px(120, 170, G0)
    # dorring i massing
    c.px(129, 176, G4)
    c.px(128, 177, G1)
    c.px(130, 177, G2)
    c.px(128, 178, G2)
    c.px(130, 178, G3)
    c.px(129, 179, G3)
    c.px(129, 175, G1)
    # trappsteg
    for x in range(105, 139):
        c.px(x, 190, L.col('stone', x, 190, 3, thr=0.5))
        c.px(x, 191, L.col('stone', x, 191, 2, thr=0.5))
        c.px(x, 192, L.col('stone', x, 192, 1, thr=0.5))
        c.px(x, 193, N0)
    c.px(105, 190, N0)
    c.px(138, 190, N0)
    for x in (116, 128):
        c.px(x, 191, L.col('stone', x, 191, 0, thr=0.5))
        c.px(x, 192, L.col('stone', x, 192, 0, thr=0.5))

    # ---------- lyktan ----------
    wall_lantern(c, 139, 162, flame=st.get('flame', 0))
    c.glow(LAMP[0], LAMP[1], 9, G1, power=0.8,
           only=set(MAT['plaster'][1][1]) | set(MAT['plaster'][1][2]) | set(MAT['plaster'][1][0]))

    # ---------- bank + tunna ----------
    for x in range(139, 154):
        c.px(x, 181, L.col('plank', x, 181, 3))
        c.px(x, 182, L.col('plank', x, 182, 2))
        c.px(x, 183, N0)
    for x in (140, 141, 151, 152):
        for y in range(184, 192):
            c.px(x, y, L.col('plank', x, y, 2 if x in (140, 151) else 1))
    c.hl(142, 150, 186, L.col('plank', 146, 186, 1))
    barrel(c, 214, 172, 15, 19, lit=1)
    # liten lykta? nej: en kvast lutad mot vaggen
    for k in range(18):
        c.px(232 - k // 6, 172 + k, W2)
    for (x0, x1, y) in ((228, 231, 187), (227, 232, 188), (227, 232, 189), (226, 232, 190), (226, 233, 191)):
        c.hl(x0, x1, y, PA3)
        c.px(x0 + 1, y, PA4)
        c.px(x1 - 1, y, PA4)
    return L


def extras_roof(c, st):
    # takkupa med litet tant fonster
    c.rect(170, 106, 185, 117, F0)
    c.rect(170, 106, 185, 107, N3)
    c.vl(170, 106, 117, N1)
    c.vl(185, 106, 117, N1)
    c.rect(173, 108, 182, 116, W4)
    c.rect(174, 109, 181, 115, G2)
    c.rect(175, 111, 180, 115, G1)
    c.rect(177, 113, 178, 115, G0)
    c.vl(177, 109, 115, W4) if False else c.vl(178, 109, 115, W4)
    c.hl(174, 181, 112, W4)
    c.hl(172, 183, 117, F2)
    for k in range(9):                      # kupans lilla sadeltak
        y = 98 + k
        xl, xr = 177 - k - 1, 178 + k + 1
        c.px(xl, y, L1)
        c.px(xl + 1, y, L2)
        c.px(xl + 2, y, N1)
        c.px(xr, y, N1)
        c.px(xr - 1, y, L2)
        c.px(xr - 2, y, N1)
        if k >= 2:
            c.hl(xl + 3, xr - 3, y, F0 if k > 3 else N3)
    c.rect(173, 108, 182, 116, W4)
    c.rect(174, 109, 181, 115, G2)
    c.rect(175, 110, 180, 115, G1)
    c.rect(177, 113, 178, 115, G0)
    c.vl(178, 109, 115, W4)
    c.hl(174, 181, 112, W4)
    c.px(177, 97, L1)
    c.px(178, 97, N1)
    # vindflojel: pil med fjader
    vx = 226
    c.vl(vx, 86, 99, N0)
    c.px(vx - 1, 99, N0)
    c.px(vx + 1, 99, N0)
    c.hl(vx - 7, vx + 7, 89, N0)
    c.px(vx - 8, 89, F0)
    c.px(vx - 6, 88, N0)
    c.px(vx - 6, 90, N0)
    c.px(vx - 7, 88, F0)
    for (dx, dy) in ((5, -1), (6, -1), (7, -2), (6, -2), (5, 1), (6, 1), (7, 2), (8, -1), (8, 1), (6, 2)):
        c.px(vx + dx, 89 + dy, N0)
    c.px(vx + 6, 87, F0)
    c.px(vx, 85, F0)
    c.px(vx, 93, N3)
    c.hl(vx - 2, vx + 2, 94, N0)


def ivy(c):
    # murgrona uppfor hoger horn: klungor av blad (form, inte brus)
    clumps = [(234, 189, 3), (232, 183, 3), (235, 177, 3), (233, 170, 3), (235, 163, 3), (232, 157, 3),
              (234, 150, 3), (231, 145, 2), (235, 141, 3), (232, 135, 2), (234, 129, 2), (228, 153, 2),
              (224, 155, 2), (229, 147, 2), (236, 124, 2)]
    for (cx, cy, r) in clumps:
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
                if k == 0 and (x - cx) + (y - cy) < -r + 1:
                    col = T2
                c.px(x, y, col)


def ground(c):
    Lg = Light()
    Lg.add(142, 198, 56, 30, 3.6)
    Lg.add(186, 196, 44, 18, 2.2)
    Lg.add(97, 195, 18, 9, 1.6)
    Lg.add(258, 194, 12, 6, 1.3)

    def cold(x, y):
        d = (y - G) / 108.0
        return max(0.0, min(2.0, 1.6 - d * 2.0))
    Lg.cold_fn = cold

    def sheen(x, y):
        d = y - G
        mxs = 44 + d * 0.22
        return max(0.0, 1 - abs(x - mxs) / (10.0 + d * 0.10)) * max(0.0, 1 - d / 70.0) * 0.95

    def refl(x, y):
        d = y - G
        v = 0.0
        if d < 50:
            v = max(v, max(0.0, 1 - abs(x - 142) / (5.0 + d * 0.06)) * (1 - d / 50.0) * 1.1)
        if d < 26 and 166 <= x <= 204 and (x - 166) % 10 not in (9, 0):
            v = max(v, 0.6 * (1 - d / 26.0))
        if d < 20 and 92 <= x <= 101:
            v = max(v, 0.5 * (1 - d / 20.0))
        if d < 14 and 254 <= x <= 262:
            v = max(v, 0.4 * (1 - d / 14.0))
        return v
    cobbles(c, Lg, G, Hh - 1, GXC, h0=2.7, grow=0.22, ratio=1.5, refl=refl, sheen=sheen, soft_far=True)
    # skuggor intill vaggen
    for (x0, x1) in ((213, 230), (139, 153)):
        for x in range(x0, x1 + 1):
            if bay(x, G) < 12:
                c.px(x, G, N0)
            if bay(x, G + 1) < 6:
                c.px(x + 1, G + 1, N0)
    c.hl(0, 87, G, N0)
    c.hl(236, 263, G, N0)


def render(st=None):
    st = st or {}
    c = Cv(W, Hh, N0)
    sky(c)
    moon_clouds(c)
    beam(c, st.get('beam', 0))
    smoke(c, st.get('smoke', 0))
    far(c, st)
    seawall(c)
    cat(c, st.get('cat', 0))
    neighbour(c)
    inn(c, st)
    ivy(c)
    ground(c)
    # trappsteget ritas om ovanpa marken
    sign(c, st.get('sign', 0))
    return c


ANIMS = [
    # namn, x, y, fw, fh, n, fps, state-nyckel, varden
    ('title_sign', 52, 126, 36, 40, 8, 6, 'sign', [0, 1, 2, 1, 0, -1, -2, -1]),
    ('title_flame', 133, 153, 18, 22, 4, 7, 'flame', [0, 1, 2, 3]),
    ('title_smoke', 186, 20, 48, 62, 6, 4, 'smoke', [0, 1, 2, 3, 4, 5]),
    ('title_beam', 0, 110, 80, 40, 8, 4, 'beam', [0, 1, 2, 3, 4, 5, 6, 7]),
    ('title_window', 166, 127, 22, 19, 8, 1, 'win', [0, 1, 2, 3, 4, 5, 6, 7]),
    ('title_cat', 44, 176, 10, 8, 4, 3, 'cat', [0, 1, 2, 1]),
]
BASE = {'sign': 0, 'flame': 0, 'smoke': None, 'beam': 7, 'win': 0, 'cat': 0}


def build():
    base = render(dict(BASE))
    save(base.im, 'title.png')
    anims = []
    for (name, x, y, fw, fh, n, fps, key, vals) in ANIMS:
        frames = []
        for v in vals:
            st = dict(BASE)
            st[key] = v
            frames.append(render(st).crop(x, y, fw, fh))
        save(strip(frames), name + '.png')
        anims.append({"file": "scenes/%s.png" % name, "x": x, "y": y, "fw": fw, "fh": fh, "n": n, "fps": fps})
    entry = {
        "file": "scenes/title.png", "w": W, "h": Hh, "outdoor": True,
        "door": {"x": 121, "y": 196},
        "fixtures": [{"id": "door", "x": 107, "y": 156, "w": 30, "h": 37},
                     {"id": "window", "x": 164, "y": 159, "w": 43, "h": 23},
                     {"id": "lamp", "x": 135, "y": 156, "w": 14, "h": 18},
                     {"id": "barrel", "x": 213, "y": 171, "w": 17, "h": 21}],
        "lights": [{"x": LAMP[0], "y": LAMP[1], "r": 30, "c": "#f2b134"},
                   {"x": 185, "y": 172, "r": 22, "c": "#ffd98a"},
                   {"x": 121, "y": 137, "r": 16, "c": "#ffd98a"},
                   {"x": LH[0], "y": LH[1], "r": 10, "c": "#ffd98a"}],
        "anims": anims,
    }
    return entry, base


if __name__ == '__main__':
    import sys
    st = dict(BASE)
    st.update({'smoke': 2, 'beam': 0})
    c = render(st)
    preview(c.im, 'a2_title.png', 3)
    preview(c.im.crop((40, 84, 250, 214)), 'a2_title_zoom.png', 6)
    print('ok')
