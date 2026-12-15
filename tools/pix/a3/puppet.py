# -*- coding: utf-8 -*-
"""Brams dockteatervagn (inne). 264 x 136."""
from ind import *

W, H = 264, 136
FLOOR = 98
SK1, SK2, SK3 = hx('f4cfa8'), hx('dba77c'), hx('b07a55')
THREAD = hx('8c7654')

LAMP = (160, 5)              # hanglyktans kedja (mitt, topp)
SHELF = (166, 15, 74)        # x, y, bredd
JESTER = (180, 21)           # ovre vanstra hornet for narrens styrkors
CANDLE = (232, 76)           # ljuset pa verktygsbanken (mitt, underkant)


def ceil_y(x):
    return 2 + int(round(9.0 * ((x - 132) / 132.0) ** 2))


# ---------------------------------------------------------------- marionetter

KING = [
    "..g.g.g..",
    "..ggggg..",
    "..hssss..",
    "..sesed..",
    "..wwwww..",
    "...www...",
    ".rrrwrrr.",
    "rrRRwRRrd",
    "rrgRRRgrd",
    "s.rRRRd.s",
    "..rRRRd..",
    "..rRRRd..",
    ".rrRRRdd.",
    ".wwwwwww.",
    "..b...b..",
    "..b...b..",
    ".bb...bb.",
]
JEST = [
    "t.......r",
    "yt.....ry",
    ".ttt.rrr.",
    "..ttrrr..",
    "..hssss..",
    "..sesed..",
    "..ssmsd..",
    ".yttyrry.",
    "tttTyRrrr",
    "s.tTyRr.s",
    "..tTyRr..",
    "..rRyTt..",
    "..rR.Tt..",
    "..rr.tt..",
    "..rr.tt..",
    ".yr...ty.",
]
LADY = [
    "...ggg...",
    "..yyyyy..",
    ".yhsssy..",
    ".ysesey..",
    ".yssssy..",
    "..yBBby..",
    ".bbBBBbb.",
    "s.bBBBd.s",
    "..bBBBd..",
    "..bgggd..",
    ".bbBBBdd.",
    ".bBBBBBd.",
    "bbBBBBBdd",
    "bwwwwwwwd",
    "...s.s...",
    "...k.k...",
]
WOLF = [
    ".f.....f.",
    ".ff...ff.",
    ".fFFFFff.",
    ".FyFFFyf.",
    ".fFFFFff.",
    "..fwwwf..",
    "..wwnww..",
    "...wmw...",
    ".ppPPPpp.",
    "f.pPPPd.f",
    "f.pPgPd.f",
    "..pPPPd..",
    "..fFFff..",
    "..fF.ff..",
    "..fF.ff..",
    ".ff..ff..",
]


def pal_for(kind):
    base = {'h': SK1, 's': SK2, 'd': SK3, 'e': OUTL, 'w': WHITE(1.5, True), 'g': GOLD(1, True), 'k': INK}
    if kind == 'king':
        base.update({'r': RED(0, True), 'R': RED(1, True), 'd': RED(-1, True), 'b': WOOD(-1, True), 'g': GOLD(1, True)})
    elif kind == 'jest':
        base.update({'t': TEAL(1, True), 'T': TEAL(2, True), 'r': RED(0, True), 'R': RED(1, True), 'y': GOLD(1, True),
                     'm': RED(0, True)})
    elif kind == 'lady':
        base.update({'y': GOLD(1.5, True), 'b': BLUE(0.5, True), 'B': BLUE(1.5, True), 'd': BLUE(-0.5, True)})
    elif kind == 'wolf':
        base.update({'f': IRON(0.5, True), 'F': IRON(1.5, True), 'y': GOLD(1.5, True), 'n': OUTL, 'm': RED(1, True),
                     'p': PURP(0.5, True), 'P': PURP(1.5, True), 'd': PURP(-0.5, True)})
    return base


def marionette(c, x, y, rows, kind, sway=0):
    """Marionett som hanger i ett styrkors pa en pinne. (x, y) = korsets ovre vanstra horn (kors 9 x 2).
    sway forskjuter dockan som en pendel: mest langst ner."""
    pal = pal_for(kind)
    n = len(rows)
    top = y + 7
    # pinne i hyllan + ogla
    c.p(x + 4, y - 2, WOOD(1.5, True))
    c.p(x + 4, y - 1, THREAD)
    # styrkors
    c.hl(x, y, 9, WOOD(1.5, True))
    c.hl(x, y + 1, 9, WOOD(-0.5, True))
    c.p(x, y, WOOD(2.5, True))
    c.p(x + 4, y, WOOD(0, True))

    def sh(j):
        return int(round(sway * (j + 4) / float(n + 4)))
    # tradar: huvud (mitten) och hander (ytterst)
    hand = next(j for j, r in enumerate(rows) if j > 5 and r[0] != '.' and r[1] == '.')
    for k in range(2, 7):
        c.p(x + 4 + int(round(sh(0) * (k - 2) / 5.0)), y + k, THREAD)
    for side in (0, 8):
        for k in range(2, 7 + hand):
            fr = (k - 2) / float(5 + hand)
            c.p(x + side + int(round(sh(hand) * fr)), y + k, THREAD)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                c.p(x + i + sh(j), top + j, pal[ch])


def jester_draw(c, t, n):
    sw = [0, 1, 2, 1, 0, -1, -2, -1][t % 8]
    marionette(c, JESTER[0], JESTER[1], JEST, 'jest', sway=sw)


