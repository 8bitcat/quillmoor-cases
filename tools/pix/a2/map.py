# -*- coding: utf-8 -*-
"""Stadskartan pa pergament, sedd snett uppifran. 264 x 300."""
import math
from lib import *
from parts import spr

W, Hh = 264, 300
INK, INK2 = W4, W3
MG, MG2, MG3 = H('c8cc9a'), H('a9b57c'), H('8a9c63')      # grasvask
S1, S2, S3 = H('b3cdc9'), H('93b5b8'), H('7399a6')        # havsvask
WHEAT = H('e2c878')

DISTRICTS = {
    "castle": {"x": 84, "y": 30, "w": 98, "h": 84},
    "lantern": {"x": 56, "y": 122, "w": 108, "h": 64},
    "market": {"x": 168, "y": 116, "w": 70, "h": 72},
    "harbor": {"x": 72, "y": 192, "w": 136, "h": 56},
}


def coast(x):
    y = 228 + 5 * math.sin((x - 20) / 26.0)
    if 78 < x < 204:
        y -= 15 * math.sin(math.pi * (x - 78) / 126.0) ** 0.8
    if x < 70:
        y += 20 * (1 - x / 70.0) ** 1.3
    if x > 214:
        y += 12 * ((x - 214) / 46.0)
    return int(round(y))


