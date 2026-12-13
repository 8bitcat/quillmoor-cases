# -*- coding: utf-8 -*-
"""Dollys bageri."""
from lib import *

W, H = 264, 136
FLOOR = 98

MOUTH = {54: (48, 60), 55: (45, 63), 56: (43, 65), 57: (42, 66), 58: (41, 67), 59: (40, 68)}


def loaf(c, x, yb, w=9, h=5, score=True):
    """Runt brod med skarade snitt."""
    y0 = yb - h
    c.rect(x + 1, y0, w - 2, h, GOLD(-0.5, True)); c.rect(x, y0 + 1, w, h - 2, GOLD(-0.5, True))
    c.hl(x + 1, y0, w - 2, GOLD(0.5, True)); c.hl(x + 2, y0, max(1, w - 6), GOLD(1.5, True))
    c.hl(x + 1, yb - 1, w - 2, GOLD(-1.5, True)); c.vl(x + w - 1, y0 + 1, h - 2, GOLD(-1.5, True))
    if score:
        for k in range(2, w - 2, 3):
            c.p(x + k, y0 + 1, PARCH(1, True)); c.p(x + k + 1, y0 + 2, PARCH(0, True))


def pie(c, x, yb, w=11, filling=RED, cut=False):
    """Paj i form, sedd lite uppifran."""
    c.hl(x + 1, yb - 1, w - 2, IRON(0, True)); c.hl(x, yb - 2, w, IRON(1, True))
    c.hl(x, yb - 3, w, GOLD(0, True)); c.hl(x + 1, yb - 4, w - 2, GOLD(1, True)); c.hl(x + 2, yb - 5, w - 4, GOLD(0.5, True))
    for k in range(x + 2, x + w - 2, 2):
        c.p(k, yb - 4, filling(0.5, True))
    c.p(x + 2, yb - 5, GOLD(2, True))
    if cut:
        c.rect(x + w - 4, yb - 5, 3, 3, filling(-0.5, True)); c.p(x + w - 4, yb - 5, filling(1, True))


def jar(c, x, yb, ramp, h=8, w=5):
    y0 = yb - h
    c.rect(x, y0 + 2, w, h - 2, ramp(0, True)); c.vl(x, y0 + 2, h - 2, ramp(1, True)); c.vl(x + w - 1, y0 + 2, h - 2, ramp(-1, True))
    c.hl(x, y0 + 1, w, PARCH(1, True)); c.hl(x + 1, y0, w - 2, PARCH(0, True))
    c.rect(x + 1, y0 + 4, w - 2, 2, PARCH(2, True))
    c.p(x + 1, y0 + 3, ramp(2, True))


def oven_draw(c, t, n):
    # glod och lagor langst in, brod i silhuett framfor
    for y in range(54, 79):
        a, b = MOUTH.get(y, (40, 68))
        c.hl(a, y, b - a + 1, hx('3a1a22') if y < 62 else F_EMBER)
    for y in range(66, 79):
        c.hl(40, y, 29, F_DEEP if y < 72 else hx('c9562f'))
    flame(c, 54, 77, 26, 19, t, n, tongues=[(-0.7, 0.6, 0.3), (-0.3, 0.9, 1.9), (0.1, 0.7, 3.4), (0.45, 1.0, 4.6), (0.8, 0.55, 5.5)])
    # ugnsbotten och tva brod
    c.rect(40, 77, 29, 2, hx('55301f'))
    for (lx, lw) in ((43, 10), (56, 10)):
        c.rect(lx + 1, 72, lw - 2, 5, hx('3a2018')); c.rect(lx, 73, lw, 4, hx('3a2018'))
        c.hl(lx + 1, 72, lw - 2, F_ORANGE); c.p(lx, 73, F_ORANGE); c.p(lx + lw - 1, 73, F_ORANGE)
        c.p(lx + 3, 73, hx('7a4a2c')); c.p(lx + 6, 73, hx('7a4a2c'))