def lamp_draw(c, t, n):
    lantern(c, LAMP[0], LAMP[1], chain=5, frame=t)


def candle_draw(c, t, n):
    candle_flame(c, CANDLE[0], CANDLE[1] - 9, t)


# ---------------------------------------------------------------- delar

def boards(c):
    """Malade staende brador (blagron vagnsvagg) med fogar och lite adring."""
    c.rect(0, 0, W, 68, TEAL(0))
    for i, x in enumerate(range(-3, W, 11)):
        c.vl(x, 0, 68, TEAL(-1))
        c.vl(x + 1, 0, 68, TEAL(0.5))
        # adring: korta streck, olika per brada
        gy = 18 + (i * 17) % 31
        c.vl(x + 5, gy, 7, TEAL(-0.5))
        c.vl(x + 6, gy + 5, 4, TEAL(-0.5))
        if i % 3 == 1:
            c.vl(x + 8, 46 - (i * 5) % 12, 6, TEAL(-0.5))
        if i % 4 == 2:
            # kvist
            c.p(x + 4, 56, TEAL(-1)); c.p(x + 5, 56, TEAL(-1)); c.p(x + 4, 57, TEAL(-0.5))


def ceiling(c):
    """Vagnens valvda tak: mork panel ovanfor en bojd takbage."""
    for x in range(W):
        cy = ceil_y(x)
        c.vl(x, 0, cy, WOOD(-2))
        if x % 13 == 6:
            c.vl(x, 0, cy, WOOD(-2.5))
        c.p(x, cy, WOOD(0.5))
        c.p(x, cy + 1, WOOD(-0.5))
        c.p(x, cy + 2, WOOD(-1.5))
        c.p(x, cy + 3, TEAL(-1))
    # nitade jarnband pa bagen
    for x in range(10, W, 28):
        cy = ceil_y(x)
        c.vl(x, cy, 3, IRON(0)); c.p(x, cy, IRON(1.5))


def bunting(c, x0, y0, x1, y1, sag=4):
    """Vimpelrad: snore med trekantiga vimplar i rott, guld, gradde och ljust blagront."""
    n = x1 - x0
    cols = [(RED(0.5, True), RED(-0.5, True)), (GOLD(1, True), GOLD(0, True)), (PARCH(1.5, True), PARCH(0.5, True)),
            (TEAL(1.5, True), TEAL(0.5, True))]

    def sy(x):
        t = (x - x0) / float(n)
        return int(round(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)))
    for x in range(x0, x1 + 1):
        c.p(x, sy(x), THREAD)
    k = 0
    x = x0 + 2
    while x + 5 <= x1 - 1:
        a, b = cols[k % 4]
        yy = sy(x + 2) + 1
        c.hl(x, yy, 5, a); c.p(x + 4, yy, b)
        c.hl(x + 1, yy + 1, 3, a); c.p(x + 3, yy + 1, b)
        c.hl(x + 1, yy + 2, 3, a); c.p(x + 3, yy + 2, b)
        c.p(x + 2, yy + 3, a)
        c.p(x + 2, yy + 4, b)
        x += 6
        k += 1


def poster(c, x, y):
    """Affisch utan text: en marionett under en stjarna."""
    c.rect(x, y, 15, 18, PARCH(1)); c.hl(x, y, 15, PARCH(2)); c.vl(x + 14, y, 18, PARCH(0)); c.hl(x, y + 17, 15, PARCH(-0.5))
    c.frame(x + 1, y + 1, 13, 16, RED(0))
    c.p(x + 14, y + 17, TEAL(-1)); c.p(x + 13, y + 17, PARCH(-1)); c.p(x + 14, y + 16, PARCH(-1))      # vikt horn
    c.art(x + 3, y + 3, [
        "....g....",
        "...ggg...",
        "....g....",
        ".k..k..k.",
        ".k.rrr.k.",
        ".k.rsr.k.",
        ".krrrrrk.",
        "..rtttr..",
        "...ttt...",
        "...t.t...",
        "..kk.kk..",
    ], {'g': GOLD(0.5), 'k': WOOD(-1), 'r': RED(0), 's': SK2, 't': TEAL(0.5)})
    nail(c, x + 7, y - 1)


