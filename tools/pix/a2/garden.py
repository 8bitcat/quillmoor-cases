# -*- coding: utf-8 -*-
"""Fennas vaxthus och tradgard. 264 x 136."""
import math
from lib import *
from parts import *

W, Hh = 264, 136
G = 100
GH0, GH1 = 22, 126          # vaxthusets x-grans
GLAMP = (62, 55)            # lampan i vaxthuset
SLAMP = (222, 64)           # bodens lykta (glasets mitt)
YG = H('9bb85a')

PUMPKINS = [(134, 124, 11, 8), (112, 119, 7, 5), (158, 121, 8, 6), (100, 128, 5, 4), (170, 129, 6, 4)]


def back(c):
    bands(c, 0, W - 1, [(0, N0, 0), (8, N1, 10), (34, N2, 14)], y1=G)
    for (x, y, col) in ((12, 5, F0), (150, 7, F1), (178, 16, F0), (204, 5, F0), (140, 22, N3), (256, 30, N3),
                        (166, 30, N3), (8, 18, N3)):
        c.px(x, y, col)
    # mane
    c.glow(236, 15, 20, N2, power=1.0, only={N0, N1})
    c.glow(236, 15, 12, N3, power=1.0, only={N0, N1, N2})
    moon(c, 236, 15, 6)
    # trad bakom muren (dimbla kronor)
    for (cx, cy, rx, ry) in ((150, 40, 16, 13), (170, 34, 13, 12), (186, 44, 14, 10), (8, 36, 14, 14), (254, 46, 14, 10),
                             (136, 48, 10, 8)):
        c.ell(cx, cy, rx, ry, N3)
        c.ell(cx - rx * 0.55, cy - ry * 0.55, rx * 0.5, ry * 0.5, N3)
        c.ell(cx + rx * 0.5, cy - ry * 0.6, rx * 0.45, ry * 0.45, N3)
        c.ell(cx + rx * 0.05, cy - ry * 0.95, rx * 0.4, ry * 0.35, N3)
        c.ell(cx - rx * 0.3, cy - ry * 0.35, rx * 0.55, ry * 0.45, F0, lv=6)
        for k in range(-rx + 3, rx - 2, 5):                 # bladverkets underkant
            c.px(cx + k, cy + ry - 1 - (abs(k) * ry // (rx * 3)), N2)
    c.dith(0, 44, W - 1, 56, F0, 2)
    # stenmur
    for y in range(56, 100):
        for x in range(0, W):
            r = (y - 57) // 6
            o = 7 if r % 2 else 0
            if y == 56:
                col = F0
            elif y == 57:
                col = N3
            elif (y - 57) % 6 == 5 or (x + o) % 14 == 0:
                col = N1
            elif (y - 57) % 6 == 0:
                col = N3
            else:
                col = N2
            c.px(x, y, col)
    for x in range(0, W, 14):
        c.px(x + 3, 56, N3)
    # murgrona pa muren
    for (cx, cy, r) in ((156, 60, 3), (162, 58, 2), (182, 61, 3), (178, 66, 2), (184, 70, 2), (150, 64, 2)):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                d = abs(x - cx) + abs(y - cy)
                if d <= r + (1 if (x + y) % 2 == 0 else 0):
                    k = (x * 3 + y * 5) % 7
                    c.px(x, y, GR0 if (k in (0, 3) and (x - cx) + (y - cy) <= 0) else GRD)


def greenhouse(c, st):
    fl = st.get('lamp', 0)
    lx, ly = GLAMP
    # --- glastak ---
    for y in range(20, 44):
        for x in range(GH0, GH1 + 1):
            col = N3 if y < 32 else N2
            if y >= 32 and abs(x - lx) < 46:
                col = G4 if (abs(x - lx) < 30 or bay(x, y) < 8) else N2
                if abs(x - lx) < 14 and y >= 38:
                    col = G3
            k = (x + y * 2) % 26
            if k in (0, 1) and y < 32:
                col = F0                                    # reflex i glaset
            c.px(x, y, col)
    for x in range(GH0, GH1 + 1, 13):
        c.vl(x, 20, 43, F1)
    c.hl(GH0, GH1, 31, F0)
    c.hl(GH0 - 1, GH1 + 1, 18, F2)
    c.hl(GH0 - 1, GH1 + 1, 19, F0)
    for x in range(GH0 + 6, GH1, 13):                       # krona pa nocken
        c.px(x, 17, F1)
        c.px(x, 16, F2)
        c.px(x - 1, 17, F0)
        c.px(x + 1, 17, F0)
    for x in (GH0, GH1):
        c.vl(x, 13, 18, F1)
        c.px(x, 12, F3)
    c.hl(GH0 - 2, GH1 + 2, 44, F2)
    c.hl(GH0 - 2, GH1 + 2, 45, N1)
    # --- glasvagg, upplyst inifran ---
    for y in range(46, 87):
        for x in range(GH0, GH1 + 1):
            dx = (x - lx) / 46.0
            dy = (y - ly) / 30.0
            d = (dx * dx + dy * dy) ** 0.5
            if d < 0.16:
                col = G0
            elif d < 0.45 or (d < 0.55 and bay(x, y) < 8):
                col = G1
            elif d < 0.95 or (d < 1.1 and bay(x, y) < 8):
                col = G2
            elif d < 1.35 or (d < 1.5 and bay(x, y) < 8):
                col = G3
            else:
                col = G4
            if y >= 82 and bay(x, y) < (y - 80) * 2:        # imma nedtill
                col = PA1 if col in (G1, G2, G0) else PA3
            c.px(x, y, col)
    plants(c)
    # lampan
    c.vl(lx, 46, ly - 5, W4)
    c.hl(lx - 3, lx + 3, ly - 4, W4)
    c.hl(lx - 2, lx + 2, ly - 3, W3)
    c.rect(lx - 1, ly - 2, lx + 1, ly + 1, WH0 if fl != 2 else G0)
    c.px(lx, ly + 2, G0)
    if fl in (1, 3):
        c.px(lx - 2, ly, G0)
        c.px(lx + 2, ly, G0)
        c.px(lx, ly + 3, G0)
    if fl == 3:
        c.px(lx - 2, ly - 1, G0)
        c.px(lx + 2, ly + 1, G0)
    # sprojs
    for x in range(GH0, GH1 + 1, 13):
        c.vl(x, 46, 86, F2 if x < 100 else F1)
        c.vl(x + 1, 46, 86, W4) if False else None
    c.hl(GH0, GH1, 46, F2)
    c.hl(GH0, GH1, 66, F1)
    c.vl(GH0, 46, 99, F3)
    c.vl(GH1, 46, 99, F0)
    # dorr (glasdorr langst till hoger)
    for x in (101, 125):
        c.vl(x, 50, 99, F3 if x == 101 else F1)
    c.hl(101, 125, 50, F3)
    c.hl(102, 124, 78, F2)
    c.rect(102, 79, 124, 99, F1)
    c.rect(104, 81, 122, 97, F0)
    c.hl(104, 122, 81, N3)
    c.vl(104, 81, 97, N3)
    c.px(121, 76, G2)
    c.px(121, 77, G4)
    # --- tegelsockel ---
    for y in range(87, 100):
        for x in range(GH0, 100):
            r = (y - 87) // 3
            o = 4 if r % 2 else 0
            warm = abs(x - lx) < 34
            if (y - 87) % 3 == 2 or (x + o) % 8 == 0:
                col = N1
            else:
                col = (R1 if (y - 87) % 3 == 0 else R2) if warm else (R2 if (y - 87) % 3 == 0 else L2)
            c.px(x, y, col)
    c.hl(GH0 - 1, 100, 86, F3)
    c.hl(GH0 - 1, 100, 87, F0)


def plants(c):
    """Vaxtsilhuetter mot det varma glaset."""
    d1, d2, d3 = GRD, GR0, H('14302a')
    # hylla med krukor
    c.hl(GH0 + 1, 99, 75, W4)
    c.hl(GH0 + 1, 99, 76, W3)
    for (x, w, kind) in ((27, 7, 'fern'), (39, 6, 'bulb'), (71, 7, 'tom'), (84, 6, 'bulb'), (92, 6, 'fern')):
        c.rect(x, 70, x + w - 1, 74, W3)
        c.hl(x - 1, x + w, 70, W2)
        c.px(x, 74, W4)
        c.px(x + w - 1, 74, W4)
        mx = x + w // 2
        if kind == 'fern':
            for k in range(1, 9):
                c.px(mx - k, 69 - k + k * k // 9, d1)
                c.px(mx + k, 69 - k + k * k // 9, d1)
                c.px(mx - k // 2, 69 - k, d2)
                c.px(mx + k // 2, 69 - k, d1)
                if k % 2:
                    c.px(mx - k, 70 - k + k * k // 9, d3)
                    c.px(mx + k, 70 - k + k * k // 9, d3)
        elif kind == 'bulb':
            c.vl(mx, 62, 69, d1)
            for (ax, ay) in ((-1, 66), (-2, 65), (1, 64), (2, 63), (-1, 62), (1, 67)):
                c.px(mx + ax, ay, d2)
            c.rect(mx - 1, 59, mx + 1, 61, R1)
            c.px(mx, 58, R0)
            c.px(mx - 1, 59, R3)
        else:
            c.vl(mx, 50, 69, d1)                              # tomatplanta pa pinne
            c.vl(mx + 1, 48, 69, W4)
            for (ax, ay) in ((-1, 66), (-2, 65), (-3, 65), (2, 62), (3, 61), (4, 61), (-1, 58), (-2, 57), (-3, 57),
                             (2, 54), (3, 53), (-1, 51), (-2, 50)):
                c.px(mx + ax, ay, d2 if ax < 0 else d1)
            for (ax, ay) in ((-3, 67), (3, 63), (-3, 59), (4, 55)):
                c.rect(mx + ax, ay, mx + ax + 1, ay + 1, R1)
                c.px(mx + ax, ay, R0)
    # hangande ampel
    c.vl(88, 46, 52, W4)
    c.hl(85, 91, 53, W3)
    c.hl(86, 90, 54, W4)
    for (ax, ay) in ((-4, 55), (-4, 56), (-5, 57), (-5, 58), (4, 55), (5, 56), (5, 57), (6, 58), (0, 55), (0, 56),
                     (-2, 55), (2, 55), (2, 56), (-2, 56), (-2, 57)):
        c.px(88 + ax, ay, d1)
    c.px(83, 59, d2)
    c.px(94, 59, d2)
    # stor palm/ormbunke pa golvet till vanster och hoger
    for (bx, by) in ((50, 86), (108, 78)):
        for k in range(1, 12):
            for sgn in (-1, 1):
                x = bx + sgn * k
                y = by - int(11 * math.sin(k / 11.0 * 2.2))
                c.px(x, y, d1)
                c.px(x, y + 1, d3)
                if k % 3 == 0:
                    c.px(x, y - 1, d2)
        c.vl(bx, by - 12, by, d1)
        c.px(bx - 1, by - 13, d2)
        c.px(bx + 1, by - 14, d1)
        c.px(bx, by - 15, d1)
    # redskap: vattenkanna pa hyllan
    c.rect(54, 71, 60, 74, N3)
    c.hl(54, 60, 71, F0)
    c.px(61, 72, N3)
    c.px(62, 71, N3)
    c.px(63, 70, N3)
    c.px(53, 72, N3)
    c.px(52, 73, N3)


def shed(c, L):
    x0, x1 = 186, 258
    # tak (pulpettak, sparvirke)
    for y in range(38, 50):
        for x in range(x0 - 4, x1 + 5):
            r = (y - 38) // 4
            ry = (y - 38) % 4
            col = N2
            if ry == 3:
                col = N0
            elif (x + r * 4) % 8 == 0:
                col = N1
            elif ry == 0:
                col = N3
            c.px(x, y, col)
    c.hl(x0 - 4, x1 + 4, 37, F0)
    c.hl(x0 - 4, x1 + 4, 50, N0)
    # plankvagg
    for y in range(51, 100):
        for x in range(x0, x1 + 1):
            rel = (x - x0) % 7
            sh = 0 if rel == 6 else (3 if rel == 0 else (1 if rel == 5 else 2))
            if y < 54:
                sh = max(0, sh - 1)
            c.px(x, y, L.col('plank', x, y, sh))
    for (x, y) in ((190, 62), (204, 80), (197, 92), (211, 58), (253, 70), (254, 90)):   # kvistar
        c.px(x, y, L.col('plank', x, y, 0))
        c.px(x + 1, y, L.col('plank', x, y, 1))
    # dorr med Z-regel
    dx0, dx1 = 228, 247
    c.rect(dx0 - 1, 56, dx1 + 1, 99, N0)
    for y in range(57, 100):
        for x in range(dx0, dx1 + 1):
            rel = (x - dx0) % 5
            ramp = (W4, W3, W2, W1)
            c.px(x, y, ramp[0] if rel == 4 else (ramp[3] if rel == 0 else ramp[2]))
    for y in (62, 92):
        c.rect(dx0, y, dx1, y + 2, W1)
        c.hl(dx0, dx1, y, W0)
        c.hl(dx0, dx1, y + 2, W3)
    for k in range(27):
        x = dx0 + 1 + int(k * 17 / 26.0)
        c.px(x, 65 + k, W0)
        c.px(x + 1, 65 + k, W1)
        c.px(x + 2, 65 + k, W3)
    c.rect(dx0 + 1, 76, dx0 + 2, 79, N0)       # klinka
    c.px(dx0 + 1, 76, F0)
    # lykta
    wall_lantern(c, SLAMP[0] - 3, SLAMP[1] - 4, flame=0)
    # redskap lutade mot vaggen: spade + kratta
    for k in range(40):
        c.px(253 + k // 14, 58 + k, W1)
    c.rect(254, 96, 258, 101, N3)
    c.vl(254, 96, 101, F0)
    c.hl(255, 257, 102, N3)
    for k in range(44):
        c.px(261 - k // 15, 56 + k, W2)
    c.hl(256, 262, 55, N3)
    for x in (256, 258, 260, 262):
        c.vl(x, 52, 54, N3)


def bench(c, x0, x1, yt, lit):
    ramp = ((W3, W2, W1, W0) if lit else (N1, N2, N3, F0))
    c.hl(x0, x1, yt, ramp[3])
    c.hl(x0, x1, yt + 1, ramp[2])
    c.hl(x0, x1, yt + 2, ramp[0])
    for x in (x0 + 2, x1 - 3):
        c.rect(x, yt + 3, x + 1, G + 1, ramp[1])
        c.vl(x, yt + 3, G + 1, ramp[2])
    c.hl(x0 + 4, x1 - 4, yt + 7, ramp[1])


def fence(c, x0, x1, yt=88, yb=102):
    for x in range(x0, x1 + 1):
        rel = (x - x0) % 6
        if rel < 4:
            for y in range(yt + (1 if rel in (0, 3) else 0), yb + 1):
                c.px(x, y, F2 if rel == 0 else (F1 if rel < 3 else F0))
            if rel in (1, 2):
                c.px(x, yt - 1, F1)
        if rel >= 4:
            for y in (yt + 4, yt + 5, yb - 3, yb - 2):
                c.px(x, y, F0 if y in (yt + 4, yb - 3) else N3)


def barrel_water(c):
    barrel(c, 132, 82, 15, 19, lit=1)
    c.hl(134, 144, 82, B2)          # vattenyta
    c.hl(135, 139, 82, B0)
    c.px(142, 82, B1)
    # stupror fran vaxthusets ranna
    c.vl(129, 45, 76, F0)
    c.vl(130, 45, 76, N3)
    c.px(131, 77, F0)
    c.px(132, 78, F0)
    c.px(133, 79, N3)


def pumpkin(c, cx, cy, rx, ry, warm):
    body, hl, sh, dk = (G3, G2, G4, W3) if warm else (R1, R0, R2, W4)
    body, hl, sh, dk = (H('d97a2b'), G2, H('a34f1e'), W3)
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            dx = (x - cx) / (rx + 0.2)
            dy = (y - cy) / (ry + 0.2)
            d = dx * dx + dy * dy
            if d <= 1:
                rib = abs(((x - cx) * 3.0 / rx) % 1.5 - 0.75) < 0.2 and abs(dx) > 0.15
                col = body
                if dx + dy > 0.55:
                    col = sh
                if dx + dy < -0.5:
                    col = hl
                if rib:
                    col = sh if col != sh else dk
                if d > 0.85 and dy > 0.3:
                    col = dk
                c.px(x, y, col)
    if rx >= 7:
        c.px(cx - rx // 2, cy - ry // 2, G1)
        c.px(cx - rx // 2 + 1, cy - ry // 2 - 1, G1)
    # skaft
    c.px(cx, cy - ry - 1, GR0)
    c.px(cx + 1, cy - ry - 2, GR0)
    c.px(cx, cy - ry, GRD)


def ground(c, L):
    c.shade(0, G, W - 1, Hh - 1, lambda x, y: L.col('grass', x, y, 1))
    c.hl(0, W - 1, G, N0)
    # grastuvor pa forskjutet rutnat (formade stran, inget brus)
    for gy in range(0, 7):
        for gx in range(-1, 31):
            x = gx * 9 + (4 if gy % 2 else 0) + hsh(gx, gy) % 4
            y = G + 4 + gy * 5 + hsh(gx, gy, 5) % 3
            if y > Hh - 2:
                continue
            kind = hsh(gx, gy, 9) % 4
            c.px(x, y, L.col('grass', x, y, 0))
            c.px(x + 1, y, L.col('grass', x, y, 2))
            c.px(x + 1, y - 1, L.col('grass', x, y, 2))
            c.px(x + 2, y, L.col('grass', x, y, 0))
            if kind != 0:
                c.px(x + 3, y, L.col('grass', x, y, 2))
                c.px(x + 3, y - 1, L.col('grass', x, y, 3))
                c.px(x + 4, y - 2, L.col('grass', x, y, 3))
            if kind >= 2:
                c.px(x - 1, y - 1, L.col('grass', x, y, 2))
                c.px(x, y - 2, L.col('grass', x, y, 2))
    # sma blommor (placerade)
    for (x, y, col) in ((20, 116, WH1), (52, 122, R3), (196, 112, WH1), (244, 130, WH1), (214, 124, L0), (8, 130, L0),
                        (78, 118, WH1), (186, 132, R3)):
        c.px(x, y, col)
        c.px(x, y + 1, GR0)
    # pumpalandet: jordbadd med faror
    for y in range(110, 135):
        for x in range(88, 182):
            ins = max(0, 3 - (y - 110)) + max(0, (y - 131))
            if x < 88 + ins or x > 181 - ins:
                continue
            fur = (y - 110) % 5
            col = W4 if fur in (1, 2, 3) else N1
            if fur == 1:
                col = H('4a2c20') if (x // 2 + y) % 3 else W4
            if y == 110:
                col = N0
            c.px(x, y, col)
    # rankor + blad
    for (x0_, y0_, x1_, y1_) in ((112, 122, 126, 126), (146, 124, 158, 123), (100, 130, 124, 130), (146, 130, 168, 131),
                                 (160, 117, 172, 114), (104, 116, 96, 113)):
        c.line(x0_, y0_, x1_, y1_, GR0)
    for (x, y) in ((119, 124), (150, 127), (107, 131), (160, 131), (168, 116), (99, 115), (142, 114), (126, 113),
                   (176, 124), (93, 122)):
        c.rect(x, y, x + 3, y + 2, GR0)
        c.hl(x + 1, x + 2, y - 1, GR0)
        c.px(x, y, GR1)
        c.px(x + 1, y, GR1)
        c.px(x + 3, y + 2, GRD)
        c.px(x + 2, y + 1, GRD)
    for (cx, cy, rx, ry) in sorted(PUMPKINS, key=lambda p: p[1]):
        c.hl(cx - rx + 1, cx + rx + 1, cy + ry + 1, N0)
        pumpkin(c, cx, cy, rx, ry, False)
    # trampstenar fran vaxthusdorren
    for (cx, cy, rx) in ((112, 103, 6), (100, 107, 5), (84, 106, 6), (70, 110, 6)):
        for y in range(cy - 1, cy + 2):
            ins = 1 if y != cy else 0
            c.hl(cx - rx + ins, cx + rx - ins, y, F0 if y < cy + 1 else N3)
        c.hl(cx - rx + 2, cx + 1, cy - 1, F1)
        c.hl(cx - rx + 1, cx + rx - 1, cy + 2, N0)


FLIES = [(104, 96, 9, 5, 0.0), (128, 84, 7, 6, 1.3), (152, 100, 10, 4, 2.6), (168, 88, 6, 5, 4.0), (118, 104, 8, 3, 5.0),
         (142, 92, 5, 6, 0.7)]


def fireflies(c, f):
    if f is None:
        return
    for i, (cx, cy, rx, ry, ph) in enumerate(FLIES):
        a = ph + f / 8.0 * 2 * math.pi * (1 if i % 2 else -1)
        x = int(round(cx + rx * math.cos(a)))
        y = int(round(cy + ry * math.sin(a * 2 if i % 3 == 0 else a)))
        on = (f + i * 3) % 8
        if on < 5:
            c.px(x, y, G0 if on in (1, 2, 3) else G2)
            if on in (1, 2, 3):
                for (dx, dy) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    c.px(x + dx, y + dy, G2 if on == 2 else GR1)
        else:
            c.px(x, y, GR0)


def render(st=None):
    st = st or {}
    c = Cv(W, Hh, N0)
    back(c)
    L = Light()
    L.add(SLAMP[0], SLAMP[1], 30, 30, 3.0)
    Lg = Light()
    Lg.add(64, 100, 64, 16, 2.6)
    Lg.add(SLAMP[0], 102, 34, 12, 2.4)
    Lg.cold_fn = lambda x, y: 1.0 if y < G + 18 else max(0.0, 1.0 - (y - G - 18) / 6.0)
    ground(c, Lg)
    fence(c, 150, 184)
    fence(c, 0, 20)
    greenhouse(c, st)
    shed(c, L)
    barrel_water(c)
    bench(c, 32, 64, 92, True)
    bench(c, 190, 218, 88, True)
    fireflies(c, st.get('fly'))
    return c


def build():
    base = render({})
    save(base.im, 'garden.png')
    anims = []
    fr = [render({'fly': f}).crop(92, 76, 88, 34) for f in range(8)]
    save(strip(fr), 'garden_fireflies.png')
    anims.append({"file": "scenes/garden_fireflies.png", "x": 92, "y": 76, "fw": 88, "fh": 34, "n": 8, "fps": 5})
    lx, ly = GLAMP
    fr = [render({'lamp': f}).crop(lx - 4, ly - 4, 9, 9) for f in (0, 1, 2, 3)]
    save(strip(fr), 'garden_lamp.png')
    anims.append({"file": "scenes/garden_lamp.png", "x": lx - 4, "y": ly - 4, "fw": 9, "fh": 9, "n": 4, "fps": 5})
    entry = {
        "file": "scenes/garden.png", "w": W, "h": Hh, "outdoor": True,
        "spots": [{"id": "s1", "x": 38, "y": 126, "on": "floor"},
                  {"id": "s2", "x": 70, "y": 132, "on": "floor"},
                  {"id": "s3", "x": 200, "y": 130, "on": "floor"},
                  {"id": "s4", "x": 228, "y": 122, "on": "floor"},
                  {"id": "s5", "x": 48, "y": 92, "on": "table"},
                  {"id": "s6", "x": 204, "y": 88, "on": "table"},
                  {"id": "s7", "x": 168, "y": 84, "on": "wall"}],
        "fixtures": [{"id": "window", "x": 22, "y": 46, "w": 79, "h": 41},
                     {"id": "door", "x": 227, "y": 56, "w": 22, "h": 44},
                     {"id": "barrel", "x": 131, "y": 81, "w": 17, "h": 21},
                     {"id": "lamp", "x": 216, "y": 55, "w": 12, "h": 18},
                     {"id": "table", "x": 190, "y": 88, "w": 29, "h": 13}],
        "lights": [{"x": GLAMP[0], "y": GLAMP[1], "r": 40, "c": "#ffd98a"},
                   {"x": SLAMP[0], "y": SLAMP[1], "r": 24, "c": "#f2b134"}],
        "anims": anims,
    }
    return entry, base
