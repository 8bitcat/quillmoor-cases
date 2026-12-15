# -*- coding: utf-8 -*-
"""Nattmarknaden. 264 x 136. Grand med tre stand, papperslyktor pa snoren mellan husen."""
import math
from out import *

W, Hh = 264, 136
G = 100
VX = 120
GAP0, GAP1 = 101, 139
ORANGE = H('e8853a')
PEAR = H('9bb85a')

# snoret med papperslyktor: fran vanstra husets vagg till hogra husets horn
S_A, S_B, S_SAG = (57, 10), (199, 3), 16
LANTERNS = [(0.11, 'red'), (0.24, 'gold'), (0.37, 'teal'), (0.50, 'red'), (0.63, 'cream'), (0.76, 'teal'), (0.89, 'gold')]
LCOL = {
    'red': (R3, R0, R1, G1, G0),
    'gold': (G0, G1, G2, G0, WH0),
    'teal': (T0, T1, T2, G0, WH0),
    'cream': (WH0, PA0, PA1, G0, WH0),
}
LANT = [
    "..kkk..",
    ".lmmmo.",
    "lmmymmo",
    "lmywymo",
    "lmywymo",
    "lmmymmo",
    ".lmmmo.",
    "..kkk..",
]
DOORLAMP = (83, 45)          # vagglyktans glas (ovre vanstra hornet)
STALL_L = (5, 66, 40)        # x0, x1, takets ovankant
STALL_R = (167, 236, 37)
SLAMP = (227, 57)            # oljelampan i hogra standet (mitt, kedjans topp)


def clone(c):
    n = Cv(c.w, c.h)
    n.im.paste(c.im)
    n.p = n.im.load()
    return n


def string_y(x):
    t = (x - S_A[0]) / float(S_B[0] - S_A[0])
    return S_A[1] + (S_B[1] - S_A[1]) * t + S_SAG * 4 * t * (1 - t)


def lantern_pos(i):
    t = LANTERNS[i][0]
    x = int(round(S_A[0] + (S_B[0] - S_A[0]) * t))
    return x, int(round(string_y(x)))


# ------------------------------------------------------------------ fjarran (springan mellan husen)

def far(c):
    bands(c, 0, W - 1, [(0, N1, 0), (16, N2, 10), (44, N3, 14)], y1=G)
    for (x, y, col) in ((105, 4, F0), (117, 9, F1), (133, 5, F0), (124, 15, N3), (136, 20, F0), (103, 22, N3)):
        c.px(x, y, col)
    # takasar i dimblatt
    for k in range(9):
        c.hl(101, 106 + k, 52 - 9 + k, N2)
    c.rect(101, 52, 115, 99, N2)
    c.rect(104, 40, 106, 46, N2)                 # skorsten
    for k in range(10):
        c.hl(137 - k - 8, 139, 46 + k, N2)
    c.rect(123, 56, 139, 99, N2)
    c.px(130, 62, G4)
    c.px(131, 62, G4)
    c.px(108, 58, G4)
    # dimma som tatnar nedat
    c.dith(GAP0, 50, GAP1, 60, F0, 2)
    c.dith(GAP0, 61, GAP1, 72, F0, 4)
    c.dith(GAP0, 73, GAP1, 92, F0, 6)
    # grandens golv langre in: ett par flacka trappsteg
    c.rect(GAP0, 93, GAP1, 99, N2)
    c.hl(GAP0, GAP1, 93, F0)
    c.hl(GAP0, GAP1, 96, N3)
    c.dith(GAP0, 94, GAP1, 95, N3, 8)