def door(c):
    dx, dy, dw, dh = 27, 38, 24, 60
    with lit(-0.5):
        # karm
        c.rect(dx - 2, dy - 3, dw + 4, dh + 3, WOOD(-0.5))
        c.hl(dx - 2, dy - 3, dw + 4, WOOD(1)); c.vl(dx - 2, dy - 3, dh + 3, WOOD(0.5)); c.vl(dx + dw + 1, dy - 3, dh + 3, WOOD(-1.5))
        c.hl(dx - 1, dy - 1, dw + 2, WOOD(-1.5))
        # dorrblad
        c.rect(dx, dy, dw, dh, WOOD(0.5))
        c.vl(dx, dy, dh, WOOD(1.5)); c.vl(dx + dw - 1, dy, dh, WOOD(-1)); c.hl(dx, dy, dw, WOOD(-1))
        # ovre spegel med rund glugg
        c.rect(dx + 3, dy + 4, dw - 6, 24, WOOD(0)); c.hl(dx + 3, dy + 4, dw - 6, WOOD(-1)); c.vl(dx + 3, dy + 4, 24, WOOD(-1))
        c.hl(dx + 4, dy + 27, dw - 7, WOOD(1.5)); c.vl(dx + dw - 4, dy + 5, 23, WOOD(1.5))
        # nedre spegel med malad ruter
        c.rect(dx + 3, dy + 32, dw - 6, 23, WOOD(0)); c.hl(dx + 3, dy + 32, dw - 6, WOOD(-1)); c.vl(dx + 3, dy + 32, 23, WOOD(-1))
        c.hl(dx + 4, dy + 54, dw - 7, WOOD(1.5)); c.vl(dx + dw - 4, dy + 33, 22, WOOD(1.5))
        c.vl(dx + 9, dy + 36, 14, WOOD(-0.5)); c.vl(dx + 15, dy + 40, 11, WOOD(-0.5))
    # malad stjarna i nedre spegeln
    c.art(dx + 8, dy + 39, [
        "....g....",
        "....g....",
        "...gGg...",
        "ggggGgggg",
        ".ggGGGgg.",
        "..gGGGg..",
        "..gGgGg..",
        ".gg...gg.",
        ".g.....g.",
    ], {'g': GOLD(-0.5), 'G': GOLD(0.5)})
    # glugg: massingsring, natt, en papperslykta utanfor
    gx, gy = dx + 12, dy + 15
    c.ell(gx, gy, 7, 7, GOLD(-0.5))
    c.ell(gx, gy, 5, 5, NIGHT1)
    c.rect(gx - 4, gy + 1, 9, 3, NIGHT2); c.hl(gx - 3, gy + 4, 7, NIGHT2)
    for (ax, ay) in ((-5, -5), (-4, -6), (-3, -6), (-6, -4), (-6, -3)):
        c.p(gx + ax, gy + ay, GOLD(1.5))
    for (ax, ay) in ((5, 5), (4, 6), (6, 4), (3, 6)):
        c.p(gx + ax, gy + ay, GOLD(-1.5))
    c.p(gx - 3, gy - 2, hx('9cc7e8')); c.p(gx + 2, gy - 4, hx('5a8fc7'))
    c.hl(gx - 5, gy - 1, 11, INK)                      # snore
    c.rect(gx, gy, 3, 4, F_RED); c.vl(gx + 1, gy + 1, 2, F_LIGHT); c.p(gx + 1, gy + 4, F_GOLD)
    c.p(gx - 4, gy, hx('3fa796')); c.p(gx - 4, gy + 1, hx('3fa796'))
    # gangjarn och handtag
    for hy in (dy + 6, dy + 50):
        c.rect(dx, hy, 5, 2, IRON(0)); c.p(dx + 1, hy, IRON(2)); c.p(dx + 5, hy, IRON(-1))
    c.rect(dx + dw - 5, dy + 29, 3, 2, GOLD(1)); c.p(dx + dw - 5, dy + 29, GOLD(2)); c.p(dx + dw - 3, dy + 31, GOLD(-1))
    c.p(dx + dw - 4, dy + 33, INK)
    # troskel
    c.rect(dx - 2, FLOOR - 1, dw + 4, 2, WOOD(1)); c.hl(dx - 2, FLOOR - 1, dw + 4, WOOD(2)); c.hl(dx - 2, FLOOR + 1, dw + 4, OUTL)


def window(c):
    wx, wy, ww, wh = 58, 26, 27, 25
    night_sky(c, wx + 2, wy + 2, ww - 4, wh - 4, fog_from=0.99, stars=((2, 1), (8, 2), (16, 1), (21, 3)))
    # marknaden utanfor: takasar med tanda fonster och ett snore papperslyktor
    gx, gy = wx + 2, wy + 2
    roof = (15, 14, 13, 12, 13, 14, 15, 15, 15, 13, 12, 11, 10, 11, 12, 13, 14, 14, 14, 12, 11, 12, 13)
    for i, ry in enumerate(roof):
        c.vl(gx + i, gy + ry, 21 - ry, OUTL)
    c.rect(gx + 12, gy + 7, 2, 4, OUTL)                              # skorsten
    for (ax, ay) in ((3, 17), (10, 15), (11, 15), (19, 16)):
        c.p(gx + ax, gy + ay, F_GOLD); c.p(gx + ax, gy + ay + 1, hx('c9861f'))
    sag = (0, 1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 5, 5, 5, 4, 4, 4, 3, 3, 2, 2, 1, 0)
    for k in range(ww - 4):
        c.p(gx + k, gy + 3 + sag[k], INK)
    for (lx, col, sh) in ((4, F_RED, F_DEEP), (11, F_GOLD, hx('c9861f')), (18, hx('3fa796'), hx('2a7a72'))):
        yy = gy + 4 + sag[lx]
        c.rect(gx + lx - 1, yy, 3, 4, col); c.vl(gx + lx + 1, yy, 4, sh); c.p(gx + lx, yy + 1, F_CORE); c.p(gx + lx, yy + 2, F_LIGHT)
        c.p(gx + lx, yy + 4, hx('c9861f'))
    window_frame(c, wx, wy, ww, wh, cols=2, rows=1, tone=0)
    glass_glint(c, wx + 4, wy + 4, 3)
    # kort kappa i senapsgult
    with lit(0.5):
        c.rect(wx - 2, wy - 3, ww + 4, 2, WOOD(0.5)); c.p(wx - 3, wy - 3, GOLD(0)); c.p(wx + ww + 2, wy - 3, GOLD(0))
        for i in range(ww + 2):
            f = i % 6
            hh = 5 if f in (2, 3) else (4 if f in (1, 4) else 3)
            for j in range(hh):
                c.p(wx - 1 + i, wy - 1 + j, GOLD(0 if f == 2 else (-1 if f == 5 else -0.5)))
            c.p(wx - 1 + i, wy - 1 + hh, GOLD(-1.5))


