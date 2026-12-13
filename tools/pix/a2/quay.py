# -*- coding: utf-8 -*-
"""Kajen. 264 x 136."""
import math
from lib import *
from parts import *

W, Hh = 264, 136
G = 100          # kajdackets forsta rad
HOR = 62         # horisont
LAMP = (170, 102)
LHT = 54
LHX = 232        # fyren


def lamp_center():
    return (LAMP[0], LAMP[1] - LHT + 7)


def sky(c):
    bands(c, 0, W - 1, [(0, N0, 0), (6, N1, 10), (26, N2, 14), (46, N3, 12)], y1=HOR)
    for (x, y, col) in ((108, 5, F0), (140, 12, F0), (250, 8, F1), (214, 4, F0), (128, 24, N3), (258, 26, N3)):
        c.px(x, y, col)
    # mane i dimma
    c.glow(196, 18, 22, N2, power=1.0, only={N0, N1})
    c.glow(196, 18, 14, N3, power=1.1, only={N0, N1, N2})
    for y in range(12, 25):
        for x in range(190, 203):
            d = ((x - 196) ** 2 + (y - 18) ** 2) ** 0.5
            if d <= 5.6:
                c.px(x, y, F3 if d < 3.6 else (F2 if d < 4.8 or bay(x, y) < 8 else F1))
    cloud(c, [(19, 184, 204), (20, 180, 212), (21, 186, 206)], N3, rim=F0)
    cloud(c, [(33, 120, 160), (34, 112, 170), (35, 124, 158)], N2)
    cloud(c, [(42, 206, 263), (43, 198, 263)], N3)
    # dimbank vid horisonten
    c.dith(0, 50, W - 1, 55, F0, 2)
    c.dith(0, 56, W - 1, HOR, F0, 4)


def far(c, st):
    # udde + fyr
    for (y, x0) in ((61, 200), (60, 204), (59, 208), (58, 214), (57, 220), (56, 224)):
        c.hl(x0, W - 1, y, N2)
    c.rect(196, 62, W - 1, 63, N2)
    for y in range(36, 57):
        t = (y - 36) / 20.0
        xa = LHX - 2 - int(t * 1.8)
        xb = LHX + 2 + int(t * 1.8)
        band = (y - 36) // 5 % 2 == 1
        for x in range(xa, xb + 1):
            col = (N2 if band else F1)
            if x <= xa + 1:
                col = N3 if band else F3
            if x == xb:
                col = N1 if band else F0
            c.px(x, y, col)
    c.hl(LHX - 4, LHX + 4, 35, N1)
    c.hl(LHX - 4, LHX + 4, 34, N1)
    c.rect(LHX - 2, 29, LHX + 2, 33, G2)
    c.rect(LHX - 1, 30, LHX + 1, 32, G0)
    c.vl(LHX - 3, 29, 33, N1)
    c.vl(LHX + 3, 29, 33, N1)
    for k in range(4):
        c.hl(LHX - 3 + k, LHX + 3 - k, 28 - k, N1)
    c.px(LHX, 24, N1)
    c.glow(LHX, 31, 9, G3, power=0.9, only={N1, N2, N3, F0})
    # svepande sken at vanster (fast i bakgrunden, lagmalt)
    for k in range(4, 46):
        wdt = 1 + k // 9
        for j in range(-wdt, wdt + 1):
            x, y = LHX - k, 31 - k // 12 + j
            if bay(x, y) < 8 - k // 7 and c.g(x, y) in (N1, N2, N3):
                c.px(x, y, F0)
    # fjarran skutor i dimman
    for (mx, top, hw) in ((112, 40, 7), (136, 44, 5)):
        c.vl(mx, top, 60, N3)
        c.hl(mx - 3, mx + 3, top + 6, N3)
        c.hl(mx - 4, mx + 4, top + 12, N3)
        c.hl(mx - hw, mx + hw, 60, N3)
        c.hl(mx - hw + 1, mx + hw - 1, 61, N3)


MOONDASH = [(63, 193, 199), (64, 196, 198), (65, 190, 194), (66, 198, 202), (67, 194, 200), (68, 189, 191),
            (69, 196, 203), (70, 192, 196), (71, 201, 204), (72, 188, 194), (73, 196, 201), (74, 191, 193),
            (75, 199, 206), (76, 193, 198), (77, 186, 189), (78, 195, 202), (79, 190, 193), (80, 203, 207),
            (81, 197, 201), (82, 187, 192), (83, 194, 199), (84, 204, 208), (85, 190, 195), (86, 198, 203),
            (96, 186, 190), (97, 196, 203), (98, 191, 194)]