def far_stall(c):
    """Ljusstoparens stand langre in i granden: mindre, dovare, med ett tant ljus."""
    x0, x1 = 105, 135
    c.rect(x0 + 1, 62, x1 - 1, 91, N1)
    c.glow(127, 73, 11, W4, power=1.0, only={N1})
    c.glow(127, 73, 6, W3, power=1.1, only={N1, W4})
    for px_ in (x0, x1):
        c.vl(px_, 60, 92, W4)
    c.px(x0, 60, W3)
    # randigt tak: plommon och gradde, dampat av avstandet
    for y in range(57, 66):
        ins = 2 - min(2, (y - 57) // 2)
        for x in range(x0 - 2 + ins, x1 + 3 - ins):
            st = ((x - (x0 - 2)) // 4) % 2
            low = y >= 63
            col = (L2 if low else L1) if st == 0 else (PA3 if low else PA2)
            if y == 57:
                col = L0 if st == 0 else PA1
            c.px(x, y, col)
    for x in range(x0 - 2, x1 + 3):
        st = ((x - (x0 - 2)) // 4) % 2
        if (x - (x0 - 2)) % 4 in (1, 2):
            c.px(x, 66, L2 if st == 0 else PA3)
    c.hl(x0, x1, 56, N1)
    # ljus som hanger parvis i vekarna over en stang
    c.hl(x0 + 2, x1 - 2, 68, W3)
    for i, x in enumerate(range(x0 + 3, x0 + 18, 4)):
        col = (PA1, R1, PA1, T1)[i % 4]
        sh = (PA3, R2, PA3, T2)[i % 4]
        c.px(x, 69, W4)
        c.vl(x, 70, 75, col)
        c.px(x, 75, sh)
        c.vl(x + 1, 71, 76, sh if i % 2 else col)
    # liten lykta
    c.vl(127, 67, 69, N0)
    c.rect(126, 70, 128, 74, G2)
    c.vl(127, 71, 73, G0)
    c.hl(125, 129, 69, N0)
    c.hl(126, 128, 75, N0)
    # disk
    c.hl(x0 - 1, x1 + 1, 82, W2)
    c.hl(x0 - 1, x1 + 1, 83, W4)
    c.rect(x0 + 1, 84, x1 - 1, 91, W4)
    for x in range(x0 + 4, x1, 6):
        c.vl(x, 84, 91, N1)
    c.hl(x0 + 1, x1 - 1, 92, N0)
    c.hl(118, 131, 82, W1)                       # varm strimma fran lyktan
    # stopta ljus pa disken, ett tant
    for (x, h, col, sh) in ((110, 5, PA1, PA3), (113, 3, R1, R2), (117, 6, PA1, PA3), (121, 4, T1, T2)):
        c.vl(x, 82 - h, 81, col)
        c.vl(x + 1, 82 - h, 81, sh)
    c.px(117, 75, G0)
    c.px(117, 74, G1)
    # varm strimma pa trappsteget framfor
    c.hl(121, 132, 93, PA3)
    c.hl(123, 130, 96, PA4)


def small_string(c):
    """Ett andra snore langre in: sma lyktor som bara ar fargprickar med karna."""
    pts = ((101, 47), (106, 49), (112, 50), (120, 51), (128, 50), (134, 49), (139, 47))
    for (a, b) in zip(pts, pts[1:]):
        c.line(a[0], a[1], b[0], b[1], N0)
    for (x, y, col, sh) in ((108, 50, R0, R1), (120, 52, G1, G2), (131, 50, T1, T2)):
        c.rect(x - 1, y, x + 1, y + 3, col)
        c.vl(x + 1, y, y + 3, sh)
        c.px(x, y + 1, G0)
        c.px(x, y + 2, G0)
        c.px(x, y + 4, G3)


# ------------------------------------------------------------------ husen

def plinth(c, L, x0, x1):
    for y in range(93, 100):
        for x in range(x0, x1 + 1):
            sh = 1 if (y in (96, 99) or (x + (6 if y > 96 else 0)) % 12 == 0) else (3 if y in (93, 97) else 2)
            c.px(x, y, L.col('stone', x, y, sh))


def jetty(c, L, x0, x1, y):
    for x in range(x0, x1 + 1):
        c.px(x, y, L.col('wood', x, y, 3))
        c.px(x, y + 1, L.col('wood', x, y + 1, 2))
        c.px(x, y + 2, L.col('wood', x, y + 2, 1))
        c.px(x, y + 3, N0)
    for x in range(x0 + 4, x1, 9):
        c.px(x, y + 1, N0)
        c.px(x, y + 2, N0)


def left_house(c, L):
    x0, x1 = 0, 100
    tiles(c, x0, 0, x1 + 2, 5, ramp=(N1, L2, L1), lit_fn=lambda x, y: x < 74, moss=((34, 5, 5),))
    c.hl(x0, x1 + 2, 6, N0)
    c.hl(x0, x1 + 2, 7, N2)
    c.hl(x0, x1 + 2, 8, N0)
    c.vl(x1 + 2, 0, 8, N0)
    plaster(c, L, x0, 9, x1, 36, top_shadow=3)
    for x in (0, 18, 54, 98):
        beam_v(c, L, x, 9, 36, 3)
    beam_h(c, L, x0, x1, 9, 2)
    beam_d(c, L, 3, 36, 14, 12, 3)
    beam_d(c, L, 58, 36, 70, 12, 2)
    beam_d(c, L, 96, 36, 84, 12, 2)
    window(c, 26, 13, 24, 20, cols=2, rows=2, lit=True, hot=(0.45, 0.7))
    jetty(c, L, x0, x1 + 1, 37)
    plaster(c, L, x0, 41, x1, 99, top_shadow=3)
    for x in (0, 98):
        beam_v(c, L, x, 41, 99, 3)
    beam_v(c, L, 69, 41, 99, 3)
    plinth(c, L, x0, x1)
    # dorren: stenomfattning, blagron plankdorr med liten lysande ruta
    dx0, dx1 = 77, 94
    for y in range(57, 100):
        for x in range(dx0 - 3, dx1 + 4):
            if dx0 <= x <= dx1 and y >= 60:
                continue
            sh = 2
            if x == dx0 - 3 or y == 57:
                sh = 3
            if x == dx1 + 3:
                sh = 1
            if y >= 60 and (y - 60) % 8 == 7:
                sh = 0
            if y < 60 and (x - dx0) % 7 == 3 and y > 57:
                sh = 0
            c.px(x, y, L.col('stone', x, y, sh, thr=0.5))
    for y in range(60, 100):
        for x in range(dx0, dx1 + 1):
            rel = (x - dx0) % 6
            col = N1 if rel == 5 else (T2 if rel == 0 else T3)
            if rel in (2, 3) and y % 13 in (4, 5, 6, 7) and (y // 13 + x // 6) % 2 == 0:
                col = GRD                              # adring
            if y < 62:
                col = GRD
            if y == 60 or x == dx0 or x == dx1:
                col = N0
            c.px(x, y, col)
    c.rect(dx0 + 5, 65, dx0 + 12, 73, N0)
    c.rect(dx0 + 6, 66, dx0 + 11, 72, G3)
    c.rect(dx0 + 7, 68, dx0 + 10, 72, G2)
    c.px(dx0 + 8, 70, G1)
    c.vl(dx0 + 9, 66, 72, N0)
    c.hl(dx0 + 6, dx0 + 11, 69, N0)
    for y in (77, 92):                               # gangjarn
        c.hl(dx0 + 1, dx0 + 9, y, N0)
        c.hl(dx0 + 1, dx0 + 8, y + 1, N1)
        c.px(dx0 + 3, y, N3)
        c.px(dx0 + 7, y, N3)
    c.px(dx1 - 3, 83, G1)                            # vred
    c.px(dx1 - 3, 84, G2)
    c.px(dx1 - 2, 84, G3)
    for (xa, xb, y) in ((dx0 - 4, dx1 + 4, 98), (dx0 - 6, dx1 + 6, 100)):
        for x in range(xa, xb + 1):
            c.px(x, y, L.col('stone', x, y, 3))
            c.px(x, y + 1, L.col('stone', x, y + 1, 1))


def right_house(c, L):
    x0, x1 = 140, 263
    plaster(c, L, x0, 0, x1, 33, top_shadow=2)
    for x in (140, 198, 238, 261):
        beam_v(c, L, x, 0, 33, 3)
    beam_h(c, L, x0, x1, 0, 2)
    beam_d(c, L, 143, 33, 153, 4, 2)
    beam_d(c, L, 195, 33, 185, 4, 2)
    window(c, 205, 7, 28, 22, cols=3, rows=2, lit=True, hot=(0.55, 0.7))
    window(c, 245, 10, 13, 17, cols=1, rows=2, lit=True, curtains=False, dim=True)
    jetty(c, L, x0 - 1, x1, 34)
    plaster(c, L, x0, 38, x1, 99, top_shadow=3)
    for x in (140, 261):
        beam_v(c, L, x, 38, 99, 3)
    beam_v(c, L, 243, 38, 99, 3)
    plinth(c, L, x0, x1)
    c.vl(x0 - 1, 0, 99, N0)
    # spik for vaggplatsen
    c.px(150, 42, F1)
    c.px(150, 43, N1)
    c.px(151, 43, N0)


# ------------------------------------------------------------------ stand

AW = {
    'teal': ((T0, T1, T2), (WH0, PA0, PA2)),
    'red': ((R0, R1, R2), (WH0, PA0, PA2)),
}


def awning(c, x0, x1, y0, kind, sw=7, slope=10, val=6):
    """Randigt marknadstak: sluttande duk (randerna smalnar uppat) + rak kappa med uddar i skugga."""
    a, b = AW[kind]
    cx = (x0 + x1) / 2.0
    half = (x1 - x0) / 2.0
    for j in range(slope):
        ins = int(round(4 * (1 - j / float(slope - 1))))
        y = y0 + j
        for x in range(x0 + ins, x1 - ins + 1):
            u = cx + (x - cx) * half / (half - ins)
            k = int((u - x0) // sw)
            rel = (u - x0) - k * sw
            ramp = a if k % 2 == 0 else b
            col = ramp[1]
            if j == 0:
                col = ramp[0]
            elif rel >= sw - 1.2:
                col = ramp[2]                       # veck mellan vaderna
            elif j == slope - 1:
                col = ramp[0] if k % 2 else ramp[1]
            elif j >= slope - 3 and rel < 1.2 and k % 2 == 1:
                col = ramp[0]
            c.px(x, y, col)
        c.px(x0 + ins - 1, y, N0)
        c.px(x1 - ins + 1, y, N0)
    c.hl(x0 + 4, x1 - 4, y0 - 1, N0)
    yv = y0 + slope
    for j in range(val + 2):
        for x in range(x0, x1 + 1):
            k = (x - x0) // sw
            rel = (x - x0) % sw
            ramp = a if k % 2 == 0 else b
            if j == val and rel in (0, sw - 1):
                continue
            if j == val + 1 and rel in (0, 1, sw - 2, sw - 1):
                continue
            col = ramp[2]
            if j == 0:
                col = ramp[1]
            if rel == sw - 1 and j > 0:
                col = N1 if k % 2 == 0 else ramp[2]
            c.px(x, yv + j, col)
    c.vl(x0 - 1, yv, yv + val - 1, N0)
    c.vl(x1 + 1, yv, yv + val - 1, N0)


def fruit_row(c, x, y, n, kind):
    pal = {'apple': (R1, R0, R2), 'orange': (G2, G1, G3), 'pear': (GR1, PEAR, GR0), 'plum': (L1, L0, L2)}[kind]
    for i in range(n):
        fx = x + i * 4
        c.rect(fx, y, fx + 2, y + 2, pal[0])
        c.px(fx, y, pal[1])
        c.px(fx + 2, y + 2, pal[2])
        c.px(fx + 1, y - 1, W3 if kind != 'orange' else GR0)


def basket(c, bx, y, kind):
    """Flatad korg (14 x 6) med frukt i tva lager."""
    c.rect(bx, y, bx + 13, y + 5, PA3)
    c.hl(bx, bx + 13, y, PA2)
    for xx in range(bx, bx + 14, 2):
        c.px(xx, y + 2, PA4)
        c.px(xx + 1, y + 4, PA4)
    c.vl(bx + 13, y, y + 5, PA4)
    c.px(bx, y + 5, N1)
    c.px(bx + 13, y + 5, N1)
    fruit_row(c, bx + 1, y - 3, 3, kind)
    fruit_row(c, bx + 3, y - 6, 2, kind)


def stall_frame(c, x0, x1, yt, kind, aw):
    """Bakvagg i tyg, stolpar, tak och disk. Disken har ovankant pa y 84."""
    c.rect(x0 + 3, yt + 12, x1 - 3, 99, N1)
    for i, x in enumerate(range(x0 + 9, x1 - 5, 8)):
        c.vl(x, yt + 24 + (i % 2) * 2, 83, N2)       # tygveck
        c.px(x + 1, yt + 26 + (i % 2) * 2, N2)
    for px_ in (x0, x1 - 2):
        c.rect(px_, yt + 4, px_ + 2, 101, W3)
        c.vl(px_, yt + 4, 101, W2)
        c.vl(px_ + 2, yt + 4, 101, W4)
        for y in range(yt + 24, 84, 17):
            c.px(px_ + 1, y, W4)
            c.px(px_ + 1, y + 1, W4)
    awning(c, aw[0], aw[1], yt, kind)
    # takets skugga pa bakvagg och stolpar
    c.rect(x0 + 3, yt + 16, x1 - 3, yt + 19, N0)
    c.dith(x0 + 3, yt + 20, x1 - 3, yt + 21, N0, 8)
    for px_ in (x0, x1 - 2):
        c.rect(px_, yt + 16, px_ + 2, yt + 20, W4)
    # disk
    c.rect(x0 - 1, 84, x1 + 1, 86, W1)
    c.hl(x0 - 1, x1 + 1, 84, W0)
    c.hl(x0 - 1, x1 + 1, 87, N0)
    c.px(x0 - 1, 84, W1)
    c.px(x1 + 1, 86, W2)
    for k, x in enumerate(range(x0 + 5, x1 - 8, 23)):
        c.hl(x, x + 9 + (k % 2) * 4, 85, W2)         # adring i skivan
    c.rect(x0 + 1, 88, x1 - 1, 101, W2)
    for i, x in enumerate(range(x0 + 1, x1, 8)):
        c.vl(x, 88, 101, W3)
        c.vl(x + 1, 88, 101, W1)
        if i % 2 == 0:
            c.vl(x + 4, 91, 96, W3)
        else:
            c.vl(x + 5, 94, 99, W3)
        c.px(x + 2, 89, W4)                          # spik
        c.px(x + 2, 100, W4)
    c.hl(x0 + 1, x1 - 1, 88, W3)
    c.hl(x0 + 1, x1 - 1, 101, W4)
    c.hl(x0 + 1, x1 - 1, 102, N0)


def hang_lamp(c, x, y, flame=0):
    """Liten hanglampa (5 x 6 glas). x = mitt, y = krokens topp."""
    c.vl(x, y, y + 2, N0)
    c.hl(x - 3, x + 3, y + 3, N0)
    c.px(x - 2, y + 3, N3)
    c.rect(x - 2, y + 4, x + 2, y + 9, G2)
    c.rect(x - 1, y + 5, x + 1, y + 8, G1)
    c.vl(x - 3, y + 4, y + 9, N0)
    c.vl(x + 3, y + 4, y + 9, N0)
    c.hl(x - 2, x + 2, y + 10, N0)
    c.px(x, y + 11, N0)
    fl = (((0, 8), (0, 7), (0, 6)), ((0, 8), (0, 7), (1, 6), (1, 5)), ((0, 8), (0, 7), (-1, 7)), ((0, 8), (0, 7), (0, 6), (-1, 5)))[flame % 4]
    for (dx, dy) in fl:
        c.px(x + dx, y + dy, G0)
    c.px(x, y + 8, WH0)


def braid(c, x, y, pal):
    """Flata med lok/vitlok som hanger i ett snore."""
    c.vl(x, y, y + 2, PA4)
    for (dx, dy, k) in ((0, 3, 1), (-1, 4, 1), (0, 4, 0), (1, 4, 2), (-1, 5, 2), (0, 5, 1), (1, 5, 3), (0, 6, 2),
                        (-1, 7, 1), (0, 7, 0), (1, 7, 3), (-1, 8, 2), (0, 8, 1), (1, 8, 3), (0, 9, 2)):
        c.px(x + dx, y + dy, pal[k])


def left_stall(c):
    x0, x1, yt = STALL_L
    stall_frame(c, x0, x1, yt, 'teal', (-3, 73))
    # liten lykta som lyser upp frukten
    c.glow(31, 66, 13, W4, power=1.0, only={N0, N1, N2})
    c.glow(31, 66, 7, W3, power=1.1, only={N0, N1, N2, W4})
    hang_lamp(c, 31, 57, 0)
    braid(c, 12, 58, (PA1, PA2, PA3, PA4))
    braid(c, 20, 58, (R0, R1, R2, R2))
    basket(c, 9, 78, 'apple')
    basket(c, 24, 78, 'orange')
    # prislapp utan text: liten pergamentbit pa en pinne
    c.vl(37, 74, 77, W3)
    c.rect(36, 72, 39, 74, PA0)
    c.px(39, 74, PA2)
    # nagra losa paron vid diskens hogra kant
    fruit_row(c, 58, 81, 2, 'pear')


def scale(c):
    """Balansvag i massing pa disken. Vagskalen med vikter hanger lagre an den med kryddor."""
    cx = 180
    c.hl(cx - 5, cx + 5, 83, G3)
    c.hl(cx - 4, cx + 4, 82, G2)
    c.hl(cx - 2, cx + 2, 81, G2)
    c.px(cx - 4, 82, G1)
    c.px(cx + 5, 83, G4)
    c.vl(cx, 65, 80, G2)
    c.vl(cx + 1, 66, 80, G4)
    c.px(cx, 72, G1)
    c.px(cx, 73, G1)
    c.px(cx, 64, G1)
    c.px(cx, 63, G2)
    # balken lutar: vanster ner
    for k in range(-9, 10):
        y = 66 - int(round(k * 0.16))
        c.px(cx + k, y, G1 if k < 3 else G2)
        c.px(cx + k, y + 1, G3 if abs(k) > 1 else G2)
    c.px(cx, 66, G0)
    # vanster skal (vikter)
    lx, ly = cx - 9, 68
    c.line(lx, ly + 1, lx - 4, ly + 7, G4)
    c.line(lx, ly + 1, lx + 4, ly + 7, G4)
    c.hl(lx - 5, lx + 5, ly + 8, G2)
    c.hl(lx - 4, lx + 4, ly + 9, G3)
    c.hl(lx - 2, lx + 2, ly + 10, G4)
    c.px(lx - 5, ly + 8, G1)
    c.rect(lx - 3, ly + 5, lx - 1, ly + 7, G3)
    c.px(lx - 3, ly + 5, G1)
    c.px(lx - 2, ly + 4, G2)
    c.rect(lx + 1, ly + 6, lx + 2, ly + 7, G3)
    c.px(lx + 1, ly + 6, G1)
    # hoger skal (kryddhog)
    rx, ry = cx + 9, 65
    c.line(rx, ry + 1, rx - 4, ry + 6, G4)
    c.line(rx, ry + 1, rx + 4, ry + 6, G4)
    c.hl(rx - 5, rx + 5, ry + 7, G2)
    c.hl(rx - 4, rx + 4, ry + 8, G3)
    c.hl(rx - 2, rx + 2, ry + 9, G4)
    c.px(rx - 5, ry + 7, G1)
    c.hl(rx - 3, rx + 3, ry + 6, ORANGE)
    c.hl(rx - 2, rx + 1, ry + 5, ORANGE)
    c.px(rx - 1, ry + 5, G1)
    c.px(rx, ry + 4, G1)
    c.px(rx + 3, ry + 6, R1)


def bolt(c, x, y, w, pal):
    """Liggande tygrulle, 4 px hog, med upprullad ande at vanster."""
    hi, mid, lo = pal
    c.rect(x, y, x + w - 1, y + 3, mid)
    c.hl(x + 1, x + w - 1, y, hi)
    c.hl(x, x + w - 1, y + 3, lo)
    c.vl(x, y, y + 3, lo)
    c.vl(x + 1, y + 1, y + 2, hi)
    c.px(x, y + 1, PA0)
    c.px(x, y + 2, PA2)
    c.vl(x + w - 1, y, y + 3, lo)


def right_stall(c, flame=0):
    x0, x1, yt = STALL_R
    stall_frame(c, x0, x1, yt, 'red', (163, 239))
    lx, ly = SLAMP
    c.glow(lx, ly + 9, 14, W4, power=1.0, only={N0, N1, N2})
    c.glow(lx, ly + 9, 8, W3, power=1.1, only={N0, N1, N2, W4})
    hang_lamp(c, lx, ly, flame)
    # torkade orter och chili ovanfor vagen
    braid(c, 171, 55, (GR1, GR0, GRD, GRD))
    braid(c, 188, 55, (R0, R1, R2, R2))
    scale(c)
    # tygrullar pa disken
    bolt(c, 216, 80, 19, (L0, L1, L2))
    bolt(c, 218, 76, 16, (G1, G2, G3))
    bolt(c, 220, 72, 13, (T0, T1, T2))
    c.hl(216, 234, 84, W2)


def fruit_crate(c, x, y, kind, w=17):
    crate(c, x, y, w, 11, lit=1)
    fruit_row(c, x + 1, y - 2, (w - 1) // 4, kind)
    fruit_row(c, x + 3, y - 5, (w - 5) // 4, kind)
    c.hl(x, x + w - 1, y + 11, N0)


def cloth_crate(c, x, y):
    """Lada med staende tygrullar."""
    for (dx, top, pal) in ((2, -9, (T0, T1, T2)), (7, -11, (R3, R0, R1)), (12, -8, (PA0, PA1, PA3))):
        xx = x + dx
        c.rect(xx, y + top, xx + 3, y + 1, pal[1])
        c.vl(xx, y + top, y + 1, pal[0])
        c.vl(xx + 3, y + top, y + 1, pal[2])
        c.hl(xx, xx + 3, y + top, pal[0])
        c.px(xx + 1, y + top, pal[2])
        c.px(xx + 3, y + top, pal[1])
        for yy in range(y + top + 3, y, 3):
            if dx == 12:
                c.hl(xx, xx + 3, yy, R1)            # randigt tyg
                c.px(xx + 3, yy, R2)
            elif dx == 2:
                c.px(xx + 1 + (yy % 2), yy, G1)     # prickigt tyg
        c.hl(xx, xx + 3, y + top - 1, N0) if False else None
    crate(c, x, y, 18, 11, lit=1)
    c.hl(x, x + 17, y + 11, N0)


# ------------------------------------------------------------------ det som ror sig

def paper_lanterns(c, f=0):
    # snoret
    px_, py_ = S_A
    for x in range(S_A[0], S_B[0] + 1):
        y = int(round(string_y(x)))
        c.px(x, y, N0)
        if y != py_ and x > S_A[0]:
            c.px(x - 1, y, N0) if abs(y - py_) > 1 else None
        py_ = y
    for i, (t, kind) in enumerate(LANTERNS):
        x, ys = lantern_pos(i)
        ph = 2 * math.pi * f / 6.0 + i * 1.9
        dx = int(round(math.sin(ph) * 1.2)) if f else 0
        dx = max(-1, min(1, dx))
        dt = int(round(math.sin(ph - 0.9) * 1.2)) if f else 0
        dt = max(-1, min(1, dt))
        l, m, o, y1, w1 = LCOL[kind]
        c.px(x, ys + 1, N0)
        spr(c, x - 3 + dx, ys + 2, LANT, {'k': W4, 'l': l, 'm': m, 'o': o, 'y': y1, 'w': w1})
        c.px(x + dx, ys + 10, G3)
        c.px(x + dt, ys + 11, G2)
        c.px(x + dt, ys + 12, G3)


def dynamic(c, st):
    paper_lanterns(c, st.get('sway', 0))
    wall_lantern(c, DOORLAMP[0], DOORLAMP[1], flame=st.get('flame', 0), side=1)
    if st.get('slamp', 0):
        hang_lamp(c, SLAMP[0], SLAMP[1], st['slamp'])


def static():
    c = Cv(W, Hh, N0)
    far(c)
    # ljus pa fasaderna: papperslyktorna, vagglyktan vid dorren
    L = Light()
    for i in range(len(LANTERNS)):
        x, ys = lantern_pos(i)
        L.add(x, ys + 6, 15, 13, 2.3)
    L.add(DOORLAMP[0] + 3, DOORLAMP[1] + 4, 30, 34, 3.2)
    L.cold_fn = lambda x, y: 1.0
    # skenet fran lyktorna mot himlen i springan (fore husen, sa att det inte spiller over pa dem)
    for i in (2, 3):
        x, ys = lantern_pos(i)
        c.glow(x, ys + 6, 10, N3, power=1.0, only={N1, N2})
        c.glow(x, ys + 6, 6, W3, power=1.0, only={N1, N2, N3})
    left_house(c, L)
    right_house(c, L)
    far_stall(c)
    small_string(c)
    # mark
    Lg = Light()
    Lg.add(36, 105, 50, 12, 2.4)
    Lg.add(86, 106, 30, 18, 3.4)
    Lg.add(204, 105, 56, 13, 2.8)
    Lg.add(120, 101, 18, 6, 1.6)
    Lg.cold_fn = lambda x, y: max(0.0, 1.6 - (y - G) / 36.0 * 1.5)

    def refl(x, y):
        d = y - G
        v = max(0.0, 1 - abs(x - 86) / 6.0) * max(0.0, 1 - d / 26.0)
        v = max(v, 0.7 * max(0.0, 1 - abs(x - SLAMP[0]) / 5.0) * max(0.0, 1 - d / 18.0))
        return v
    cobbles(c, Lg, G, Hh - 1, VX, h0=2.4, grow=0.5, ratio=1.5, refl=refl)
    c.hl(0, GAP0 - 1, G, N0)
    c.hl(GAP1 + 1, W - 1, G, N0)
    left_stall(c)
    right_stall(c, 0)
    # tunna vid hogra husets horn
    barrel(c, 143, 82, 15, 19, lit=1)
    c.hl(142, 158, 102, N0)
    # lador pa marken
    fruit_crate(c, 57, 101, 'pear', 17)
    fruit_crate(c, 169, 102, 'apple', 17)
    cloth_crate(c, 221, 103)
    return c


def render(base, st):
    c = clone(base)
    dynamic(c, st)
    return c


def build():
    st0 = static()
    base = render(st0, {})
    save(base.im, 'market.png')
    anims = []
    # papperslyktorna gungar: en remsa over hela snoret
    xs = [lantern_pos(i) for i in range(len(LANTERNS))]
    ax0 = min(x for x, _ in xs) - 5
    ax1 = max(x for x, _ in xs) + 5
    ay0 = min(y for _, y in xs) + 1
    ay1 = max(y for _, y in xs) + 13
    fr = [render(st0, {'sway': f}).crop(ax0, ay0, ax1 - ax0 + 1, ay1 - ay0 + 1) for f in range(6)]
    save(strip(fr), 'market_lanterns.png')
    anims.append({"file": "scenes/market_lanterns.png", "x": ax0, "y": ay0, "fw": ax1 - ax0 + 1, "fh": ay1 - ay0 + 1, "n": 6, "fps": 4})
    dx, dy = DOORLAMP
    fr = [render(st0, {'flame': f}).crop(dx, dy, 6, 8) for f in range(4)]
    save(strip(fr), 'market_flame.png')
    anims.append({"file": "scenes/market_flame.png", "x": dx, "y": dy, "fw": 6, "fh": 8, "n": 4, "fps": 7})
    lx, ly = SLAMP
    fr = [render(st0, {'slamp': f}).crop(lx - 2, ly + 4, 5, 6) for f in range(4)]
    save(strip(fr), 'market_stall.png')
    anims.append({"file": "scenes/market_stall.png", "x": lx - 2, "y": ly + 4, "fw": 5, "fh": 6, "n": 4, "fps": 6})
    l3 = lantern_pos(3)
    l1 = lantern_pos(1)
    l5 = lantern_pos(5)
    entry = {
        "file": "scenes/market.png", "w": W, "h": Hh, "outdoor": True,
        "spots": [{"id": "s1", "x": 40, "y": 128, "on": "floor"},
                  {"id": "s2", "x": 104, "y": 124, "on": "floor"},
                  {"id": "s3", "x": 150, "y": 132, "on": "floor"},
                  {"id": "s4", "x": 202, "y": 127, "on": "floor"},
                  {"id": "s5", "x": 50, "y": 84, "on": "table"},
                  {"id": "s6", "x": 204, "y": 84, "on": "table"},
                  {"id": "s7", "x": 151, "y": 67, "on": "wall"}],
        "fixtures": [{"id": "window", "x": 205, "y": 7, "w": 28, "h": 23},
                     {"id": "door", "x": 74, "y": 57, "w": 24, "h": 43},
                     {"id": "counter", "x": 166, "y": 62, "w": 72, "h": 41},
                     {"id": "crate", "x": 57, "y": 95, "w": 17, "h": 18},
                     {"id": "barrel", "x": 142, "y": 81, "w": 17, "h": 21},
                     {"id": "lamp", "x": 78, "y": 39, "w": 13, "h": 18}],
        "lights": [{"x": dx + 3, "y": dy + 4, "r": 26, "c": "#f2b134"},
                   {"x": l3[0], "y": l3[1] + 6, "r": 13, "c": "#e06a4f"},
                   {"x": l1[0], "y": l1[1] + 6, "r": 12, "c": "#ffd98a"},
                   {"x": l5[0], "y": l5[1] + 6, "r": 12, "c": "#8fe0c8"},
                   {"x": lx, "y": ly + 7, "r": 18, "c": "#f2b134"}],
        "anims": anims,
    }
    return entry, base.im