def trunk(c, x=56, yb=102, w=33, h=22):
    """Koffert: laderkladd, med trabeslag, massingshorn, las och resmarken."""
    y0 = yb - h
    c.rect(x, y0, w, h, TERRA(0))
    # lock
    c.rect(x, y0, w, 8, TERRA(0.5)); c.hl(x + 1, y0, w - 2, TERRA(2)); c.hl(x, y0 + 1, w, TERRA(1))
    c.hl(x, y0 + 7, w, TERRA(-1)); c.hl(x, y0 + 8, w, OUTL)
    c.hl(x + 4, y0 + 3, 9, TERRA(1.5)); c.hl(x + 18, y0 + 4, 8, TERRA(0))
    # kropp: skuggad nertill och till hoger
    c.rect(x, y0 + 9, w, 3, TERRA(-0.5))
    c.rect(x, yb - 3, w, 3, TERRA(-1))
    c.vl(x + w - 2, y0 + 1, h - 1, TERRA(-1))
    # trabeslag
    for bx in (x + 5, x + w - 8):
        c.rect(bx, y0, 3, h, WOOD(1)); c.vl(bx, y0, h, WOOD(2)); c.vl(bx + 2, y0, h, WOOD(-0.5))
        c.hl(bx, y0 + 8, 3, OUTL)
        for ny in (y0 + 2, y0 + 12, yb - 4):
            c.p(bx + 1, ny, GOLD(1, True))
    # massingshorn
    for (cx_, cy_) in ((x, y0), (x + w - 3, y0), (x, yb - 3), (x + w - 3, yb - 3)):
        c.rect(cx_, cy_, 3, 3, GOLD(0)); c.p(cx_, cy_, GOLD(1.5)); c.p(cx_ + 2, cy_ + 2, GOLD(-1.5))
    # las
    lx = x + w // 2 - 2
    c.rect(lx, y0 + 5, 5, 7, GOLD(0)); c.vl(lx, y0 + 5, 7, GOLD(1.5)); c.vl(lx + 4, y0 + 5, 7, GOLD(-1))
    c.hl(lx, y0 + 8, 5, GOLD(-1.5))
    c.p(lx + 2, y0 + 10, OUTL); c.p(lx + 2, y0 + 9, OUTL)
    # resmarken (utan text)
    c.rect(x + 10, y0 + 13, 5, 4, TEAL(1.5, True)); c.p(x + 12, y0 + 14, PARCH(2, True)); c.p(x + 12, y0 + 15, PARCH(2, True))
    c.rect(x + 21, y0 + 12, 4, 4, PARCH(1.5, True)); c.p(x + 22, y0 + 13, RED(0.5, True)); c.p(x + 23, y0 + 14, RED(0.5, True))
    c.p(x + 21, y0 + 12, TERRA(0)); c.p(x + 24, y0 + 15, TERRA(0))
    c.frame(x, y0, w, h, OUTL)
    c.p(x, y0, TEAL(-1)); c.p(x + w - 1, y0, TEAL(-1))            # rundade horn
    c.p(x + 1, y0, OUTL); c.p(x + w - 2, y0, OUTL)


def ell_clip(c, cx, cy, rx, ry, col, x0, x1, y0, y1):
    for y in range(max(y0, cy - ry), min(y1, cy + ry) + 1):
        for x in range(max(x0, cx - rx), min(x1, cx + rx) + 1):
            if ((x - cx) / float(rx)) ** 2 + ((y - cy) / float(ry)) ** 2 <= 1.0:
                c.p(x, y, col)