def sea(c, ph):
    c.rect(0, HOR, W - 1, 99, N2)
    c.hl(0, W - 1, HOR, N3)
    c.dith(0, HOR + 1, W - 1, HOR + 3, N3, 6)
    # vagor: korta streck som tatnar/vaxer mot kajen
    for row, y in enumerate(range(HOR + 3, 98, 3)):
        ln = 3 + row
        gap = 11 + row * 3
        off = (row * 7 + ph * (1 + row // 3)) % gap
        for x0_ in range(-gap + off, W, gap):
            xs = x0_ + (hsh(row, (x0_ - off) // gap) % 4)
            c.hl(xs, xs + ln, y, N3)
            c.hl(xs + 1, xs + ln - 2, y - 1, F0 if row > 3 else N3)
            c.hl(xs + 2, xs + ln + 2, y + 1, N1)
    # manstrimma: handlagda, brutna blankstreck (ingen jamn kon)
    for i, (y, x0_, x1_) in enumerate(MOONDASH):
        if (i + ph) % 5 == 0:
            continue                               # nagra streck slocknar i varje ruta
        o = ((i * 3 + ph) % 3) - 1
        for x in range(x0_ + o, x1_ + o + 1):
            inner = (x1_ - x0_) >= 4 and x0_ + o < x < x1_ + o
            c.px(x, y, F2 if inner else F1)
        if (i + ph) % 4 == 1 and x1_ - x0_ >= 3:
            c.px(x0_ + o + 2, y, WH1)
    # lyktans spegling i vattnet
    for y in range(86, 98):
        xo = ((y + ph) % 4) - 1
        for x in range(166 + xo, 174 + xo):
            if (y + ph) % 2 == 0:
                c.px(x, y, G3 if (x + y) % 3 else G2)


def sheer(x):
    """Relingens hojd: hog akter, lagst midskepps, hog for."""
    t = (x - 102) / 64.0
    return int(round(73 - 6 * (2 * t - 1) ** 2 - t * 1.5))


def ship(c):
    """Enmastad fiskekutter med gaffelrigg, forstaven at hoger."""
    MX = 136
    # --- mast och rundhult (bakom skrovet) ---
    c.vl(MX, 5, 74, N0)
    c.vl(MX + 1, 10, 74, W4)
    c.px(MX, 4, N0)
    c.hl(MX - 3, MX + 4, 16, N0)                    # salning
    # gaffel (snett uppat akterut) och bom
    c.line(MX - 1, 24, MX - 24, 13, N0)
    c.line(MX - 1, 25, MX - 24, 14, W3)
    c.hl(MX - 31, MX - 1, 47, N0)
    c.hl(MX - 31, MX - 1, 48, W2)
    c.px(MX - 32, 47, N0)
    # beslaget storsegel pa bommen (ljus rulle med sejsingar)
    for x in range(MX - 29, MX - 1):
        bulge = 1 if (MX - 26) < x < (MX - 4) else 0
        c.px(x, 46, F1)
        c.px(x, 45, F2)
        c.px(x, 44, F3 if bulge else F2)
        if bulge:
            c.px(x, 43, F2)
            c.px(x, 42, N0)
        else:
            c.px(x, 43, N0)
        if (x - MX) % 6 == 0:                       # sejsingar
            for yy in (43, 44, 45, 46):
                c.px(x, yy, N3)
    # dirk fran gaffelnock till bomnock
    c.line(MX - 24, 14, MX - 31, 46, N1)
    # --- staende rigg: fa, tydliga linor ---
    c.line(MX, 6, 180, 62, N0)                      # forstag till peket
    c.line(MX, 17, 166, 65, N0)                     # inre stag till stavhuvudet
    c.line(MX, 6, 103, 66, N0)                      # akterstag
    for sgn in (-1, 1):                             # vant: ett par per sida, fyra vevlingar
        for k in range(0, 54):
            y = 17 + k
            c.px(MX + (0 if sgn < 0 else 1) + sgn * (1 + k // 7), y, N0)
    for k in (14, 24, 34, 44):
        dx = 1 + k // 7
        c.hl(MX - dx, MX + 1 + dx, 17 + k, N1)
    # beslagen fock pa inre staget
    for k in range(4, 22):
        x = MX + int(round(k * 30 / 48.0)) + 9
        y = 17 + int(round((k + 14) * 48 / 48.0))
        c.px(x, y, F1)
        c.px(x - 1, y, F2 if k % 5 else N3)
    # vimpel + ankarlanterna
    for (dx, dy, col) in ((1, 0, R0), (2, 0, R1), (3, 1, R1), (4, 1, R1), (5, 2, R2), (1, 1, R1), (2, 1, R2), (6, 2, R2)):
        c.px(MX + dx, 4 + dy, col)
    c.px(MX + 9, 30, N0)
    c.rect(MX + 8, 31, MX + 10, 33, G2)
    c.px(MX + 9, 32, G0)
    c.hl(MX + 8, MX + 10, 34, N0)
    # peke
    c.line(162, 67, 181, 61, N0)
    c.line(162, 68, 180, 62, W2)
    c.line(168, 72, 180, 63, N1)                    # vaterstag
    # --- kajuta akterut ---
    c.rect(108, 59, 127, 70, W3)
    c.rect(108, 59, 127, 60, W1)
    c.hl(106, 129, 58, F1)
    c.hl(106, 129, 57, F2)
    c.hl(106, 129, 59, N0)
    c.vl(108, 60, 70, W2)
    c.vl(127, 60, 70, W4)
    for wx in (111, 117, 123):
        c.rect(wx - 1, 62, wx + 2, 66, N0)
        c.rect(wx, 63, wx + 1, 65, G2)
        c.px(wx, 63, G0)
    c.rect(120, 51, 122, 56, N1)                    # kaminror
    c.hl(119, 123, 50, N0)
    c.px(120, 52, N3)
    # --- skrov ---
    for x in range(100, 170):
        top = sheer(min(166, max(102, x)))
        bot = 96
        if x > 154:                                  # rundad stav
            bot = 96 - int(round((x - 154) ** 1.75 / 3.4))
        if x < 108:                                  # lutande akterspegel
            bot = 96 - (108 - x) * 2
        if x < 102 or x > 168:
            continue
        for y in range(top, min(96, bot) + 1):
            k = y - top
            lit = x > 146                            # kajlyktans sken pa bogen
            if k == 0:
                col = F3 if x < 132 else (PA1 if lit else F2)     # relingslist
            elif k <= 2:
                col = (PA4 if lit else N3)
            elif k == 3:
                col = PA2 if lit else F1             # ljus rand
            elif k in (4, 5):
                col = R1 if (lit or x < 118) else R2
            elif y >= 93:
                col = T2 if y == 93 else T3          # bottenfarg
            else:
                seam = ((y - top) % 4 == 2)
                col = (W4 if lit else N1) if not seam else (N1 if lit else N0)
                if lit and x > 158 and not seam:
                    col = W3
            c.px(x, y, col)
        c.px(x, top - 1 if False else min(96, bot), N0)
    # konturer: stav och akter
    for x in range(155, 169):
        bot = 96 - int(round((x - 154) ** 1.75 / 3.4))
        c.px(x, max(sheer(min(166, x)), bot), N0)
        c.px(x, max(sheer(min(166, x)), bot - 1), N0)
    for x in range(102, 108):
        c.px(x, 96 - (108 - x) * 2, N0)
        c.px(x, 96 - (108 - x) * 2 - 1, N0)
    c.vl(102, sheer(102), 72, N0)
    c.rect(168, sheer(166) - 1, 169, sheer(166) + 3, N0)        # stavhuvud
    # roder
    c.rect(105, 88, 107, 96, N0)
    c.vl(106, 90, 95, N2)
    # ankare i klyset
    for (dx, dy) in ((0, 0), (0, 1), (0, 2), (0, 3), (-2, 3), (2, 3), (-1, 4), (0, 4), (1, 4), (-1, 0), (1, 0)):
        c.px(160 + dx, sheer(160) + 5 + dy, F1)
    # fendrar (tagvirke) langs sidan
    for fx in (122, 144):
        ty = sheer(fx)
        c.vl(fx, ty + 1, ty + 7, PA4)
        c.rect(fx - 1, ty + 8, fx + 1, ty + 12, PA3)
        c.vl(fx - 1, ty + 8, ty + 12, PA2)
        c.px(fx, ty + 13, PA4)
    # tunna och lador pa dack
    c.rect(130, 66, 133, 71, W2)
    c.vl(130, 66, 71, W1)
    c.hl(130, 133, 68, N1)
    c.rect(141, 67, 147, 71, W3)
    c.hl(141, 147, 67, W1)
    # vattenlinje + morka speglingar
    c.hl(108, 158, 97, N0)
    for x in range(110, 158, 6):
        c.hl(x, x + 2, 98, N1)
        c.px(x + 4, 98, F0)


def rowboat(c, bob):
    x0, y0 = 180, 87 + bob
    rows = [
        "n..........................n",
        "nn........................nn",
        ".nwwwwwwwwwwwwwwwwwwwwwwwwn.",
        ".nbbdbbbbbbdbbbbbbbdbbbbbbn.",
        "..nbbbbbbbbbbbbbbbbbbbbbbn..",
        "..nssssssssssssssssssssssn..",
        "...nssssssssssssssssssssn...",
        "....nnnnnnnnnnnnnnnnnnnn....",
    ]
    spr(c, x0, y0, rows, {'n': N0, 'w': W0, 'b': W2, 'd': W3, 's': W4})
    # toft + aror
    c.hl(x0 + 8, x0 + 11, y0 + 2, PA2)
    c.hl(x0 + 17, x0 + 20, y0 + 2, PA2)
    c.line(x0 + 6, y0 + 1, x0 + 22, y0 - 3, W1)
    c.px(x0 + 23, y0 - 3, PA2)
    c.px(x0 + 24, y0 - 4, PA2)
    c.px(x0 + 23, y0 - 4, PA2)
    # fortojningslina till pollaren
    for k in range(0, 14):
        c.px(x0 + 27 + k // 2 if False else x0 - k // 2, y0 + 1 + (k * k) // 26, PA3) if False else None
    # skvalp runt baten
    for (dx, col) in ((2, F0), (3, F1), (9, F0), (15, F1), (16, F0), (22, F0), (24, F1)):
        c.px(x0 + dx + (bob * (1 if dx % 2 else -1)), 95, col)
    c.hl(x0 + 4, x0 + 23, 96 if bob <= 0 else 96, N0)


def shed(c, L):
    x0, x1 = 0, 98
    # tak
    for y in range(28, 44):
        for x in range(x0, x1 + 4):
            r = (y - 28) // 4
            ry = (y - 28) % 4
            col = L2
            if ry == 3:
                col = N0
            elif (x + r * 5) % 10 == 0:
                col = N1
            elif ry == 0:
                col = L1 if x < 60 else L2
            c.px(x, y, col)
    c.hl(x0, x1 + 3, 27, F0)
    c.hl(x0, x1 + 4, 44, N0)
    c.vl(x1 + 4, 27, 44, N0)
    # plankvagg (liggande panel)
    for y in range(45, 100):
        for x in range(x0, x1 + 1):
            rel = (y - 45) % 6
            sh = 0 if rel == 5 else (3 if rel == 0 else 2)
            if (x + ((y - 45) // 6) * 17) % 38 == 0 and rel != 5:
                sh = 1
            if y < 48:
                sh = max(0, sh - 1)
            c.px(x, y, L.col('plank', x, y, sh))
    c.vl(x1, 45, 99, N0)
    c.vl(x1 - 1, 45, 99, L.col('plank', x1 - 1, 70, 3))
    # dorr
    dx0, dx1 = 26, 46
    c.rect(dx0 - 1, 55, dx1 + 1, 99, N0)
    for y in range(56, 100):
        for x in range(dx0, dx1 + 1):
            rel = (x - dx0) % 7
            c.px(x, y, T3 if rel == 6 else (T1 if rel == 0 and False else T2))
    for y in (60, 93):
        c.rect(dx0, y, dx1, y + 1, T3)
        c.hl(dx0, dx1, y, T1)
    c.rect(dx0 + 5, 64, dx0 + 15, 74, N0)
    c.rect(dx0 + 6, 65, dx0 + 14, 73, G3)
    c.rect(dx0 + 7, 67, dx0 + 13, 73, G2)
    c.vl(dx0 + 10, 65, 73, N0)
    c.px(dx1 - 2, 80, G1)
    c.px(dx1 - 2, 81, G3)
    c.hl(dx0 - 2, dx1 + 2, 54, N3)
    # fonster
    window(c, 54, 52, 15, 14, cols=2, rows=2, lit=True, curtains=False, sill=N3)
    # livboj pa vaggen? nej: vaggplatsen ska vara tom. Ankare-skylt ovanfor dorren (symbol)
    for (dx, dy) in ((0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (-1, 1), (1, 1), (-3, 3), (-2, 4), (-1, 5), (0, 5),
                     (1, 5), (2, 4), (3, 3), (0, -1)):
        c.px(36 + dx, 47 + dy, F1)
    # kranarm (lyftbom) fran taket ut over kajkanten, med block och krok
    c.line(84, 30, 112, 14, N0)
    c.line(84, 31, 112, 15, W2)
    c.line(84, 32, 112, 16, N0)
    c.rect(82, 16, 85, 44, W4)
    c.vl(82, 16, 44, W2)
    c.line(86, 42, 100, 24, N0)             # strava
    c.line(84, 17, 111, 14, N0)             # topplina
    c.rect(110, 13, 113, 18, N1)            # blockskiva
    c.px(111, 14, F0)
    c.vl(111, 19, 40, PA4)                  # lina
    for (dx, dy) in ((0, 41), (0, 42), (-1, 43), (1, 43), (1, 44), (0, 45), (-1, 45), (-2, 44)):
        c.px(111 + dx, dy, F0)              # krok


def bollard(c, x, lit=False):
    a, b, hl = (N1, N0, F0) if not lit else (W4, N0, W1)
    c.rect(x - 2, 91, x + 2, 99, a)
    c.rect(x - 3, 88, x + 3, 90, a)
    c.hl(x - 2, x + 2, 87, a)
    c.px(x - 2, 87, hl)
    c.px(x - 3, 88, hl)
    c.vl(x - 2, 91, 98, N3 if not lit else W2)
    c.hl(x - 3, x + 3, 90, b)
    c.hl(x - 3, x + 3, 100, b)
    # tagvarv
    c.hl(x - 3, x + 3, 93, PA3)
    c.hl(x - 3, x + 3, 95, PA4)
    c.px(x - 3, 94, PA2)


def deck(c, L):
    y = G
    i = 0
    while y < Hh:
        h = int(4 + i * 0.9)
        for yy in range(y, min(Hh, y + h)):
            ry = yy - y
            for x in range(W):
                joint = (x + i * 37) % 58
                if ry == h - 1:
                    sh = 0
                elif ry == 0:
                    sh = 3
                elif joint == 0:
                    sh = 0
                elif joint == 1 and ry < h - 1:
                    sh = 3
                elif ry == h // 2 and (x + i * 11) % 23 < 9 + i:
                    sh = 1                       # adring
                elif ry == h // 2 + 1 and h >= 7 and (x + i * 5) % 31 < 6:
                    sh = 1
                else:
                    sh = 2
                if joint in (3, 55) and ry == 1 and h >= 5:
                    sh = 0                       # spik
                c.px(x, yy, L.col('plank', x, yy, sh))
        y += h
        i += 1
    # kajkant: grov balk
    for x in range(98, W):
        c.px(x, 97, L.col('plank', x, 97, 3))
        c.px(x, 98, L.col('plank', x, 98, 2))
        c.px(x, 99, L.col('plank', x, 99, 0))
        if x % 26 == 4:
            c.px(x, 98, N0)


def fish_crate(c, x, y, w=20):
    crate(c, x, y, w, 10, lit=1)
    c.rect(x + 1, y - 2, x + w - 2, y, B3)
    for k, fx in enumerate(range(x + 2, x + w - 6, 6)):
        for (dx, dy, col) in ((0, -1, F3), (1, -2, F3), (2, -2, WH1), (3, -2, F3), (4, -1, F2), (1, -1, F2), (2, -1, F3),
                              (3, -1, F1), (5, -2, F1), (5, 0, F1), (1, -3, F1)):
            c.px(fx + dx, y + dy + (k % 2), col)
        c.px(fx + 1, y - 2 + (k % 2), N0)


def rope_coil(c, cx, cy):
    for (y, hw, col) in ((0, 7, PA4), (-1, 8, PA3), (-2, 8, PA2), (-3, 7, PA3), (-4, 5, PA2), (-5, 3, PA1)):
        c.hl(cx - hw, cx + hw, cy + y, col)
    c.hl(cx - 4, cx + 3, cy - 2, PA4)
    c.hl(cx - 2, cx + 1, cy - 4, PA4)
    c.hl(cx - 7, cx + 7, cy + 1, N0)
    c.px(cx + 9, cy, PA3)
    c.px(cx + 10, cy + 1, PA3)
    c.px(cx + 11, cy + 1, PA4)


def net_on_wall(c):
    """Fisknat som hanger pa tork pa magasinsvaggen, med glasflotten."""
    c.hl(1, 22, 58, N0)
    for px_ in (2, 12, 21):
        c.px(px_, 57, F0)
    for y in range(59, 92):
        sag = (y - 59)
        for x in range(1, 23):
            edge_l = 1 + sag // 9
            edge_r = 22 - (sag * sag) // 90
            if x < edge_l or x > edge_r:
                continue
            if (x + y) % 4 == 0 or (x - y) % 4 == 0:
                c.px(x, y, PA4 if (x + y) % 8 else PA3)
    for (fx, fy, col) in ((4, 70, T1), (15, 64, T2), (9, 82, T1), (18, 78, T2)):
        c.rect(fx, fy, fx + 2, fy + 2, col)
        c.px(fx, fy, T0)
        c.px(fx + 2, fy + 2, T3)
    # tagrulle pa krok under fonstret
    c.px(61, 70, N0)
    for (y, x0_, x1_) in ((71, 59, 63), (72, 58, 64), (73, 57, 65), (74, 57, 65), (75, 57, 65), (76, 57, 65),
                          (77, 57, 65), (78, 58, 64), (79, 59, 63)):
        c.hl(x0_, x1_, y, PA3)
        c.px(x0_, y, PA2)
        c.px(x1_, y, PA4)
    c.rect(60, 73, 62, 77, None) if False else None
    for y in range(73, 78):
        c.hl(60, 62, y, c.g(50, y))
    c.px(59, 73, PA4)
    c.px(63, 77, PA2)
    c.vl(61, 80, 86, PA3)
    c.px(62, 87, PA4)


def bollard_lantern(c, x, flame=0):
    """Liten handlykta som nagon stallt pa pollaren."""
    y = 79
    c.hl(x - 1, x + 1, y - 3, N0)                  # barbygel
    c.px(x - 2, y - 2, N0)
    c.px(x + 2, y - 2, N0)
    c.hl(x - 2, x + 2, y - 1, N0)
    c.rect(x - 2, y, x + 2, y + 5, G2)
    c.rect(x - 1, y + 1, x + 1, y + 4, G1)
    c.px(x, y + 3, G0)
    c.px(x, y + 2 - (flame % 2), G0)
    c.px(x, y + 4, WH0)
    c.vl(x - 3, y, y + 5, N0)
    c.vl(x + 3, y, y + 5, N0)
    c.hl(x - 3, x + 3, y + 6, N0)
    c.hl(x - 2, x + 2, y + 7, N1)


def piling(c, x, top=84):
    c.rect(x, top, x + 3, 99, W4)
    c.vl(x, top, 99, W2)
    c.vl(x + 3, top, 99, N0)
    c.hl(x, x + 3, top, W1)
    c.hl(x, x + 3, top + 4, PA3)
    c.hl(x, x + 3, top + 5, PA4)


def gull(c, x, y):
    """Sovande mas, (x,y) = fotterna."""
    for (dx, dy, col) in ((0, -1, F3), (1, -1, WH1), (2, -1, WH1), (3, -1, F2), (4, -1, N3), (0, -2, WH1), (1, -2, WH0),
                          (2, -2, WH0), (3, -2, F3), (-1, -3, WH0), (0, -3, WH0), (-2, -3, G2), (-1, -4, WH1)):
        c.px(x + dx, y + dy, col)
    c.px(x - 1, y - 3, N0)


def render(st=None):
    st = st or {}
    ph = st.get('w', 0)
    c = Cv(W, Hh, N0)
    sky(c)
    far(c, st)
    sea(c, ph)
    ship(c)
    rowboat(c, (0, 1, 0, -1)[ph % 4])
    L = Light()
    L.add(54 + 7, 59, 18, 18, 1.6)
    L.cold_fn = lambda x, y: 1.0
    Ld = Light()
    Ld.add(LAMP[0], LAMP[1] + 5, 50, 20, 3.4)
    Ld.add(36, 103, 20, 8, 1.6)
    Ld.add(114, 102, 14, 5, 1.9)
    Ld.cold_fn = lambda x, y: 1.0 if y < G + 20 else max(0.0, 1.0 - (y - G - 20) / 8.0)
    deck(c, Ld)
    shed(c, L)
    # fortojningar
    for (bx, tx, ty) in ((114, 104, 74), (152, 164, 72)):
        n = abs(bx - tx) + 4
        for k in range(n + 1):
            t = k / float(n)
            x = int(round(bx + (tx - bx) * t))
            y = int(round(88 + (ty - 88) * t + 5 * math.sin(t * math.pi)))
            c.px(x, y, PA3)
    bollard(c, 114)
    bollard(c, 152, lit=True)
    bollard_lantern(c, 114, st.get('flame', 0))
    piling(c, 252, 83)
    street_lamp(c, LAMP[0], LAMP[1], LHT, flame=st.get('flame', 0))
    net_on_wall(c)
    gull(c, 16, 27)
    barrel(c, 3, 84, 15, 19, lit=0)
    # lador
    crate(c, 70, 96, 25, 16, lit=0)
    c.hl(70, 94, 112, N0)
    crate(c, 210, 92, 25, 12, lit=1)
    crate(c, 208, 104, 29, 9, lit=1)
    c.hl(208, 236, 113, N0)
    fish_crate(c, 240, 104, 21)
    fish_crate(c, 126, 108, 19)
    crate(c, 144, 105, 13, 9, lit=1)
    c.hl(144, 156, 114, N0)
    rope_coil(c, 60, 122)
    rope_coil(c, 250, 126)
    return c


def build():
    base = render({'w': 0, 'flame': 0})
    save(base.im, 'quay.png')
    anims = []
    fr = [render({'w': f}).crop(98, 62, 110, 37) for f in range(4)]
    save(strip(fr), 'quay_water.png')
    anims.append({"file": "scenes/quay_water.png", "x": 98, "y": 62, "fw": 110, "fh": 37, "n": 4, "fps": 3})
    lx, ly = lamp_center()
    fr = [render({'flame': f}).crop(lx - 3, ly - 5, 7, 10) for f in range(4)]
    save(strip(fr), 'quay_flame.png')
    anims.append({"file": "scenes/quay_flame.png", "x": lx - 3, "y": ly - 5, "fw": 7, "fh": 10, "n": 4, "fps": 7})
    entry = {
        "file": "scenes/quay.png", "w": W, "h": Hh, "outdoor": True,
        "spots": [{"id": "s1", "x": 36, "y": 130, "on": "floor"},
                  {"id": "s2", "x": 108, "y": 126, "on": "floor"},
                  {"id": "s3", "x": 176, "y": 131, "on": "floor"},
                  {"id": "s4", "x": 222, "y": 132, "on": "floor"},
                  {"id": "s5", "x": 82, "y": 96, "on": "table"},
                  {"id": "s6", "x": 222, "y": 92, "on": "table"},
                  {"id": "s7", "x": 82, "y": 70, "on": "wall"}],
        "fixtures": [{"id": "door", "x": 25, "y": 55, "w": 23, "h": 45},
                     {"id": "window", "x": 54, "y": 52, "w": 15, "h": 14},
                     {"id": "lamp", "x": 164, "y": 47, "w": 12, "h": 56},
                     {"id": "rope", "x": 51, "y": 115, "w": 22, "h": 9},
                     {"id": "crate", "x": 208, "y": 92, "w": 29, "h": 22}],
        "lights": [{"x": lamp_center()[0], "y": lamp_center()[1], "r": 30, "c": "#f2b134"},
                   {"x": 61, "y": 59, "r": 12, "c": "#ffd98a"},
                   {"x": 114, "y": 82, "r": 10, "c": "#f2b134"},
                   {"x": LHX, "y": 31, "r": 10, "c": "#ffd98a"}],
        "anims": anims,
    }
    return entry, base