def steam_draw(c, t, n):
    # anga fran den nybakade pajen i fonstret: tre slingor som stiger och loses upp
    for i, (bx, p) in enumerate(((122, 0.0), (126, 0.37), (130, 0.71))):
        u = ((t / float(n)) + p) % 1.0
        y = 47 - int(u * 11)
        sway = [0, 1, 1, 0, -1, -1][int(u * 6) % 6]
        col = FOG4 if u < 0.4 else (FOG3 if u < 0.75 else FOG2)
        c.p(bx + sway, y, col); c.p(bx + sway, y - 1, col)
        if u < 0.6:
            c.p(bx - sway, y + 2, col)


def lamp_draw(c, t, n):
    lantern(c, 157, 9, chain=4, frame=t)


def build():
    c = Canvas(W, H)
    # ---------------- vagg: ljus puts overst, vitt kakel nertill
    c.rect(0, 0, W, FLOOR, PLAS(0.5))
    for (px_, py_, pw_) in ((90, 14, 8), (150, 54, 6), (206, 20, 7), (226, 30, 5)):
        c.hl(px_, py_, pw_, PLAS(1)); c.hl(px_ + 1, py_ + 1, pw_ - 2, PLAS(1))
    beam_h(c, 0, 0, W, 9, tone=0)
    c.hl(0, 9, W, PLAS(-1))
    # kakel
    ty0 = 62
    c.rect(0, ty0, W, FLOOR - ty0, WHITE(0))
    for row, y in enumerate(range(ty0 + 2, FLOOR - 2, 8)):
        for x in range(-4 if row % 2 else 0, W, 8):
            deco = ((x // 8) + row * 2) % 5 == 0
            c.rect(x, y, 7, 7, WHITE(0.5))
            c.hl(x, y, 7, WHITE(1)); c.vl(x, y, 7, WHITE(1))
            c.hl(x, y + 6, 7, WHITE(-0.5)); c.vl(x + 6, y, 7, WHITE(-0.5))
            if deco:
                c.p(x + 3, y + 2, BLUE(1)); c.hl(x + 2, y + 3, 3, BLUE(1)); c.p(x + 3, y + 4, BLUE(1))
    c.rect(0, ty0, W, 2, BLUE(0)); c.hl(0, ty0, W, BLUE(1))
    c.rect(0, FLOOR - 3, W, 3, WOOD(-0.5)); c.hl(0, FLOOR - 3, W, WOOD(0.5))
    floor_checker(c, FLOOR, H, TERRA, PARCH, ta=0.5, tb=-0.5)
    wall_lights = [(54, 68, 110, 2.6, 1.0), (157, 22, 60, 1.9, 1.0)]
    relight(c, (0, 0, W, FLOOR), [PLAS, WOOD, WHITE, BLUE], wall_lights, amb=-1.3)
    floor_lights = [(54, 100, 76, 2.4, 0.5), (160, 104, 60, 1.6, 0.45)]
    relight(c, (0, FLOOR, W, H), [TERRA, PARCH], floor_lights, amb=-0.9)

    # ---------------- stor tegelugn
    ox0, ox1 = 24, 86
    bricks(c, ox0, 26, ox1 - ox0, FLOOR - 26, BRICK, tone=0)
    # huv som smalnar till skorsten
    for y in range(0, 26):
        k = max(0, y - 10)
        inset = 16 - k if y >= 10 else 16
        xa = ox0 + inset; xb = ox1 - inset
        row = y // 4
        for x in range(xa, xb):
            off = 4 if row % 2 else 0
            mort = (y % 4 == 3) or ((x + off) % 9 == 8)
            c.p(x, y, BRICK(-1.5) if mort else BRICK(0.5 if ((x + off) // 9 + row) % 3 == 0 else 0))
        c.p(xa, y, OUTL); c.p(xb - 1, y, BRICK(-2))
    relight(c, (ox0, 0, ox1, FLOOR), [BRICK], [(54, 66, 60, 2.2, 1.0)], amb=-0.8)
    c.vl(ox0, 26, FLOOR - 26, OUTL); c.vl(ox1 - 1, 26, FLOOR - 26, BRICK(-2.5))
    c.rect(ox0 - 1, 26, ox1 - ox0 + 2, 3, STONE(0.5, True)); c.hl(ox0 - 1, 26, ox1 - ox0 + 2, STONE(2, True)); c.hl(ox0 - 1, 28, ox1 - ox0 + 2, STONE(-1, True))
    # ugnsmun med jarnram
    for y in range(51, 81):
        a, b = MOUTH.get(y + 3, (40, 68)) if y < 57 else (40, 68)
        if y < 54:
            a, b = MOUTH[54 + (y - 51)][0] + 2, MOUTH[54 + (y - 51)][1] - 2
            a, b = (46, 62) if y == 51 else ((43, 65) if y == 52 else (41, 67))
        c.hl(a - 3, y, b - a + 7, IRON(-1, True))
    for (y, a, b) in ((51, 46, 62), (52, 43, 65), (53, 40, 68)):
        c.hl(a - 1, y, b - a + 3, IRON(0.5, True))
    c.vl(37, 59, 21, IRON(0.5, True)); c.vl(71, 59, 21, IRON(-1.5, True))
    for ry in (58, 68, 77):
        c.p(38, ry, IRON(2, True)); c.p(70, ry, IRON(1, True))
    # oppen jarnlucka (sedd fran kanten) med gangjarn
    c.rect(32, 55, 4, 25, IRON(-0.5, True)); c.vl(32, 55, 25, IRON(1, True)); c.vl(35, 55, 25, OUTL)
    c.hl(32, 55, 4, IRON(1, True)); c.hl(32, 79, 4, OUTL)
    c.rect(35, 60, 2, 2, IRON(1, True)); c.rect(35, 73, 2, 2, IRON(1, True))
    c.rect(30, 66, 2, 3, GOLD(0, True)); c.p(30, 66, GOLD(1.5, True))
    # hall framfor munnen
    c.rect(33, 81, 44, 3, STONE(0.5, True)); c.hl(33, 81, 44, hx('c9a37c')); c.hl(33, 83, 44, STONE(-1.5, True))
    c.hl(40, 81, 29, hx('e8b877'))
    # vedfack i valv nertill
    arch = {86: (46, 62), 87: (44, 64), 88: (43, 65)}
    for y in range(86, FLOOR):
        a, b = arch.get(y, (42, 66))
        c.hl(a - 1, y, b - a + 3, BRICK(1, True))
        c.hl(a, y, b - a + 1, INK)
    for (lx, ly, r) in ((46, 94, 3), (53, 94, 3), (60, 94, 3), (49, 89, 2), (56, 89, 3), (63, 90, 2)):
        c.ell(lx, ly, r, r, WOOD(0.5, True), WOOD(-1, True)); c.p(lx, ly, WOOD(1.5, True)); c.p(lx - 1, ly - 1, WOOD(1.5, True))
    # brodspade som lutar mot ugnen
    c.line(81, 100, 78, 50, WOOD(1, True)); c.line(82, 100, 79, 50, WOOD(-0.5, True))
    c.rect(74, 37, 9, 13, WOOD(1.5, True)); c.frame(74, 37, 9, 13, WOOD(-1, True)); c.vl(75, 38, 11, WOOD(2.5, True))
    c.p(74, 37, PLAS(0)); c.p(82, 37, PLAS(0))
    # termometer/ugnsklocka? nej: en liten hylla med salt och mjolskopa pa ugnens sida
    # kattens skal vid ugnen
    c.art(26, 100, [".wwwww.", "wbbbbbd", ".ddddd."], {'w': WHITE(1, True), 'b': BLUE(0, True), 'd': BLUE(-1, True)})

    # ---------------- redskap pa stang + mjolsackar
    c.hl(90, 28, 14, IRON(0, True)); c.p(90, 27, IRON(1, True)); c.p(103, 27, IRON(1, True)); c.hl(90, 29, 14, PLAS(-1.5, True))
    # visp
    c.vl(92, 29, 6, IRON(1, True)); c.art(90, 35, [".iii.", "i.i.i", "i.i.i", "i.i.i", ".iii."], {'i': IRON(2, True)})
    # slev
    c.vl(97, 29, 9, WOOD(1, True)); c.ell(97, 40, 2, 2, WOOD(0.5, True), WOOD(-1, True))
    # kavel-liten sil i koppar
    c.vl(102, 29, 4, COPPER(-1, True)); c.ell(102, 36, 3, 3, COPPER(0, True), COPPER(-1.5, True)); c.p(101, 35, COPPER(2, True)); c.p(102, 36, COPPER(-1, True))
    shadow(c, 96, 106, 14, 3, [TERRA, PARCH], -1)
    sack(c, 84, 106, 17, 23, PARCH, -0.5)
    sack(c, 97, 108, 16, 14, PARCH, 0, tied=False)
    # sack som ligger ovanpa? nej - en oppen sack med mjol och skopa
    c.rect(99, 93, 12, 3, PARCH(0.5, True)); c.frame(98, 93, 14, 4, OUTL)       # uppvikt kant pa den oppna sacken
    c.hl(100, 93, 10, WHITE(2, True)); c.hl(101, 92, 8, WHITE(2, True)); c.hl(103, 91, 4, WHITE(2, True)); c.hl(100, 94, 10, WHITE(1, True))
    c.art(106, 85, ["..w", ".w.", "ss.", "ss.", "sss", "sss"], {'w': WOOD(1, True), 's': IRON(2, True)})
    # vetemarke pa sacken (symbol, ingen text)
    c.art(90, 93, [".g.", "ggg", ".g.", "ggg", ".g.", ".g."], {'g': WOOD(0, True)})
    # mjolspill pa golvet
    c.hl(108, 108, 6, WHITE(1, True)); c.hl(110, 109, 5, WHITE(0, True))

    # ---------------- fonster med paj pa svalning
    wx, wy, ww, wh = 110, 17, 37, 35
    night_sky(c, wx + 2, wy + 2, ww - 4, wh - 4, fog_from=0.7, moon=(8, 8, 4),
              stars=((18, 4), (25, 8), (30, 3)), masts=())
    # hustak i silhuett
    c.poly([(wx + 16, wy + 26), (wx + 24, wy + 17), (wx + 32, wy + 26)], OUTL); c.rect(wx + 17, wy + 26, 15, 8, OUTL)
    c.rect(wx + 22, wy + 23, 3, 3, F_GOLD); c.rect(wx + 27, wy + 15, 2, 5, OUTL)
    window_frame(c, wx, wy, ww, wh, cols=2, rows=2, tone=0.5)
    glass_glint(c, wx + 4, wy + 20, 3); glass_glint(c, wx + 22, wy + 4, 3)
    # rutig kappa
    for i in range(ww + 2):
        f = i % 6
        hh = 6 if f in (2, 3) else (5 if f in (1, 4) else 4)
        for j in range(hh):
            col = RED(0.5, True) if ((i // 2) + (j // 2)) % 2 == 0 else WHITE(1, True)
            c.p(wx - 1 + i, wy - 1 + j, col)
        c.p(wx - 1 + i, wy - 1 + hh, RED(-1, True))
    c.rect(wx - 2, wy - 3, ww + 4, 2, WOOD(1, True)); c.hl(wx - 2, wy - 3, ww + 4, WOOD(2, True))
    pie(c, wx + 11, wy + wh, 13, RED, cut=True)

    # ---------------- bakbord
    shadow(c, 128, 107, 26, 3, [TERRA, PARCH], -1)
    with lit(0.5):
        for lx in (108, 146):
            c.rect(lx, 86, 4, 21, WOOD(-0.5)); c.vl(lx, 86, 21, WOOD(0.5)); c.vl(lx + 3, 86, 21, WOOD(-1.5)); c.hl(lx, 106, 4, OUTL)
        c.rect(112, 99, 34, 2, WOOD(-1)); c.hl(112, 99, 34, WOOD(0))
        c.rect(107, 83, 44, 4, WOOD(0)); c.hl(107, 86, 44, WOOD(-1.5))
        c.rect(105, 78, 48, 3, WOOD(2)); c.hl(105, 78, 48, WOOD(3)); c.rect(105, 81, 48, 2, WOOD(1)); c.hl(105, 82, 48, WOOD(-0.5))
    # mjolad yta, deg och kavel
    c.hl(107, 79, 17, WHITE(1.5, True)); c.hl(109, 78, 12, WHITE(2, True))
    c.art(108, 73, ["..wwww..", ".wwwwww.", "wwwwwwdd", "wwwwwddd", ".dddddd."], {'w': PARCH(2, True), 'd': PARCH(1, True)})
    c.rect(117, 76, 9, 3, WOOD(1.5, True)); c.hl(117, 76, 9, WOOD(2.5, True)); c.hl(117, 78, 9, WOOD(0, True))
    c.hl(115, 77, 2, WOOD(0, True)); c.hl(126, 77, 2, WOOD(0, True))
    # skal under bordet med agg
    c.art(121, 101, [".e.e.e.", "wwwwwww", ".wwwww.", "..ddd.."], {'e': PARCH(2, True), 'w': WOOD(1, True), 'd': WOOD(-0.5, True)})

    # ---------------- hyllor ovanfor disken
    for sy in (24, 44):
        shelf_board(c, 164, sy, 50, tone=1)
    jar(c, 167, 24, RED, 9); jar(c, 174, 24, GOLD, 8); jar(c, 181, 24, PURP, 9); jar(c, 188, 24, GREEN, 7)
    c.art(196, 15, ["..hhhh..", ".hccccd.", "hccccccd", "hcccccdd", "hccccddd", ".cccddd.", "..dddd..", "...dd...", ".dddddd."],
          {'h': COPPER(2, True), 'c': COPPER(0.5, True), 'd': COPPER(-1, True)})   # kopparbunke pa fot
    c.rect(206, 17, 6, 7, TEAL(0, True)); c.frame(206, 17, 6, 7, OUTL); c.hl(207, 19, 4, PARCH(1, True)); c.hl(206, 16, 6, TEAL(1.5, True))
    loaf(c, 166, 44, 11, 6); loaf(c, 178, 44, 9, 5); loaf(c, 188, 44, 11, 7)
    # limpor pa hogkant i korg
    c.rect(201, 38, 11, 6, WOOD(1, True)); c.frame(201, 38, 11, 6, WOOD(-1, True))
    for k in range(202, 211, 2):
        c.p(k, 40, WOOD(2, True)); c.p(k + 1, 42, WOOD(2, True))
    for (bx, bh_) in ((202, 9), (205, 11), (208, 8)):
        c.rect(bx, 38 - bh_, 3, bh_, GOLD(-0.5, True)); c.vl(bx, 38 - bh_, bh_, GOLD(1, True)); c.p(bx + 1, 38 - bh_ + 2, PARCH(1, True)); c.p(bx + 1, 38 - bh_ + 5, PARCH(1, True))
        c.hl(bx, 38 - bh_ - 1, 3, GOLD(0.5, True))
    # kringla som hanger pa spik
    c.p(158, 44, IRON(1, True))
    c.art(155, 45, [".bb.bb.", "b..b..b", "b.b.b.b", ".b...b.", "..bbb.."], {'b': GOLD(-0.5, True)})
    c.p(156, 45, GOLD(1, True)); c.p(159, 45, GOLD(1, True))

    # ---------------- disk
    shadow(c, 190, 106, 34, 3, [TERRA, PARCH], -1)
    with lit(0.5):
        c.rect(161, 79, 55, 25, TEAL(0))
        for px0 in (164, 190):
            c.rect(px0, 82, 23, 17, TEAL(-0.5)); c.hl(px0, 82, 23, TEAL(-1.5)); c.vl(px0, 82, 17, TEAL(-1.5))
            c.hl(px0 + 1, 98, 22, TEAL(1)); c.vl(px0 + 22, 83, 16, TEAL(1))
        c.vl(161, 79, 25, TEAL(1)); c.vl(215, 79, 25, TEAL(-1.5))
        c.rect(160, 101, 57, 4, TEAL(-1)); c.hl(160, 101, 57, TEAL(-0.5)); c.hl(160, 104, 57, OUTL)
    # vetekarve pa luckan (bageriets marke)
    for px0 in (175, 201):
        c.art(px0 - 2, 85, ["g.g.g", ".ggg.", "g.g.g", ".ggg.", "..g..", "..g..", ".ggg.", "..g..", "..g.."], {'g': GOLD(0, True)})
    # marmorskiva
    c.rect(158, 75, 61, 3, WHITE(1.5, True)); c.hl(158, 75, 61, WHITE(2, True)); c.rect(158, 78, 61, 1, WHITE(-0.5, True))
    c.line(166, 76, 170, 77, WHITE(0.5, True)); c.line(200, 76, 205, 77, WHITE(0.5, True))
    c.p(158, 75, WHITE(0, True)); c.p(218, 75, WHITE(0, True))
    # tarta under glaskupa
    c.rect(160, 73, 13, 2, WHITE(1, True)); c.hl(160, 73, 13, WHITE(2, True)); c.vl(166, 73, 2, WHITE(0, True))
    c.rect(162, 68, 9, 5, PARCH(1.5, True)); c.hl(162, 68, 9, RED(1, True)); c.hl(162, 70, 9, RED(0, True)); c.p(166, 67, RED(0.5, True)); c.p(163, 67, WHITE(2, True)); c.p(169, 67, WHITE(2, True))
    c.art(160, 60, [
        "....ggggg....",
        "...g.....g...",
        "..g.......g..",
        ".g.........g.",
        "g...........g",
        "g...........g",
        "g...........g",
        "g...........g",
        "g...........g",
        "g...........g",
        "g...........g",
        "g...........g",
        "g...........g",
    ], {'g': hx('9cc7e8')})
    c.p(166, 59, GOLD(0, True)); c.p(166, 58, GOLD(1.5, True)); c.p(162, 63, WHITE(2, True)); c.p(162, 64, WHITE(2, True)); c.p(163, 62, WHITE(2, True))
    # brodkorg till hoger
    for (bx, by_, ln) in ((203, 60, 13), (206, 58, 15), (210, 61, 12), (213, 59, 14)):
        c.rect(bx, by_, 3, ln, GOLD(-0.5, True)); c.vl(bx, by_, ln, GOLD(1, True)); c.vl(bx + 2, by_, ln, GOLD(-1.5, True))
        c.hl(bx, by_ - 1, 3, GOLD(0.5, True)); c.p(bx + 1, by_ + 2, PARCH(1.5, True)); c.p(bx + 1, by_ + 5, PARCH(1.5, True))
    c.rect(201, 67, 17, 8, WOOD(1.5, True)); c.frame(201, 67, 17, 8, WOOD(-1, True))
    for yy in range(68, 74, 2):
        for xx in range(202 + (yy // 2) % 2, 217, 2):
            c.p(xx, yy, WOOD(2.5, True)); c.p(xx, yy + 1, WOOD(0.5, True))
    c.hl(201, 67, 17, WOOD(2.5, True))

    # ---------------- dorr till gatan
    with lit(0):
        dx, dy, dw, dh = 224, 38, 25, 60
        c.rect(dx - 1, dy - 2, dw + 2, 2, WOOD(0.5)); c.hl(dx - 1, dy - 2, dw + 2, WOOD(1.5))
        c.rect(dx, dy, dw, dh, TEAL(-1)); c.vl(dx, dy, dh, TEAL(0)); c.vl(dx + dw - 1, dy, dh, OUTL)
        c.rect(dx + 2, dy + 2, dw - 4, dh - 3, TEAL(0)); c.vl(dx + 2, dy + 2, dh - 3, TEAL(1))
        gx, gy, gw, gh = dx + 5, dy + 5, dw - 10, 22
        night_sky(c, gx, gy, gw, gh, fog_from=0.7, stars=((3, 3), (11, 6)))
        c.frame(gx - 1, gy - 1, gw + 2, gh + 2, TEAL(-1.5))
        # halvgardin i spets
        c.rect(gx, gy + 11, gw, 11, WHITE(1)); c.hl(gx, gy + 11, gw, WOOD(0))
        for k in range(gx, gx + gw, 3):
            c.vl(k, gy + 12, 10, WHITE(0)); c.p(k + 1, gy + 21, NIGHT2)
        c.rect(dx + 5, dy + 33, dw - 10, 21, TEAL(-0.5)); c.hl(dx + 5, dy + 33, dw - 10, TEAL(-1.5)); c.vl(dx + 5, dy + 33, 21, TEAL(-1.5))
        c.hl(dx + 6, dy + 53, dw - 11, TEAL(1)); c.vl(dx + dw - 6, dy + 34, 20, TEAL(1))
        c.rect(dx + 3, dy + 28, 2, 5, GOLD(0)); c.p(dx + 3, dy + 28, GOLD(2)); c.p(dx + 4, dy + 32, GOLD(-1.5))
    c.rect(dx - 1, FLOOR - 1, dw + 2, 2, STONE(0, True)); c.hl(dx - 1, FLOOR - 1, dw + 2, STONE(1, True))
    nail(c, 228, 15)

    base = c
    anims = [
        {'id': 'oven', 'rect': (40, 54, 29, 25), 'n': 8, 'fps': 8, 'draw': oven_draw},
        {'id': 'steam', 'rect': (119, 33, 15, 15), 'n': 8, 'fps': 6, 'draw': steam_draw},
        {'id': 'lamp', 'rect': (152, 9, 11, 18), 'n': 2, 'fps': 3, 'draw': lamp_draw},
    ]
    meta = {
        "outdoor": False,
        "spots": [
            {"id": "s1", "x": 54, "y": 128, "on": "floor"},
            {"id": "s2", "x": 100, "y": 132, "on": "floor"},
            {"id": "s3", "x": 142, "y": 131, "on": "floor"},
            {"id": "s4", "x": 196, "y": 130, "on": "floor"},
            {"id": "s5", "x": 139, "y": 80, "on": "table"},
            {"id": "s6", "x": 187, "y": 77, "on": "table"},
            {"id": "s7", "x": 228, "y": 36, "on": "wall"},
        ],
        "fixtures": [
            {"id": "oven", "x": 24, "y": 26, "w": 62, "h": 72},
            {"id": "window", "x": 108, "y": 14, "w": 41, "h": 41},
            {"id": "table", "x": 105, "y": 72, "w": 48, "h": 35},
            {"id": "counter", "x": 158, "y": 58, "w": 61, "h": 47},
            {"id": "door", "x": 223, "y": 36, "w": 27, "h": 62},
        ],
        "lights": [
            {"x": 54, "y": 68, "r": 34, "c": "#f2b134"},
            {"x": 157, "y": 19, "r": 20, "c": "#ffd98a"},
        ],
    }
    return finish('bakery', base, anims, meta)