def stage(c):
    """Dockscenen: randiga stolpar, krona med stjarna, rod kappa och ridaer, malad fond, rampljus, ruterpanel."""
    x0, x1 = 92, 152
    y0 = 20
    ox0, ox1, oy0, oy1 = 96, 148, 30, 72
    cx = (x0 + x1) // 2
    # ---- malad fond: himmel, sol, kullar, ett litet slott
    sky1, sky2, sky3 = hx('3a5f9e'), hx('5a8fc7'), hx('9cc7e8')
    c.rect(ox0, oy0, ox1 - ox0 + 1, oy1 - oy0 + 1, sky2)
    c.rect(ox0, oy0, ox1 - ox0 + 1, 5, sky1)
    for x in range(ox0, ox1 + 1):
        if (x + oy0) % 2 == 0:
            c.p(x, oy0 + 5, sky1)
    c.rect(ox0, 57, ox1 - ox0 + 1, 3, sky3)
    c.hl(ox0, 56, ox1 - ox0 + 1, sky3)
    for x in range(ox0, ox1 + 1):
        if x % 2 == 0:
            c.p(x, 55, sky3)
    # moln
    c.hl(108, 40, 9, WHITE(2, True)); c.hl(110, 39, 5, WHITE(2, True)); c.hl(109, 41, 6, sky3)
    c.hl(124, 46, 7, WHITE(2, True)); c.hl(126, 45, 3, WHITE(2, True))
    # sol
    c.ell(134, 39, 3, 3, F_LIGHT); c.rect(133, 38, 2, 2, F_CORE)
    for (ax, ay) in ((0, -6), (0, 6), (-6, 0), (6, 0), (-4, -4), (4, 4), (-4, 4), (4, -4)):
        c.p(134 + ax, 39 + ay, F_GOLD)
    # bakre kulle med slott
    ell_clip(c, 134, 73, 22, 15, GREEN(1, True), ox0, ox1, oy0, oy1)
    c.art(127, 50, [
        "p.p...p.p",
        "ppp...ppp",
        "pdp.r.pdp",
        "pdpppppdp",
        "pdpdkdpdp",
        "pdpdkdpdp",
    ], {'p': PARCH(1.5, True), 'd': PARCH(0, True), 'k': WOOD(-1, True), 'r': RED(0.5, True)})
    c.p(131, 51, RED(0.5, True)); c.vl(131, 49, 3, WOOD(-1, True)); c.p(132, 49, RED(0.5, True)); c.p(133, 50, RED(0.5, True))
    for k in range(0, 18, 3):
        c.p(124 + k, 61 + (k % 2), GREEN(2, True))
    # framre kulle
    ell_clip(c, 108, 76, 20, 14, GREEN(0, True), ox0, ox1, oy0, oy1)
    for k in range(0, 22, 4):
        c.p(98 + k, 66 - (1 if 4 < k < 16 else 0), GREEN(1, True))
    c.hl(100, 69, 6, GREEN(-0.5, True)); c.hl(112, 70, 7, GREEN(-0.5, True))
    # ett litet trad pa framre kullen
    c.vl(106, 58, 5, WOOD(-1, True)); c.ell(106, 56, 3, 3, GREEN(-0.5, True)); c.p(105, 55, GREEN(1, True)); c.p(104, 56, GREEN(1, True))
    # ---- ridaer
    curtain(c, ox0, oy0, 10, oy1 - oy0 + 1, RED, 0.5, 'l', tie=27)
    curtain(c, ox1 - 9, oy0, 10, oy1 - oy0 + 1, RED, 0.5, 'r', tie=27)
    for (tx, sd) in ((ox0, 1), (ox1, -1)):
        c.p(tx + sd * 8, oy0 + 29, GOLD(0, True)); c.p(tx + sd * 8, oy0 + 30, GOLD(1, True)); c.p(tx + sd * 8, oy0 + 31, GOLD(-1, True))
    # ---- kappa med uddar och guldfrans
    for i in range(ox1 - ox0 + 1):
        f = i % 8
        hh = 8 if f in (3, 4) else (7 if f in (2, 5) else (6 if f in (1, 6) else 5))
        for j in range(hh):
            t = 0.5 if f in (2, 3) else (-0.5 if f in (6, 7) else 0)
            c.p(ox0 + i, y0 + 2 + j, RED(t + (0.5 if j == 0 else 0), True))
        c.p(ox0 + i, y0 + 2 + hh, GOLD(0.5 if f < 5 else -0.5, True))
        c.p(ox0 + i, y0 + 3 + hh, INK if f in (0, 7) else hx('27407a'))
    c.hl(ox0, y0 + 2, ox1 - ox0 + 1, RED(1.5, True))
    # ---- scengolv med rampljus
    c.rect(x0 - 1, 73, x1 - x0 + 3, 4, WOOD(1.5, True)); c.hl(x0 - 1, 73, x1 - x0 + 3, WOOD(2.5, True))
    c.hl(x0 - 1, 76, x1 - x0 + 3, WOOD(0, True)); c.hl(x0, 77, x1 - x0 + 1, INK)
    c.p(x0 - 1, 73, WOOD(1, True)); c.p(x1 + 1, 76, WOOD(-1, True))
    for fx in (108, 122, 136):
        c.art(fx - 2, 69, [".ggg.", "gcycg", "ggggd"], {'g': GOLD(0, True), 'c': F_CORE, 'y': F_LIGHT, 'd': GOLD(-1.5, True)})
        c.p(fx - 2, 70, GOLD(1.5, True))
    # ---- sockel med ruter
    c.rect(x0, 78, x1 - x0 + 1, 20, PARCH(0.5, True))
    for y in range(79, 96):
        for x in range(x0 + 4, x1 - 3):
            u = (x - cx) % 12
            v = (y - 87)
            if abs(u - 6) + abs(v) * 0.75 <= 5.5:
                c.p(x, y, RED(0, True) if abs(u - 6) + abs(v) * 0.75 > 1.2 else GOLD(1, True))
                if abs(u - 6) + abs(v) * 0.75 > 4.3 and (u > 6 or v > 0):
                    c.p(x, y, RED(-1, True))
    c.hl(x0, 78, x1 - x0 + 1, GOLD(0, True)); c.hl(x0, 79, x1 - x0 + 1, GOLD(-1.5, True))
    c.rect(x0, 95, x1 - x0 + 1, 3, WOOD(0, True)); c.hl(x0, 95, x1 - x0 + 1, WOOD(1.5, True)); c.hl(x0, 97, x1 - x0 + 1, OUTL)
    # ---- stolpar: snedrandiga i rott och gradde
    for px0 in (x0, x1 - 3):
        for y in range(y0, 95):
            if 73 <= y <= 76:
                continue
            for i in range(4):
                st = ((y + (i if px0 == x0 else -i)) // 3) % 2
                col = RED(0.5 if i == 0 else (-0.5 if i == 3 else 0), True) if st == 0 else PARCH(2 if i == 0 else (0.5 if i == 3 else 1.5), True)
                c.p(px0 + i, y, col)
        c.vl(px0 - 1 if px0 == x0 else px0 + 4, y0, 75, OUTL)
    c.vl(x0 + 4, oy0, oy1 - oy0 + 1, INK) if False else None
    # ---- krona: bage med stjarna
    for k, (hw, yy) in enumerate(((31, 19), (31, 18), (27, 17), (22, 16), (16, 15), (9, 14))):
        c.hl(cx - hw, yy, hw * 2 + 1, GOLD(-0.5 if k < 2 else 0, True))
        c.p(cx - hw, yy, GOLD(1.5, True)); c.p(cx + hw, yy, GOLD(-1.5, True))
    c.hl(cx - 31, 20, 63, GOLD(-1.5, True)); c.hl(cx - 31, 21, 63, OUTL)
    c.hl(cx - 8, 13, 17, GOLD(1.5, True))
    c.art(cx - 3, 13, [
        "...r...",
        "..rRr..",
        "rrRRRrr",
        ".rRRRr.",
        ".rr.rr.",
    ], {'r': RED(0, True), 'R': RED(1.5, True)})
    for sx in (cx - 20, cx + 20):
        c.p(sx, 17, RED(0.5, True)); c.p(sx - 1, 18, RED(0.5, True)); c.p(sx + 1, 18, RED(0.5, True)); c.p(sx, 18, PARCH(2, True)); c.p(sx, 19, RED(0.5, True))


def workbench(c):
    x0, x1, ty = 164, 242, 76
    shadow(c, 203, 101, 40, 3, [WOOD], -1)
    with lit(0.5):
        # ben + nedre hylla
        for lx in (167, 236):
            c.rect(lx, ty + 4, 4, 25, WOOD(-0.5)); c.vl(lx, ty + 4, 25, WOOD(0.5)); c.vl(lx + 3, ty + 4, 25, WOOD(-1.5))
            c.hl(lx, ty + 28, 4, OUTL)
        c.rect(171, 93, 65, 2, WOOD(0)); c.hl(171, 93, 65, WOOD(1)); c.hl(171, 95, 65, WOOD(-2))
        # sarg med lada
        c.rect(x0 + 2, ty + 3, x1 - x0 - 4, 6, WOOD(0)); c.hl(x0 + 2, ty + 8, x1 - x0 - 4, WOOD(-1.5)); c.hl(x0 + 2, ty + 3, x1 - x0 - 4, WOOD(-1))
        c.rect(192, ty + 4, 24, 4, WOOD(0.5)); c.frame(192, ty + 4, 24, 4, WOOD(-1)); c.hl(193, ty + 4, 22, WOOD(1))
        # skiva
        c.rect(x0, ty, x1 - x0, 3, WOOD(1.5)); c.hl(x0, ty, x1 - x0, WOOD(2.5)); c.hl(x0 + 1, ty + 1, 26, WOOD(2))
        c.hl(x0, ty + 2, x1 - x0, WOOD(0)); c.p(x0, ty, WOOD(1)); c.p(x1 - 1, ty, WOOD(1))
        c.hl(196, ty + 1, 14, WOOD(1)); c.hl(222, ty + 1, 9, WOOD(1))
    c.p(203, ty + 5, GOLD(1, True)); c.p(204, ty + 5, GOLD(0, True)); c.p(204, ty + 6, GOLD(-1, True))
    # fargburkar i plat: rod (med droppar), guld, blagron (pensel i)
    for (px0, col, hi_, sh, drip) in ((167, RED(0.5, True), RED(1.5, True), RED(-0.5, True), True),
                                      (175, GOLD(1, True), GOLD(2, True), GOLD(0, True), False),
                                      (183, TEAL(1.5, True), TEAL(2.5, True), TEAL(0.5, True), False)):
        c.rect(px0, ty - 7, 7, 7, IRON(1, True)); c.vl(px0, ty - 7, 7, IRON(2.5, True)); c.vl(px0 + 1, ty - 6, 5, IRON(2, True))
        c.vl(px0 + 6, ty - 7, 7, IRON(0, True)); c.hl(px0, ty - 1, 7, IRON(0, True))
        c.hl(px0, ty - 8, 7, col); c.hl(px0 + 1, ty - 9, 5, col); c.hl(px0 + 1, ty - 9, 3, hi_); c.p(px0 + 6, ty - 8, sh)
        c.p(px0, ty - 8, IRON(2.5, True))
        c.rect(px0 + 1, ty - 5, 5, 3, PARCH(1.5, True)); c.hl(px0 + 1, ty - 3, 5, PARCH(0.5, True)); c.rect(px0 + 2, ty - 5, 3, 2, col)
        if drip:
            c.vl(px0 + 5, ty - 7, 3, col); c.p(px0 + 5, ty - 4, sh); c.vl(px0 + 2, ty - 7, 1, col)
    # pensel i den blagrona burken
    c.line(187, ty - 10, 191, ty - 17, WOOD(2, True)); c.p(191, ty - 18, IRON(2, True)); c.p(192, ty - 19, TEAL(1.5, True)); c.p(192, ty - 20, TEAL(2.5, True))
    # dockhuvud under arbete pa en pinne: trafargat, ena kinden malad
    c.vl(222, ty - 4, 4, WOOD(0, True)); c.hl(220, ty - 1, 5, WOOD(-0.5, True)); c.hl(220, ty - 2, 5, WOOD(1, True))
    c.art(219, ty - 12, [
        ".hhhhh.",
        "hhmmmmd",
        "hmemmed",
        "hmmnmmd",
        "hrmmmmd",
        ".mmwmd.",
        "..ddd..",
        "...m...",
    ], {'h': WOOD(2.5, True), 'm': WOOD(1.5, True), 'd': WOOD(0.5, True), 'e': OUTL, 'n': WOOD(0.5, True), 'r': RED(1, True), 'w': RED(0, True)})
    # stamjarn och spanor
    c.hl(208, ty - 1, 0, OUTL)
    c.hl(225, ty - 1, 4, WOOD(0, True))
    c.p(213, ty - 1, PARCH(1, True)) if False else None
    # ljus i stake
    candle(c, CANDLE[0], CANDLE[1], h=6, lit_=False)
    # nedre hyllan: trakubbar och en hink
    c.rect(176, 88, 9, 5, WOOD(1.5, True)); c.hl(176, 88, 9, WOOD(2.5, True)); c.vl(184, 88, 5, WOOD(0.5, True)); c.p(178, 90, WOOD(0.5, True)); c.p(181, 91, WOOD(0.5, True))
    c.rect(186, 90, 6, 3, WOOD(1, True)); c.hl(186, 90, 6, WOOD(2, True))
    c.art(218, 86, ["h.....d", "hmmmmmd", "hmmmmmd", ".mmmmd.", ".mmmmd.", ".mmmmd.", "..ddd.."],
          {'h': IRON(2, True), 'm': IRON(1, True), 'd': IRON(0, True)})
    c.hl(219, 85, 5, IRON(0, True)); c.p(218, 86, IRON(0, True)); c.p(224, 86, IRON(0, True))
    # spanor pa golvet och en rod fargflack
    for (sx, sy) in ((178, 101), (184, 103), (191, 100), (196, 102)):
        c.p(sx, sy, PARCH(1.5, True)); c.p(sx + 1, sy, PARCH(0.5, True)); c.p(sx + 1, sy - 1, PARCH(1.5, True))
    c.hl(227, 103, 5, RED(0, True)); c.hl(228, 104, 3, RED(-0.5, True)); c.p(226, 103, RED(-0.5, True)); c.p(233, 102, RED(0, True)); c.p(229, 102, RED(1, True))


def shelf_and_puppets(c):
    sx, sy, sw = SHELF
    with lit(0.5):
        shelf_board(c, sx, sy, sw, tone=0.5)
    # pa hyllan: reservhuvuden pa pinnar, en liten cylinderhatt, en hoprullad fond
    for (hx_, ramp_) in ((171, None), (178, 'hair')):
        c.vl(hx_ + 2, sy - 2, 2, WOOD(0, True))
        c.art(hx_, sy - 7, [".hhh.", "hmmmd", "hemed", "hmmmd", ".mdd."],
              {'h': SK1 if ramp_ else WOOD(2.5, True), 'm': SK2 if ramp_ else WOOD(1.5, True), 'd': SK3 if ramp_ else WOOD(0.5, True), 'e': OUTL})
        if ramp_:
            c.hl(hx_ + 1, sy - 8, 3, RED(0, True)); c.p(hx_, sy - 7, RED(0, True)); c.p(hx_ + 4, sy - 7, RED(-1, True))
    c.art(188, sy - 7, [".kkkk.", ".kkkh.", ".kkkh.", ".rrrr.", ".kkkh.", "kkkkkk", ".dddd."][:6],
          {'k': hx('262544'), 'h': hx('343a5e'), 'r': RED(0, True), 'd': INK})
    c.rect(214, sy - 4, 20, 4, PARCH(0.5, True)); c.hl(214, sy - 4, 20, PARCH(1.5, True)); c.hl(214, sy - 1, 20, PARCH(-0.5, True))
    c.vl(214, sy - 4, 4, hx('5a8fc7')); c.vl(233, sy - 4, 4, GREEN(0, True)); c.vl(222, sy - 4, 4, RED(0, True)); c.vl(223, sy - 4, 4, RED(-1, True))
    # marionetterna pa rad (narren ar animerad och ritas separat) + en tom pinne
    marionette(c, 168, 21, KING, 'king')
    marionette(c, 218, 21, WOLF, 'wolf')
    marionette(c, 230, 21, LADY, 'lady')
    c.p(202, 19, WOOD(1.5, True)); c.p(202, 20, WOOD(0, True))
    c.p(203, 20, WOOD(-0.5, True))


def bench(c):
    """Publikens bank framfor scenen."""
    shadow(c, 123, 116, 30, 3, [WOOD], -1)
    with lit(0.5):
        for lx in (100, 143):
            c.rect(lx, 107, 4, 9, WOOD(-0.5)); c.vl(lx, 107, 9, WOOD(0.5)); c.vl(lx + 3, 107, 9, WOOD(-1.5)); c.hl(lx, 115, 4, OUTL)
        c.rect(104, 111, 39, 2, WOOD(-1)); c.hl(104, 111, 39, WOOD(0))
        c.rect(96, 103, 55, 3, WOOD(1.5)); c.hl(96, 103, 55, WOOD(2.5)); c.hl(97, 104, 22, WOOD(2))
        c.hl(96, 106, 55, WOOD(-0.5)); c.hl(97, 107, 53, OUTL)
        c.p(96, 103, WOOD(1)); c.p(150, 103, WOOD(1))
        c.hl(126, 104, 14, WOOD(1))
    # kvarglomd biljett och en kudde
    c.rect(133, 102, 4, 1, PARCH(2, True)); c.p(137, 102, PARCH(1, True))
    c.art(103, 99, [".rrrrrrrr.", "rRRRRRRRrd", "rRrRRRRrrd", ".dddddddd."], {'r': RED(0, True), 'R': RED(1, True), 'd': RED(-1, True)})
    c.p(103, 100, GOLD(0, True)); c.p(112, 100, GOLD(-1, True))


def edges(c):
    """Kanterna (far beskaras): hoprullade fonder i hornet till vanster, en liten tavla till hoger."""
    with lit(-1):
        for (rx, top, col, lean) in ((3, 46, hx('3a5f9e'), 0), (9, 40, GREEN(0, True), 0), (15, 52, RED(0, True), 0)):
            hgt = FLOOR + 2 - top
            for j in range(hgt):
                xx = rx + (lean * (hgt - j)) // hgt
                c.hl(xx, top + j, 5, PARCH(-0.5)); c.p(xx, top + j, PARCH(0.5)); c.p(xx + 4, top + j, PARCH(-1.5))
                if j in (9, 10, hgt - 12, hgt - 11):
                    c.hl(xx, top + j, 5, WOOD(0.5) if j in (9, hgt - 12) else WOOD(-1))      # band
            xx = rx + lean
            c.hl(xx + 1, top - 1, 3, col); c.hl(xx, top, 5, col); c.p(xx + 2, top, PARCH(1)); c.p(xx + 4, top, PARCH(-1.5))
            c.hl(rx, FLOOR + 1, 5, OUTL)
    with lit(-0.5):
        picture(c, 246, 30, 15, 12, 'hill')
    c.p(253, 28, IRON(1)); c.p(252, 29, PARCH(-1)); c.p(254, 29, PARCH(-1))


def build():
    c = Canvas(W, H)
    boards(c)
    ceiling(c)
    wainscot(c, 0, W, 68, FLOOR, tone=0.5)
    floor_planks(c, FLOOR, H)
    lx, ly = LAMP[0], LAMP[1] + 12
    relight(c, (0, 0, W, 68), [TEAL], [(lx, ly + 4, 120, 2.0, 1.0), (CANDLE[0], 62, 34, 1.0, 1.0), (122, 64, 46, 0.7, 1.0)], amb=-1.0, hi=1.0)
    relight(c, (0, 0, W, FLOOR), [WOOD], [(lx, ly + 4, 130, 2.3, 1.0), (CANDLE[0], 64, 36, 1.0, 1.0)], amb=-1.1)
    relight(c, (0, FLOOR, W, H), [WOOD], [(lx - 8, 104, 96, 2.6, 0.45), (224, 104, 36, 0.8, 0.4), (60, 104, 40, 0.5, 0.4)], amb=-0.75)

    edges(c)
    poster(c, 31, 14)
    door(c)
    window(c)
    with lit(0.5):
        bunting(c, 49, 12, 92, 17, sag=4)
    shadow(c, 72, 103, 19, 3, [WOOD], -1)
    trunk(c)
    stage(c)
    shelf_and_puppets(c)
    workbench(c)
    bench(c)
    # liten trasmatta framfor dorren
    c.rect(28, 101, 22, 4, TEAL(0.5, True)); c.hl(28, 101, 22, TEAL(1.5, True)); c.hl(28, 104, 22, TEAL(-0.5, True))
    for k in range(30, 49, 4):
        c.p(k, 102, GOLD(0, True)); c.p(k + 1, 103, GOLD(0, True))
    c.p(27, 102, PARCH(0, True)); c.p(50, 102, PARCH(0, True)); c.p(27, 104, PARCH(0, True)); c.p(50, 104, PARCH(0, True))

    anims = [
        {'id': 'jester', 'rect': (178, 19, 12, 26), 'n': 8, 'fps': 5, 'draw': jester_draw},
        {'id': 'lamp', 'rect': (LAMP[0] - 5, LAMP[1], 11, 19), 'n': 2, 'fps': 3, 'draw': lamp_draw},
        {'id': 'candle', 'rect': (CANDLE[0] - 4, CANDLE[1] - 18, 9, 10), 'n': 4, 'fps': 6, 'draw': candle_draw},
    ]
    meta = {
        "outdoor": False,
        "spots": [
            {"id": "s1", "x": 40, "y": 127, "on": "floor"},
            {"id": "s2", "x": 80, "y": 131, "on": "floor"},
            {"id": "s3", "x": 167, "y": 128, "on": "floor"},
            {"id": "s4", "x": 214, "y": 131, "on": "floor"},
            {"id": "s5", "x": 72, "y": 80, "on": "table"},
            {"id": "s6", "x": 204, "y": 76, "on": "table"},
            {"id": "s7", "x": 202, "y": 46, "on": "wall"},
        ],
        "fixtures": [
            {"id": "door", "x": 25, "y": 35, "w": 28, "h": 64},
            {"id": "window", "x": 56, "y": 23, "w": 31, "h": 31},
            {"id": "curtain", "x": 91, "y": 13, "w": 63, "h": 64},
            {"id": "shelf", "x": 166, "y": 7, "w": 24, "h": 39},
            {"id": "crate", "x": 56, "y": 80, "w": 33, "h": 22},
            {"id": "lamp", "x": 154, "y": 5, "w": 12, "h": 20},
        ],
        "lights": [
            {"x": LAMP[0], "y": LAMP[1] + 11, "r": 26, "c": "#f2b134"},
            {"x": CANDLE[0], "y": CANDLE[1] - 11, "r": 14, "c": "#ffd98a"},
            {"x": 122, "y": 68, "r": 16, "c": "#ffd98a"},
        ],
    }
    final, entry = finish('puppet', c, anims, meta)
    return entry, final.im