def paper(c):
    c.rect(0, 0, W - 1, Hh - 1, N1)
    # bordsskiva under kartan (mork tra)
    for y in range(Hh):
        for x in range(W):
            if (y % 23) == 0:
                c.px(x, y, N0)
            elif (x + (y // 23) * 31) % 67 == 0:
                c.px(x, y, N0)
    # pergamentarket med lite ojamn kant
    def edge(t, k):
        return (0, 1, 1, 0, 0, 1, 2, 1, 0, 0, 0, 1, 0, 0, 1, 1, 2, 1, 0, 0)[(t // 7 + k * 3) % 20]
    for y in range(3, Hh - 3):
        for x in range(3, W - 3):
            if x < 3 + edge(y, 0) or x > W - 4 - edge(y, 1) or y < 3 + edge(x, 2) or y > Hh - 4 - edge(x, 3):
                continue
            d = min(x - 3, W - 4 - x, y - 3, Hh - 4 - y)
            if d < 2:
                col = PA3
            elif d < 5 or (d < 7 and bay(x, y) < 8):
                col = PA2 if d < 3 else PA1
            else:
                col = PA0
            c.px(x, y, col)
    # aldersflackar: nagra stora, lugna former
    for (cx, cy, rx, ry) in ((52, 70, 26, 14), (214, 96, 22, 18), (120, 196, 30, 10), (236, 206, 14, 22), (30, 180, 12, 20)):
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                dx = (x - cx) / float(rx)
                dy = (y - cy) / float(ry)
                d = dx * dx + dy * dy
                if d <= 1 and c.g(x, y) == PA0:
                    if d < 0.55 or bay(x, y) < 8:
                        c.px(x, y, PA1)
    # vikmarken (kartan har varit vikt i fyra)
    for y in range(8, Hh - 8):
        if c.g(132, y) in (PA0, PA1):
            c.px(132, y, PA1 if c.g(132, y) == PA0 else PA2)
    for x in range(8, W - 8):
        if c.g(x, 150) in (PA0, PA1):
            c.px(x, 150, PA1 if c.g(x, 150) == PA0 else PA2)


def border(c):
    for (ins, col) in ((9, INK2), (11, PA3)):
        c.hl(ins, W - 1 - ins, ins, col)
        c.hl(ins, W - 1 - ins, Hh - 1 - ins, col)
        c.vl(ins, ins, Hh - 1 - ins, col)
        c.vl(W - 1 - ins, ins, Hh - 1 - ins, col)
    # hornornament: liten ruter i guld
    for (cx, cy) in ((10, 10), (W - 11, 10), (10, Hh - 11), (W - 11, Hh - 11)):
        for (dx, dy, col) in ((0, -3, INK), (-1, -2, INK), (1, -2, INK), (-2, -1, INK), (2, -1, INK), (-3, 0, INK),
                              (3, 0, INK), (-2, 1, INK), (2, 1, INK), (-1, 2, INK), (1, 2, INK), (0, 3, INK),
                              (0, -2, G2), (-1, -1, G1), (0, -1, G2), (1, -1, G2), (-2, 0, G1), (-1, 0, G2), (0, 0, G0),
                              (1, 0, G2), (2, 0, G3), (-1, 1, G2), (0, 1, G2), (1, 1, G3), (0, 2, G3)):
            c.px(cx + dx, cy + dy, col)
    # skalstreck i kanten (rutmarkering som pa gamla kartor)
    for x in range(20, W - 20, 8):
        c.px(x, 10, INK2)
        c.px(x, Hh - 11, INK2)
    for y in range(20, Hh - 20, 8):
        c.px(10, y, INK2)
        c.px(W - 11, y, INK2)


def sea(c, ph):
    for x in range(13, W - 13):
        cy = coast(x)
        for y in range(cy, Hh - 13):
            d = y - cy
            if d == 0:
                col = INK
            elif d == 1:
                col = WH0
            elif d < 4:
                col = S1
            elif d == 4 or d == 5:
                col = S2 if (d == 4 or bay(x, y) < 8) else S1
            elif d < 22 or (d < 26 and bay(x, y) < 8):
                col = S1
            else:
                col = S2
            c.px(x, y, col)
    # vagmarken (sma bagar) - lugnt monster, forskjuts i animationen
    for row, y in enumerate(range(236, Hh - 16, 7)):
        for k, x0_ in enumerate(range(18 + (row % 2) * 9, W - 20, 18)):
            x = x0_ + ((ph + row) % 4) - 1
            if y - coast(min(W - 14, max(13, x + 2))) < 7:
                continue
            if c.g(x, y) not in (S1, S2) or c.g(x + 5, y) not in (S1, S2):
                continue
            up = ((ph + k + row) % 4) < 2
            for (dx, dy) in ((0, 0), (1, -1), (2, -1), (3, 0), (4, 1), (5, 0)) if up else ((0, 0), (1, 0), (2, -1), (3, -1), (4, 0), (5, 0)):
                c.px(x + dx, y + dy, S3)
            c.px(x + 1 if up else x + 2, y - 2, WH0)


def mountains(c):
    for (cx, h, w) in ((34, 9, 9), (52, 13, 11), (72, 8, 8), (196, 10, 9), (214, 14, 12), (234, 9, 8), (92, 6, 6), (178, 6, 6)):
        yb = 36
        for k in range(h + 1):
            hw = int(k * w / float(h))
            y = yb - h + k
            c.px(cx - hw, y, INK2)
            c.px(cx + hw, y, INK2)
            for x in range(cx - hw + 1, cx + hw):
                c.px(x, y, PA1 if x > cx else WH1)
            if k > 2 and k % 2 == 0:
                c.px(cx + hw // 2, y, PA3)
                c.px(cx + hw // 2 + 1, y + 1, PA3) if k < h else None
        if h >= 10:                       # snotopp
            c.px(cx, yb - h + 1, WH0)
            c.px(cx - 1, yb - h + 2, WH0)
            c.px(cx, yb - h + 2, WH0)
        c.hl(cx - w - 1, cx + w + 1, yb + 1, PA2)


def tree(c, x, y, kind=0):
    """(x,y) = stammens fot."""
    if kind == 0:
        c.px(x, y, INK2)
        c.px(x, y - 1, INK2)
        for (dy, x0_, x1_) in ((-2, -2, 2), (-3, -3, 3), (-4, -3, 3), (-5, -2, 2), (-6, -1, 1)):
            for dx in range(x0_, x1_ + 1):
                col = GR0
                if dx + dy * 0.6 > -1.5 + 0:
                    col = GR0
                if dx <= 0 and dy <= -4:
                    col = GR1
                if dx >= 2 or dy == -2:
                    col = H('24553a')
                c.px(x + dx, y + dy, col)
        c.px(x - 1, y - 5, MG)
        c.hl(x - 1, x + 3, y + 1, MG2)
    else:
        c.px(x, y, INK2)
        for k in range(7):
            hw = (k + 1) // 2
            for dx in range(-hw, hw + 1):
                c.px(x + dx, y - 7 + k, GR0 if dx <= 0 else H('24553a'))
        c.px(x, y - 8, GR0)
        c.px(x - 1, y - 4, GR1)
        c.px(x - 1, y - 2, GR1)
        c.hl(x, x + 3, y + 1, MG2)


def grass(c, cx, cy, rx, ry, lv=16):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            dx = (x - cx) / float(rx)
            dy = (y - cy) / float(ry)
            d = dx * dx + dy * dy
            if d <= 1 and c.g(x, y) in (PA0, PA1):
                if d < 0.7 or bay(x, y) < 8:
                    c.px(x, y, MG)


def mh(c, x, y, w=10, wall=5, roof=5, rc=(R1, R2, R0), lit=True, door=True):
    """Litet hus snett uppifran. (x,y) = framvaggens nedre vanstra horn."""
    yw = y - wall + 1
    # skugga pa marken
    c.hl(x + 1, x + w + 2, y + 1, PA2)
    # tak
    for r in range(roof):
        yy = yw - roof + r
        sh = (roof - 1 - r) // 2 + 1
        xa, xb = x - 1 + sh, x + w + sh
        for xx in range(xa, xb + 1):
            col = rc[0]
            if r == 0:
                col = rc[2]
            elif xx >= xb - 1:
                col = rc[1]
            elif (xx + r * 2) % 4 == 0 and r % 2 == 1:
                col = rc[1]
            c.px(xx, yy, col)
        c.px(xa - 1, yy, INK)
        c.px(xb + 1, yy, INK)
    sh0 = (roof - 1) // 2 + 1
    c.hl(x - 1 + sh0, x + w + sh0, yw - roof - 1, INK)
    c.hl(x - 1, x + w + 1, yw, INK)
    # vagg
    for yy in range(yw + 1, y + 1):
        for xx in range(x, x + w):
            col = WH0
            if xx in (x, x + w - 1):
                col = INK2
            elif xx == x + w - 2:
                col = PA1
            c.px(xx, yy, col)
    # sidovagg (djup)
    for yy in range(yw + 1, y + 1):
        c.px(x + w, yy - 1, PA2)
        c.px(x + w + 1, yy - 2, PA3) if yy > yw + 1 else None
    c.hl(x, x + w - 1, y + 0, INK2) if False else None
    if w >= 9:
        c.vl(x + w // 2, yw + 1, y, INK2)
    wx = x + 2
    c.px(wx, yw + 2, G2 if lit else B3)
    c.px(wx + 1, yw + 2, G1 if lit else B2)
    if wall >= 6:
        c.px(wx, yw + 3, G2 if lit else B3)
        c.px(wx + 1, yw + 3, G2 if lit else B3)
    if door:
        dx_ = x + w - 4
        c.vl(dx_, y - 2, y, INK2)
        c.vl(dx_ + 1, y - 2, y, W2)
    c.hl(x, x + w - 1, y + 1, INK) if False else None


def road(c, pts, wd=3):
    """Vag: ljus bana med prickad kant."""
    seg = []
    for i in range(len(pts) - 1):
        (x0_, y0_), (x1_, y1_) = pts[i], pts[i + 1]
        n = int(max(abs(x1_ - x0_), abs(y1_ - y0_)))
        for k in range(n + 1):
            t = k / float(max(1, n))
            seg.append((int(round(x0_ + (x1_ - x0_) * t)), int(round(y0_ + (y1_ - y0_) * t))))
    ok = (PA0, PA1, MG, MG2, PA2)
    cover = set()
    for (x, y) in seg:
        for dx in range(-(wd // 2), wd // 2 + 1):
            for dy in range(-(wd // 2), wd // 2 + 1):
                cover.add((x + dx, y + dy))
    for (x, y) in cover:
        if c.g(x, y) in ok:
            edge_ = any((x + ax, y + ay) not in cover for ax, ay in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            c.px(x, y, (PA3 if (x + y) % 2 == 0 else PA2) if edge_ else WH1)


def castle(c, fl):
    # kullen
    cx, base = 132, 112
    for x in range(cx - 52, cx + 53):
        t = (x - cx) / 52.0
        top = int(round(base - 38 * (1 - t * t) ** 0.55))
        for y in range(top, base + 1):
            # skuggsida: mjuk bage till hoger
            sx = (x - (cx + 14)) / 44.0
            sy = (y - (base - 40)) / 44.0
            lit = (x - cx) < 10 + (y - top) * 0.35
            col = MG if lit or (not lit and (x - cx) < 16 + (y - top) * 0.35 and bay(x, y) < 8) else MG2
            if y == top or (y == top + 1 and abs(t) > 0.93):
                col = INK2
            c.px(x, y, col)
    # backens skraffering (korta streck som foljer lutningen)
    for (hx, hy, d) in ((88, 104, -1), (96, 98, -1), (104, 106, -1), (92, 110, -1), (110, 100, -1), (166, 100, 1),
                        (174, 106, 1), (158, 108, 1), (170, 111, 1), (152, 102, 1), (120, 108, -1), (144, 110, 1)):
        c.px(hx, hy, MG3)
        c.px(hx + d, hy + 1, MG3)
        c.px(hx + d * 2, hy + 2, MG3)
    c.hl(cx - 50, cx + 52, base + 1, PA2)
    st1, st2, st3 = F3, F2, F1
    # karntorn bakom
    c.rect(121, 44, 143, 66, st1)
    c.rect(137, 44, 143, 66, st2)
    for x in range(121, 144, 4):
        c.rect(x, 41, x + 1, 43, st1)
        c.hl(x, x + 1, 40, INK)
        c.px(x - 1, 42, INK) if x > 121 else None
    c.vl(120, 41, 66, INK)
    c.vl(144, 41, 66, INK)
    c.hl(121, 143, 44, st3)
    for (wx, wy) in ((126, 50), (136, 50), (131, 56)):
        c.vl(wx, wy, wy + 3, INK)
        c.px(wx, wy + 1, G2)
    # ringmur
    c.rect(102, 62, 162, 76, st1)
    for x in range(102, 163):
        if (x - 102) % 5 < 3:
            c.px(x, 60, st1)
            c.px(x, 61, st1)
            c.px(x, 59, INK)
        else:
            c.px(x, 61, INK)
    c.rect(140, 62, 162, 76, st2)
    for y in range(64, 76, 4):
        for x in range(104 + (y % 8), 160, 9):
            c.hl(x, x + 2, y, st3)
    c.hl(102, 162, 77, INK)
    # horntorn med koniska tak
    for tx in (98, 158):
        c.rect(tx, 54, tx + 8, 78, st1)
        c.rect(tx + 6, 54, tx + 8, 78, st2)
        c.vl(tx - 1, 54, 78, INK)
        c.vl(tx + 9, 54, 78, INK)
        c.hl(tx, tx + 8, 79, INK)
        c.vl(tx + 3, 60, 63, INK)
        c.vl(tx + 3, 68, 71, INK)
        for k in range(8):
            hw = (k * 5 + 4) // 7
            for x in range(tx + 4 - hw, tx + 4 + hw + 1):
                c.px(x, 46 + k, B2 if x <= tx + 4 else B3)
            c.px(tx + 4 - hw - 1, 46 + k, INK)
            c.px(tx + 4 + hw + 1, 46 + k, INK)
        c.px(tx + 3, 48, B1)
        c.px(tx + 2, 51, B1)
        c.vl(tx + 4, 40, 45, INK)
        flag(c, tx + 5, 40, fl + (0 if tx < 120 else 1))
    # porttorn
    c.rect(125, 58, 139, 78, st1)
    c.rect(136, 58, 139, 78, st2)
    c.vl(124, 56, 78, INK)
    c.vl(140, 56, 78, INK)
    for x in range(125, 140, 4):
        c.rect(x, 55, x + 1, 57, st1)
        c.hl(x, x + 1, 54, INK)
    c.hl(125, 139, 58, st3)
    for (y, x0_, x1_) in ((68, 130, 134), (69, 129, 135), (70, 128, 136)):
        c.hl(x0_, x1_, y, INK)
    c.rect(128, 71, 136, 78, INK)
    c.rect(130, 71, 134, 78, W3)
    c.vl(132, 71, 78, INK)
    c.px(132, 63, G2)
    c.px(132, 62, INK)
    c.px(131, 63, INK)
    c.px(133, 63, INK)
    c.hl(124, 140, 79, INK)
    # flagga pa karntornet
    c.vl(132, 30, 40, INK)
    flag(c, 133, 30, fl + 2, big=True)


def flag(c, x, y, f, big=False):
    f %= 4
    n = 7 if big else 5
    for k in range(n):
        dy = (0, 0, 1, 1, 0, 0, 1)[(k + f) % 7] if k > 0 else 0
        if f == 2 and k == n - 1:
            dy = 0
        c.px(x + k, y + dy, R0 if k < 2 else R1)
        c.px(x + k, y + 1 + dy, R1)
        if big:
            c.px(x + k, y + 2 + dy, R2 if k > 1 else R1)
            if k == 3:
                c.px(x + k, y + 1 + dy, G2)
    if not big:
        c.px(x + n - 1, y + 1 + ((0, 0, 1, 1, 0, 0, 1)[(n - 1 + f) % 7]), None)


def lantern_district(c, tw):
    P, Rr, Bl = (L1, L2, L0), (R1, R2, R0), (B2, B3, B1)
    grass(c, 110, 156, 58, 36)
    # tvargata + granden
    road(c, [(54, 166), (96, 166), (128, 164), (170, 163)], 3)
    road(c, [(112, 122), (110, 140), (112, 164)], 3)
    # bakre raden
    mh(c, 66, 140, 10, 5, 5, Rr)
    mh(c, 82, 142, 11, 6, 5, P)
    mh(c, 124, 141, 10, 5, 5, P, lit=False)
    mh(c, 140, 143, 12, 6, 6, Rr)
    # mellanraden med vardshuset The Inkhorn i mitten
    mh(c, 60, 158, 11, 6, 5, P)
    mh(c, 76, 158, 9, 5, 5, Bl, lit=False)
    mh(c, 150, 158, 10, 5, 5, P)
    inn_mini(c, 96, 160)
    mh(c, 132, 158, 12, 6, 6, Rr)
    # framre raden
    mh(c, 64, 182, 12, 6, 5, Rr)
    mh(c, 82, 181, 10, 5, 5, P, lit=False)
    mh(c, 120, 182, 11, 6, 6, P)
    mh(c, 138, 181, 10, 5, 5, Bl)
    mh(c, 152, 183, 9, 5, 5, Rr)
    # gatlyktor (det ar de som ger kvarteren deras namn)
    for i, (x, y) in enumerate(((58, 170), (92, 170), (126, 169), (146, 168), (108, 136), (104, 180))):
        c.vl(x, y - 5, y, INK)
        c.px(x, y - 6, G2)
        c.px(x, y - 7, INK)
        on = (tw + i) % 4
        c.px(x - 1, y - 6, G1 if on != 1 else G2)
        c.px(x + 1, y - 6, G1 if on != 3 else G2)
        if on == 0:
            c.px(x, y - 8, G1)
            c.px(x - 2, y - 6, G1)
            c.px(x + 2, y - 6, G1)


def inn_mini(c, x, y):
    """Vardshuset: storre, med gavel och fjaderskylt."""
    w = 22
    c.hl(x + 1, x + w + 3, y + 1, PA2)
    # langhusets tak
    for r in range(8):
        yy = y - 16 + r
        sh = (7 - r) // 2 + 1
        for xx in range(x - 1 + sh, x + w + sh + 1):
            col = L1 if r > 0 else L0
            if xx >= x + w + sh - 1 or ((xx + r * 2) % 4 == 0 and r % 2 == 1):
                col = L2
            c.px(xx, yy, col)
        c.px(x - 2 + sh, yy, INK)
        c.px(x + w + sh + 1, yy, INK)
    c.hl(x + 3, x + w + 5, y - 17, INK)
    # skorsten
    c.rect(x + 17, y - 20, x + 19, y - 16, R2)
    c.px(x + 17, y - 20, R1)
    c.hl(x + 16, x + 20, y - 21, INK)
    c.vl(x + 16, y - 20, y - 17, INK)
    c.vl(x + 20, y - 20, y - 17, INK)
    # vagg
    c.rect(x, y - 8, x + w - 1, y, WH0)
    c.hl(x - 1, x + w, y - 8, INK)
    for xx in (x, x + 7, x + 14, x + w - 1):
        c.vl(xx, y - 7, y, INK2)
    c.hl(x, x + w - 1, y - 4, INK2)
    c.vl(x + w, y - 8, y - 1, PA2)
    # gavel fram
    for k in range(6):
        c.hl(x + 3 - 0 + (5 - k), x + 3 + 5 + k - 0, y - 14 + k, WH0)
        c.px(x + 3 + (5 - k) - 1, y - 14 + k, L2)
        c.px(x + 3 + 5 + k + 1, y - 14 + k, L2)
    c.px(x + 8, y - 15, L2)
    c.px(x + 9, y - 15, L2)
    c.px(x + 8, y - 12, INK2)
    c.px(x + 9, y - 12, INK2)
    # fonster + dorr
    for (wx, wy) in ((x + 2, y - 7), (x + 4, y - 7), (x + 16, y - 7), (x + 18, y - 7), (x + 16, y - 2), (x + 18, y - 2),
                     (x + 2, y - 2), (x + 4, y - 2)):
        c.px(wx, wy, G2)
        c.px(wx, wy + 1, G1)
    c.rect(x + 9, y - 3, x + 11, y, W2)
    c.vl(x + 9, y - 3, y, INK2)
    c.px(x + 10, y - 4, INK2)
    # skylt pa arm
    c.hl(x - 5, x, y - 9, INK)
    c.rect(x - 6, y - 8, x - 2, y - 4, T2)
    c.px(x - 4, y - 3, T2)
    c.px(x - 3, y - 7, WH0)
    c.px(x - 4, y - 6, WH0)
    c.px(x - 5, y - 5, G2)
    c.vl(x - 7, y - 8, y - 4, INK)
    c.vl(x - 1, y - 8, y - 4, INK)
    c.px(x - 6, y - 3, INK)
    c.px(x - 2, y - 3, INK)
    c.px(x - 5, y - 2, INK) if False else None
    c.hl(x - 5, x - 3, y - 2, INK)
    c.px(x - 4, y - 3, T2)


def market(c):
    grass(c, 204, 152, 36, 40)
    # stenlagt torg
    for y in range(140, 182):
        for x in range(174, 234):
            dx = (x - 204) / 30.0
            dy = (y - 161) / 21.0
            if dx * dx + dy * dy <= 1:
                col = WH1
                if (x + (y // 4) * 3) % 6 == 0 or y % 4 == 0:
                    col = PA1
                c.px(x, y, col)
    for y in range(139, 184):
        for x in range(173, 236):
            dx = (x - 204) / 30.0
            dy = (y - 161) / 21.0
            d = dx * dx + dy * dy
            if 1 < d <= 1.14:
                c.px(x, y, PA3 if (x + y) % 2 == 0 else PA2)
    # radhuset med klocktorn
    mh(c, 190, 140, 24, 7, 6, (B2, B3, B1), door=False)
    c.rect(199, 120, 205, 134, WH0)
    c.vl(198, 120, 134, INK)
    c.vl(206, 120, 134, INK)
    c.vl(205, 120, 134, PA1)
    for k in range(5):
        hw = (k * 4 + 2) // 4
        c.hl(202 - hw, 202 + hw, 115 + k, B2 if k else B1)
        c.px(202 - hw - 1, 115 + k, INK)
        c.px(202 + hw + 1, 115 + k, INK)
    c.px(202, 113, INK)
    c.px(202, 114, INK)
    c.rect(201, 123, 203, 125, G1)
    c.px(202, 124, INK)
    c.px(202, 122, INK)
    c.px(202, 126, INK)
    c.px(200, 124, INK)
    c.px(204, 124, INK)
    c.rect(200, 136, 204, 140, INK2)
    c.rect(201, 137, 203, 140, W1)
    # hus runt torget
    mh(c, 172, 142, 10, 5, 5, (R1, R2, R0))
    mh(c, 222, 144, 11, 6, 5, (L1, L2, L0))
    # stand med randiga tak
    for (x, y, a) in ((182, 156, R1), (214, 154, T1), (186, 174, T1), (212, 176, R1), (224, 164, G2)):
        c.hl(x + 1, x + 9, y + 1, PA2)
        for k in range(9):
            col = a if k % 2 == 0 else WH0
            c.px(x + k, y - 5, col)
            c.px(x + k, y - 4, col)
            c.px(x + k + 0, y - 3, {R1: R2, T1: T2, G2: G3}[a] if k % 2 == 0 else PA1)
        c.hl(x - 1, x + 9, y - 6, INK)
        c.px(x - 1, y - 5, INK)
        c.px(x + 9, y - 5, INK)
        c.px(x - 1, y - 4, INK)
        c.px(x + 9, y - 4, INK)
        c.vl(x, y - 2, y, INK2)
        c.vl(x + 8, y - 2, y, INK2)
        c.hl(x + 1, x + 7, y - 1, W1)
        c.px(x + 2, y - 2, R0 if a != R1 else G2)
        c.px(x + 4, y - 2, GR1)
        c.px(x + 6, y - 2, G2 if a != G2 else R0)
    # fontanen
    for (y, x0_, x1_, col) in ((158, 201, 207, INK), (159, 199, 209, INK), (160, 198, 210, INK), (161, 198, 210, INK),
                               (162, 199, 209, INK), (163, 201, 207, INK)):
        c.hl(x0_, x1_, y, col)
    c.hl(201, 207, 159, F3)
    c.hl(200, 208, 160, B1)
    c.hl(200, 208, 161, B2)
    c.hl(201, 207, 162, F2)
    c.vl(204, 155, 160, F2)
    c.px(204, 154, WH0)
    c.px(203, 156, B0)
    c.px(205, 156, B0)
    c.px(202, 160, WH0)


def harbor(c):
    grass(c, 60, 214, 22, 10)
    grass(c, 226, 220, 16, 10)
    # kajgata langs viken
    for x in range(82, 200):
        cy = coast(x)
        for d in range(1, 5):
            y = cy - d
            c.px(x, y, (W1 if (x % 6) else W3) if d < 4 else INK2)
    # magasin
    mh(c, 88, coast(96) - 6, 16, 6, 6, (F1, F0, F2), lit=False)
    mh(c, 120, coast(128) - 6, 15, 6, 6, (R1, R2, R0))
    mh(c, 160, coast(166) - 6, 17, 7, 6, (F1, F0, F2), lit=False)
    mh(c, 182, coast(188) - 7, 10, 5, 5, (B2, B3, B1))
    # kran
    kx, ky = 148, coast(148) - 5
    c.vl(kx, ky - 10, ky, INK)
    c.line(kx, ky - 10, kx + 7, ky - 13, INK)
    c.line(kx, ky - 5, kx + 5, ky - 12, INK2)
    c.vl(kx + 7, ky - 12, ky - 6, PA3)
    c.rect(kx + 6, ky - 5, kx + 8, ky - 3, W2)
    c.px(kx + 6, ky - 5, W0)
    # bryggor
    for px_ in (106, 142, 176):
        cy = coast(px_)
        for y in range(cy, cy + 17):
            c.px(px_ - 1, y, INK)
            c.px(px_ + 4, y, INK)
            for x in range(px_, px_ + 4):
                c.px(x, y, W0 if (y % 3) else W2)
        c.hl(px_ - 1, px_ + 4, cy + 17, INK)
        c.px(px_ - 2, cy + 6, INK)
        c.px(px_ + 5, cy + 12, INK)
        c.px(px_ - 2, cy + 15, INK)
    # fortojda batar
    for (bx, by, ln, mast) in ((112, coast(110) + 9, 9, True), (126, coast(126) + 6, 7, False),
                               (148, coast(146) + 11, 10, True), (162, coast(162) + 7, 7, False),
                               (182, coast(182) + 9, 9, True)):
        boat(c, bx, by, ln, mast, sail=False)
    # fyren pa vastra udden
    lx, ly = 40, coast(40) - 3
    for k in range(13):
        y = ly - k
        hw = 2 if k < 9 else 1
        for x in range(lx - hw, lx + hw + 1):
            c.px(x, y, (R1 if (k // 3) % 2 else WH0) if x < lx + hw else (R2 if (k // 3) % 2 else PA1))
        c.px(lx - hw - 1, y, INK)
        c.px(lx + hw + 1, y, INK)
    c.hl(lx - 3, lx + 3, ly + 1, INK)
    c.hl(lx - 2, lx + 2, ly - 13, INK)
    c.rect(lx - 1, ly - 16, lx + 1, ly - 14, G1)
    c.hl(lx - 2, lx + 2, ly - 17, INK)
    c.px(lx, ly - 18, INK)
    c.px(lx - 2, ly - 15, INK)
    c.px(lx + 2, ly - 15, INK)
    # stenar vid udden
    for (x, y) in ((28, coast(28) - 2), (52, coast(52) - 2), (33, coast(33) + 3)):
        c.hl(x, x + 2, y, F2)
        c.hl(x, x + 3, y + 1, INK2)
        c.px(x, y, F3)


def lighthouse_rays(c, f):
    lx, ly = 40, coast(40) - 3 - 15
    rays = [(), ((-3, 0), (3, 0), (-4, 0), (4, 0)), ((-3, -2), (3, -2), (-3, 2), (3, 2), (-4, 0), (4, 0), (-5, 0), (5, 0)),
            ((-3, 0), (3, 0))][f % 4]
    for (dx, dy) in rays:
        if c.g(lx + dx, ly + dy) in (PA0, PA1, MG, S1, S2):
            c.px(lx + dx, ly + dy, G2)
    c.rect(lx - 1, ly - 1, lx + 1, ly + 1, G0 if f % 4 == 2 else G1)


def boat(c, x, y, ln=9, mast=True, sail=True):
    """Liten bat, (x,y) = skrovets mitt vid vattenlinjen."""
    hw = ln // 2
    c.hl(x - hw, x + hw, y - 1, W1)
    c.hl(x - hw + 1, x + hw - 1, y, W3)
    c.px(x - hw - 1, y - 2, INK)
    c.px(x + hw + 1, y - 2, INK)
    c.px(x - hw - 1, y - 1, INK)
    c.px(x + hw + 1, y - 1, INK)
    c.px(x - hw, y, INK)
    c.px(x + hw, y, INK)
    c.hl(x - hw + 1, x + hw - 1, y + 1, INK)
    if mast:
        c.vl(x, y - 9 if sail else y - 7, y - 2, INK)
        if sail:
            for k in range(7):
                c.hl(x + 1, x + 1 + k * 5 // 7, y - 9 + k, WH0)
                c.px(x + 2 + k * 5 // 7, y - 9 + k, INK2)
            for k in range(5):
                c.hl(x - 1 - k * 3 // 5, x - 1, y - 7 + k, WH1)
            c.px(x, y - 10, R1)
            c.px(x + 1, y - 10, R1)
        else:
            c.hl(x - 2, x + 2, y - 6, INK2)
            c.hl(x - 2, x + 2, y - 5, WH1)
    c.px(x - hw - 2, y + 1, WH0)
    c.px(x + hw + 2, y + 1, WH0)


SERPENT = [
    "..nnn..................",
    ".nTTTn.................",
    "nTyTTn.....nnn.........",
    "nTTTn.....nTTTn........",
    ".nnTn....nTTtTTn...nn..",
    "..nTn...nTTn.nTtn.nTTn.",
    "..nTtn..nTtn.nTtn.nTtn.",
    "..nTtn..nTtn..nn...nTn.",
]


def sea_life(c, ph):
    # seglande skutor (guppar)
    bob = (0, 0, 1, 1)[ph % 4]
    boat(c, 96, 258 + bob, 11, True, True)
    boat(c, 160, 270 + (1 - bob), 9, True, True)
    # sjoorm (gammal kartsed) - bara halsen och tva bukter
    sx, sy = 40, 268 + (ph % 2)
    spr(c, sx, sy, SERPENT, {'n': INK, 'T': T1, 't': T2, 'y': G1})
    c.hl(sx, sx + 7, sy + 8, WH0)
    c.hl(sx + 7, sx + 12, sy + 8, WH0)
    c.hl(sx + 13, sx + 17, sy + 8, WH0)
    c.hl(sx + 18, sx + 22, sy + 8, WH0)
    c.px(sx - 1, sy + 1, R1)
    c.px(sx - 2, sy + 1, R1)


def compass(c, cx, cy):
    r = 15
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if 12.5 <= d < 13.5:
                c.px(x, y, INK2)
            elif d < 12.5:
                c.px(x, y, PA0 if d < 10.5 else PA1)
            elif 14.5 <= d < 15.3 and (x + y) % 2 == 0:
                c.px(x, y, INK2)
    # atta uddar: fyra langa (tvadelade ljus/mork), fyra korta
    for (ax, ay) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        for k in range(1, 8):
            w_ = max(0, 2 - k // 3)
            for j in range(-w_, w_ + 1):
                x = cx + ax * k + (j if ax * ay < 0 else j)
                y = cy + ay * k - (j if ax * ay < 0 else -j) * (1 if ax * ay < 0 else 1)
                c.px(cx + ax * k + j, cy + ay * k - j * ax * ay, PA3 if j <= 0 else PA2)
    for (ax, ay, long_) in ((0, -1, 14), (1, 0, 12), (0, 1, 12), (-1, 0, 12)):
        for k in range(0, long_ + 1):
            hw = max(0, 3 - (k * 4) // long_)
            for j in range(-hw, hw + 1):
                x = cx + ax * k + (j if ax == 0 else 0)
                y = cy + ay * k + (j if ay == 0 else 0)
                light = (j < 0) if ax == 0 else (j < 0)
                if ay == -1:
                    col = R1 if j < 0 else R2            # norr i rott
                    if j == 0:
                        col = R1
                else:
                    col = G2 if j < 0 else G4
                    if j == 0:
                        col = G3
                c.px(x, y, col)
            c.px(cx + ax * k + (-(hw + 1) if ax == 0 else 0), cy + ay * k + (-(hw + 1) if ay == 0 else 0), INK)
            c.px(cx + ax * k + ((hw + 1) if ax == 0 else 0), cy + ay * k + ((hw + 1) if ay == 0 else 0), INK)
        c.px(cx + ax * (long_ + 1), cy + ay * (long_ + 1), INK)
    c.rect(cx - 1, cy - 1, cx + 1, cy + 1, INK)
    c.px(cx, cy, G0)
    # lilja for norr (ingen bokstav)
    for (dx, dy) in ((0, -19), (0, -18), (-1, -17), (1, -17), (0, -17), (-2, -18), (2, -18), (0, -20)):
        c.px(cx + dx, cy + dy, INK)


def countryside(c):
    # akrar i vaster
    for (x0_, y0_, w_, h_, col, col2) in ((24, 126, 22, 14, WHEAT, G3), (24, 142, 16, 16, MG, MG3), (42, 144, 10, 12, PA1, PA3),
                                          (24, 160, 24, 14, WHEAT, G3), (26, 176, 20, 12, MG, MG3)):
        for y in range(y0_, y0_ + h_):
            for x in range(x0_, x0_ + w_):
                if c.g(x, y) not in (PA0, PA1, PA2):
                    continue
                edge_ = x in (x0_, x0_ + w_ - 1) or y in (y0_, y0_ + h_ - 1)
                c.px(x, y, INK2 if (edge_ and (x + y) % 2 == 0) else (col2 if (x + y * 2) % 5 == 0 and not edge_ else col))
    # vaderkvarn
    mx, my = 44, 138
    c.rect(mx - 2, my - 7, mx + 2, my, WH0)
    c.vl(mx - 3, my - 7, my, INK)
    c.vl(mx + 3, my - 7, my, INK)
    c.vl(mx + 2, my - 7, my, PA2)
    c.hl(mx - 2, mx + 2, my + 1, INK)
    for k in range(3):
        c.hl(mx - 2 + k, mx + 2 - k, my - 8 - k, R1 if k < 2 else R2)
    c.px(mx, my - 1, INK2)
    c.px(mx, my - 2, INK2)
    for (dx, dy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        for k in range(1, 7):
            c.px(mx + dx * k, my - 8 + dy * k, INK)
            if k > 2:
                c.px(mx + dx * k + (1 if dy != dx else 0), my - 8 + dy * k + (1 if dy == dx else 0) * (1 if dx > 0 else -1), PA2)
    c.px(mx, my - 8, G2)
    # skog: uppe till vanster och hoger om slottsbacken
    grass(c, 52, 80, 30, 34)
    grass(c, 212, 78, 30, 34)
    trees = [(30, 62, 1), (42, 56, 1), (56, 60, 0), (68, 66, 1), (34, 76, 0), (48, 72, 1), (62, 80, 0), (28, 92, 1),
             (42, 90, 0), (56, 96, 1), (70, 94, 0), (36, 106, 0), (52, 110, 1), (72, 108, 1),
             (196, 60, 1), (210, 54, 0), (224, 58, 1), (236, 66, 1), (192, 76, 0), (206, 72, 1), (220, 76, 0),
             (234, 84, 0), (196, 92, 1), (212, 94, 0), (228, 100, 1), (200, 108, 0), (220, 110, 1), (238, 108, 0)]
    for (x, y, k) in sorted(trees, key=lambda t: t[1]):
        tree(c, x, y, k)
    for (x, y, k) in ((236, 196, 0), (228, 204, 1), (240, 210, 0), (30, 200, 1), (58, 204, 0), (238, 132, 1)):
        tree(c, x, y, k)


def render(st=None):
    st = st or {}
    ph = st.get('w', 0)
    c = Cv(W, Hh, N1)
    paper(c)
    sea(c, ph)
    mountains(c)
    countryside(c)
    # vagar mellan stadsdelarna
    road(c, [(132, 80), (136, 92), (124, 104), (116, 114), (112, 124)], 3)       # slottet -> lyktkvarteren
    road(c, [(112, 184), (116, 196), (130, coast(130) - 5)], 3)                   # lyktkvarteren -> hamnen
    road(c, [(204, 182), (196, 196), (184, coast(184) - 5)], 3)                   # marknaden -> hamnen
    road(c, [(54, 166), (40, 168), (24, 172)], 3)                                 # ut mot akrarna
    road(c, [(46, 190), (44, 204), (41, coast(40) - 6)], 2)                       # stigen till fyren
    castle(c, st.get('flag', 0))
    mh(c, 44, 202, 9, 5, 5, (R1, R2, R0))
    tree(c, 60, 198, 0)
    tree(c, 34, 214, 1)
    road(c, [(164, 163), (176, 163)], 3)
    lantern_district(c, st.get('tw', 0))
    market(c)
    harbor(c)
    lighthouse_rays(c, st.get('lh', 0))
    sea_life(c, ph)
    compass(c, 214, 266)
    border(c)
    return c


def build():
    base = render({})
    save(base.im, 'map.png')
    anims = []
    fr = [render({'w': f}).crop(24, 232, 168, 54) for f in range(4)]
    save(strip(fr), 'map_sea.png')
    anims.append({"file": "scenes/map_sea.png", "x": 24, "y": 232, "fw": 168, "fh": 54, "n": 4, "fps": 2})
    fr = [render({'flag': f}).crop(96, 28, 76, 16) for f in range(4)]
    save(strip(fr), 'map_flags.png')
    anims.append({"file": "scenes/map_flags.png", "x": 96, "y": 28, "fw": 76, "fh": 16, "n": 4, "fps": 5})
    fr = [render({'tw': f}).crop(54, 126, 98, 50) for f in range(4)]
    save(strip(fr), 'map_lamps.png')
    anims.append({"file": "scenes/map_lamps.png", "x": 54, "y": 126, "fw": 98, "fh": 50, "n": 4, "fps": 3})
    ly = coast(40) - 18
    fr = [render({'lh': f}).crop(33, ly - 4, 15, 9) for f in range(4)]
    save(strip(fr), 'map_lighthouse.png')
    anims.append({"file": "scenes/map_lighthouse.png", "x": 33, "y": ly - 4, "fw": 15, "fh": 9, "n": 4, "fps": 2})
    entry = {
        "file": "scenes/map.png", "w": W, "h": Hh, "outdoor": True,
        "districts": DISTRICTS,
        "lights": [{"x": 110, "y": 160, "r": 20, "c": "#ffd98a"}],
        "anims": anims,
    }
    return entry, base
