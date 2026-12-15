# -*- coding: utf-8 -*-
"""Mirabels spatalt (inne). 264 x 136."""
import math
from ind import *

W, H = 264, 136
FLOOR = 98
THREAD = hx('8c7654')
TX, TY = 136, 79             # bordsskivans mitt
LAMP = (136, 0)              # massingslampans kedja (mitt, topp)
CANDLE = (114, 78)           # ljuset pa bordet (mitt, underkant)
CENSER = (91, 98)            # rokelsekarets fot (mitt, golv)
DOOR_CX, DOOR_TOP = 217, 27


# ---------------------------------------------------------------- talt

def tent_wall(c):
    """Taltduk i breda vader med veck, broderad bard och fall."""
    for x in range(W):
        k = (x + 8) // 22
        rel = (x + 8) % 22
        t = 0 if k % 2 == 0 else -0.5
        if rel == 0:
            tt = t - 1                     # som
        elif rel == 1:
            tt = t + 0.5
        elif rel in (8, 9):
            tt = t + 0.5                   # veckets rygg
        elif rel in (13, 14, 15):
            tt = t - 0.5                   # veckets dal
        else:
            tt = t
        c.vl(x, 0, FLOOR, PURP(tt))
    # broderad bard: morkbla med guldromber
    c.rect(0, 60, W, 7, BLUE(-0.5))
    c.hl(0, 59, W, GOLD(-0.5)); c.hl(0, 67, W, GOLD(-1.5))
    for x in range(2, W, 10):
        c.art(x, 61, ["..g..", ".gGg.", "gGGGg", ".gGg.", "..g.."], {'g': GOLD(-0.5), 'G': GOLD(0.5)})
        c.p(x + 7, 63, GOLD(-1))
    # fall nertill med stygn
    c.rect(0, 93, W, 5, PURP(-1))
    c.hl(0, 93, W, PURP(-1.5))
    for x in range(1, W, 4):
        c.hl(x, 95, 2, GOLD(-1.5))


def pelmet(c):
    """Taltets takkant: vinrod kappa med uddar, guldkant och tofsar."""
    c.rect(0, 0, W, 5, PURP(-1.5, True))
    for x in range(0, W, 22):
        c.line(x + 14, 0, x + 14 + (x - 132) // 40, 4, PURP(-2, True))
    for x in range(W):
        f = (x + 1) % 14
        d = int(round(4.4 * math.sqrt(max(0.0, 1 - ((f - 6.5) / 7.2) ** 2))))
        for j in range(d + 1):
            c.p(x, 5 + j, RED(0.5 if (j == 0) else (0 if f < 9 else -0.5), True))
        c.p(x, 5 + d + 1, GOLD(0 if f < 9 else -1, True))
        c.p(x, 5 + d + 2, INK)
        if f == 0:
            c.p(x, 7, GOLD(0.5, True)); c.p(x, 8, GOLD(0.5, True)); c.p(x, 9, GOLD(-0.5, True)); c.p(x, 10, INK)
    c.hl(0, 5, W, RED(1.5, True))


def star_curtain(c):
    """Tungt morkblatt draperi med broderade stjarnor och manar; skymmer en vra bakom."""
    x0, x1, y0 = 3, 46, 12
    w = x1 - x0 + 1
    with lit(0):
        curtain(c, x0, y0 + 2, w, FLOOR + 1 - y0 - 2, BLUE, -0.5, 'l')
    # stang med ringar
    c.rect(0, y0, x1 + 4, 2, GOLD(-0.5, True)); c.hl(0, y0, x1 + 4, GOLD(0.5, True)); c.p(x1 + 4, y0, GOLD(1.5, True)); c.p(x1 + 4, y0 + 1, GOLD(-1.5, True))
    for rx in range(x0 + 3, x1, 8):
        c.p(rx, y0 - 1, GOLD(0, True)); c.p(rx, y0 + 2, GOLD(-1, True)); c.p(rx - 1, y0 + 2, INK)
    # broderier
    star = ["..g..", "..g..", "ggGgg", "..g..", "..g.."]
    small = [".g.", "gGg", ".g."]
    moon = [".gg..", "gG...", "gG...", "gG...", ".gg.."]
    pal = {'g': GOLD(0, True), 'G': GOLD(1.5, True)}
    for (sx, sy, kind) in ((28, 22, star), (37, 36, small), (30, 48, moon), (40, 60, star), (27, 70, small), (35, 82, star),
                           (12, 30, moon), (18, 54, star), (8, 72, small), (15, 84, small), (42, 20, small), (26, 34, small)):
        c.art(sx, sy, kind, pal)
    # frans nertill
    for x in range(x0, x1 + 1):
        c.p(x, FLOOR - 1, GOLD(-0.5, True))
        c.p(x, FLOOR, GOLD(0 if x % 2 == 0 else -1.5, True))
        c.p(x, FLOOR + 1, OUTL)
    c.vl(x1 + 1, y0 + 2, FLOOR - y0 - 2, OUTL)


def rope_y(x):
    t = (x - 48) / 148.0
    return int(round(13 + 5 * 4 * t * (1 - t)))


def amulets(c):
    """Snore tvars over taltet med torkade orter och amuletter. En krok ar tom (vaggplatsen)."""
    for x in range(48, 197):
        c.p(x, rope_y(x), THREAD)
    herb = [".g.g.", "gdgdg", "ggdgg", ".gdg.", ".gdg.", "..t..", "..t.."]
    herb2 = ["..p..", ".pgp.", ".gpg.", "pgdgp", ".gdg.", "..d..", "..t.."]

    def hang(x, ln):
        y = rope_y(x)
        c.vl(x, y + 1, ln, THREAD)
        return y + 1 + ln
    # orter (hanger upp och ner)
    for (x, rows, pal) in ((54, herb, {'g': GREEN(0, True), 'd': GREEN(-1, True), 't': THREAD}),
                           (111, herb2, {'g': GREEN(0, True), 'd': GREEN(-1, True), 'p': PURP(1.5, True), 't': THREAD}),
                           (160, herb, {'g': PARCH(-0.5, True), 'd': PARCH(-1.5, True), 't': THREAD}),
                           (186, herb2, {'g': GREEN(0.5, True), 'd': GREEN(-0.5, True), 'p': GOLD(1, True), 't': THREAD})):
        y = hang(x, 1)
        c.art(x - 2, y, rows[::-1], pal)
    # amuletter
    y = hang(72, 3)                                   # manskara i massing
    c.art(70, y, [".gG.", "gG..", "g...", "gd..", ".gd."], {'g': GOLD(0, True), 'G': GOLD(1.5, True), 'd': GOLD(-1, True)})
    y = hang(122, 2)                                  # oga i bla glas
    c.art(120, y, [".bbb.", "bwkwb", ".bbb."], {'b': BLUE(1, True), 'w': WHITE(2, True), 'k': INK})
    c.p(122, y + 3, THREAD); c.p(122, y + 4, GOLD(0, True))
    y = hang(150, 3)                                  # stjarna
    c.art(148, y, ["..g..", "ggGgg", ".gGg.", "g...g"], {'g': GOLD(0, True), 'G': GOLD(1.5, True)})
    y = hang(172, 1)                                  # mynt pa rad
    for k in range(3):
        c.p(172, y + k * 3, GOLD(1.5, True)); c.p(173, y + k * 3, GOLD(0, True)); c.p(172, y + k * 3 + 1, GOLD(-0.5, True)); c.p(173, y + k * 3 + 1, GOLD(-1.5, True))
        c.p(172, y + k * 3 + 2, THREAD)
    y = hang(100, 2)                                  # fjadrar
    c.art(99, y, ["w..", "ww.", "wf.", ".f.", ".t."], {'w': WHITE(1.5, True), 'f': WHITE(0, True), 't': THREAD})
    # tom krok for vaggplatsen
    y = hang(62, 16)
    c.p(62, y, IRON(2, True)); c.p(62, y + 1, IRON(1, True)); c.p(63, y + 2, IRON(1, True)); c.p(64, y + 1, IRON(0, True))


def jar(c, x, yb, ramp, h=8, w=5, lid=None):
    y0 = yb - h
    c.rect(x, y0 + 2, w, h - 2, ramp(0, True)); c.vl(x, y0 + 2, h - 2, ramp(1, True)); c.vl(x + w - 1, y0 + 2, h - 2, ramp(-1, True))
    c.hl(x, y0 + 1, w, PARCH(1, True)); c.hl(x + 1, y0, w - 2, (lid or PARCH)(0, True))
    c.rect(x + 1, y0 + 4, w - 2, 2, PARCH(2, True))
    c.p(x + 1, y0 + 3, ramp(2, True))
    c.hl(x, yb - 1, w, ramp(-1, True))


def hanging_shelf(c):
    """Tva hyllplan i rep, fulla av burkar och flaskor."""
    x0, x1 = 78, 104
    for rx in (x0 + 2, x1 - 2):
        for y in range(rope_y(rx) + 1, 55):
            c.p(rx, y, THREAD if y % 3 else PARCH(-1.5, True))
    for sy in (37, 53):
        with lit(0.5):
            c.rect(x0, sy, x1 - x0 + 1, 2, WOOD(1)); c.hl(x0, sy, x1 - x0 + 1, WOOD(2)); c.hl(x0 + 1, sy + 2, x1 - x0 - 1, INK)
            c.p(x0, sy + 1, WOOD(0)); c.p(x1, sy + 1, WOOD(0))
        for rx in (x0 + 2, x1 - 2):
            c.p(rx, sy, THREAD); c.p(rx, sy + 1, PARCH(-1.5, True))
    c.p(x0 + 2, 55, THREAD); c.p(x0 + 2, 56, THREAD); c.p(x1 - 2, 55, THREAD); c.p(x1 - 2, 56, THREAD)      # knutar
    # ovre planet
    jar(c, 82, 37, TEAL, 8, 5)
    jar(c, 88, 37, GOLD, 9, 6, lid=RED)
    bottle(c, 95, 37, PURP, 10, 4)
    c.p(100, 36, PARCH(1, True)); c.p(100, 35, PARCH(2, True)); c.p(101, 36, PARCH(0, True))                 # liten snacka
    # nedre planet
    bottle(c, 82, 53, RED, 9, 4)
    jar(c, 87, 53, GREEN, 7, 5)
    jar(c, 93, 53, PURP, 8, 5, lid=GOLD)
    c.art(99, 49, ["k.k", "kkk", "kkk", ".k."], {'k': IRON(1, True)})                                          # liten mortel
    c.p(99, 49, IRON(2.5, True)); c.line(101, 46, 100, 49, WOOD(1.5, True))


def tent_window(c):
    """Fonsterglugg i duken: upprullad lucka, natthimmel med mane."""
    wx, wy, ww, wh = 166, 29, 27, 24
    night_sky(c, wx + 2, wy + 2, ww - 4, wh - 4, fog_from=0.7, moon=(15, 7, 4),
              stars=((3, 3), (7, 9), (20, 2), (21, 12), (10, 2)))
    # takas med en tand ruta langt bort
    for i, ry in enumerate((16, 15, 14, 13, 14, 15, 16)):
        c.vl(wx + 3 + i, wy + 2 + ry, 20 - ry, NIGHT1)
    c.p(wx + 6, wy + 18, F_GOLD)
    # fallad kant runt gluggen
    c.frame(wx, wy, ww, wh, PURP(-1.5)); c.frame(wx + 1, wy + 1, ww - 2, wh - 2, PURP(1))
    c.hl(wx + 1, wy + wh - 2, ww - 2, PURP(1.5)); c.vl(wx + 1, wy + 1, wh - 2, PURP(0))
    for k in range(wx + 2, wx + ww - 2, 3):
        c.p(k, wy + wh - 2, GOLD(-0.5)); c.p(k, wy + 1, GOLD(-1.5))
    # kryss av tunna pinnar
    c.vl(wx + ww // 2, wy + 2, wh - 4, WOOD(-1.5)); c.hl(wx + 2, wy + wh // 2, ww - 4, WOOD(-1.5))
    glass_glint(c, wx + 4, wy + 4, 2)
    # upprullad lucka
    with lit(0.5):
        c.rect(wx - 1, wy - 5, ww + 2, 5, PURP(0.5)); c.hl(wx - 1, wy - 5, ww + 2, PURP(1.5)); c.hl(wx, wy - 4, ww, PURP(1))
        c.hl(wx - 1, wy - 1, ww + 2, PURP(-1)); c.p(wx - 1, wy - 5, PURP(-0.5)); c.p(wx + ww, wy - 5, PURP(-0.5))
        c.p(wx - 1, wy - 3, PURP(-1.5)); c.p(wx, wy - 3, PURP(1.5)); c.p(wx + ww, wy - 3, PURP(-1.5))
    for tx in (wx + 5, wx + ww - 6):
        c.vl(tx, wy - 6, 7, GOLD(-0.5, True)); c.p(tx, wy - 6, GOLD(1, True)); c.p(tx, wy + 1, GOLD(0, True)); c.p(tx - 1, wy + 1, GOLD(-1, True))


def door_half(y):
    """Oppningens halva bredd pa hojden y (flikarna ar uppbundna vid y 72)."""
    if y <= 72:
        return 2 + 17.0 * ((y - DOOR_TOP) / 45.0) ** 0.8
    return 19 - (y - 72) * 0.07


def tent_door(c):
    """Taltoppningen mot nattmarknaden."""
    cx = DOOR_CX
    lant = {(208, 47): (F_RED, F_DEEP), (219, 50): (F_GOLD, hx('c9861f')), (229, 47): (hx('3fa796'), hx('2a7a72'))}
    for y in range(DOOR_TOP + 1, FLOOR + 1):
        hw = int(round(door_half(y)))
        for x in range(cx - hw, cx + hw + 1):
            # himmel
            col = NIGHT1 if y < 46 or (y == 46 and x % 2 == 0) else NIGHT2
            # hus i silhuett med tanda rutor
            roof = 50 + abs(x - 204) * 2 // 3 if x < 213 else 99
            if y >= roof:
                col = OUTL if y > roof + 1 else hx('4b5d67')
                if y > 57 and x == 212:
                    col = INK
            if x in (201, 202, 203) and 60 <= y <= 64:
                col = F_GOLD if (y > 61 and x != 201) else hx('c9861f')
            if x in (207, 208, 209) and 72 <= y <= 76:
                col = hx('c9861f') if x != 208 else hx('8f5a16')
            # dimma
            if y >= 58 and x >= 214 and col == NIGHT2:
                col = FOG1 if (y > 62 or (x + y) % 2 == 0) else NIGHT2
            # stand med randigt tak
            if 218 <= x <= 240 and 64 <= y <= 70:
                st = ((x - 218) // 4) % 2
                col = (hx('3fa796') if y < 69 else hx('2a7a72')) if st == 0 else (PARCH(1.5, True) if y < 69 else PARCH(0.5, True))
                if y == 70 and (x - 218) % 4 in (0, 3):
                    col = OUTL
            if 220 <= x <= 240 and 71 <= y <= 85:
                col = OUTL
                if x in (220, 221):
                    col = WOOD(-0.5, True)
                if y in (79, 80):
                    col = WOOD(1, True) if y == 79 else WOOD(-0.5, True)
                if y > 80 and (x - 220) % 5 == 2:
                    col = WOOD(-1, True)
                elif y > 80:
                    col = WOOD(-0.5, True)
                if (x, y) in ((226, 73), (226, 74), (227, 73), (227, 74)):
                    col = F_GOLD
                if (x, y) in ((225, 77), (226, 77), (229, 77), (230, 77), (233, 77)):
                    col = F_RED if x < 228 else F_GOLD
                if (x, y) in ((225, 78), (226, 78), (229, 78), (230, 78), (233, 78), (234, 78)):
                    col = F_DEEP if x < 228 else hx('c9861f')
            # kullersten
            if y >= 86:
                row = (y - 86) // 3
                rel = (x + row * 3) % 6
                warm = abs(x - 224) < 9 and y < 93
                if (y - 86) % 3 == 2 or rel == 5:
                    col = OUTL
                elif (y - 86) % 3 == 0:
                    col = hx('8f5a16') if warm else NIGHT2
                else:
                    col = hx('5e4c38') if warm else NIGHT1
            c.p(x, y, col)
    # snore med papperslyktor
    for x in range(cx - 14, cx + 16):
        yy = 45 + int(round(4 * (1 - ((x - 218) / 15.0) ** 2)))
        if abs(x - cx) <= door_half(yy):
            c.p(x, yy, INK)
    for (lx, ly), (col, sh) in lant.items():
        c.rect(lx - 1, ly, 3, 4, col); c.vl(lx + 1, ly, 4, sh); c.p(lx, ly + 1, F_CORE); c.p(lx, ly + 2, F_LIGHT); c.p(lx, ly + 4, hx('c9861f'))
    c.p(206, 32, hx('9cc7e8')) if False else None
    c.p(215, 36, hx('5a8fc7')); c.p(220, 40, hx('9cc7e8'))
    # flikarna: guldband langs kanten, ljus uppvikt insida, veck som foljer kanten
    for y in range(DOOR_TOP - 2, FLOOR + 1):
        hw = int(round(door_half(max(y, DOOR_TOP + 1))))
        for sd in (-1, 1):
            ex = cx + sd * (hw + 1)
            c.p(ex, y, GOLD(0.5 if sd < 0 else -0.5, True))
            c.p(ex + sd, y, PURP(2 if sd < 0 else 1.5, True))
            c.p(ex + sd * 2, y, PURP(1.5 if sd < 0 else 1, True))
            c.p(ex + sd * 3, y, PURP(1, True))
            c.p(ex + sd * 4, y, PURP(0.5, True))
            c.p(ex + sd * 5, y, PURP(-1, True))
            if y > 76:
                c.p(ex + sd * 2, y, PURP(0.5, True))          # hangande veck under knuten
    for sd in (-1, 1):
        ex = cx + sd * 20
        # hopsamlad duk vid knuten
        for (k, a, b) in ((1, 67, 77), (2, 66, 78), (3, 67, 77), (4, 69, 75)):
            c.vl(ex + sd * k, a, b - a + 1, PURP(2 if k < 3 else 1.5, True))
        c.vl(ex + sd * 5, 68, 9, PURP(-1, True))
        c.p(ex + sd * 2, 68, PURP(0.5, True)); c.p(ex + sd * 3, 76, PURP(0.5, True)); c.p(ex + sd * 2, 75, PURP(0.5, True))
        # snodd och tofs
        c.rect(ex + (1 if sd > 0 else -4), 71, 4, 2, GOLD(0, True)); c.hl(ex + (1 if sd > 0 else -4), 71, 4, GOLD(1.5, True))
        tx = ex + sd * 3
        c.vl(tx, 73, 4, GOLD(-0.5, True)); c.rect(tx - 1, 77, 3, 4, GOLD(0, True)); c.vl(tx + 1, 77, 4, GOLD(-1, True)); c.p(tx - 1, 77, GOLD(1.5, True))
        c.p(tx - 1, 81, GOLD(-1, True)); c.p(tx + 1, 81, GOLD(-1.5, True))
    # spetsen: som + liten vimpelknut
    c.vl(cx, 8, DOOR_TOP - 8, PURP(-1.5, True)); c.p(cx, DOOR_TOP - 1, GOLD(0, True)); c.p(cx, DOOR_TOP, GOLD(-1, True))
    # troskel: slitet trasteg
    c.rect(cx - 18, FLOOR - 1, 37, 2, WOOD(0.5, True)); c.hl(cx - 18, FLOOR - 1, 37, WOOD(1.5, True)); c.hl(cx - 18, FLOOR + 1, 37, OUTL)


def drawer_chest(c, x=165, yb=101, w=29, h=17):
    """Lag kryddbyra med sex sma lador."""
    y0 = yb - h
    with lit(0.5):
        c.rect(x, y0, w, h, WOOD(0))
        c.rect(x - 1, y0, w + 2, 3, WOOD(1.5)); c.hl(x - 1, y0, w + 2, WOOD(2.5)); c.hl(x - 1, y0 + 2, w + 2, WOOD(0)); c.hl(x, y0 + 3, w, WOOD(-1.5))
        c.hl(x + 2, y0 + 1, 10, WOOD(2))
        for r in range(2):
            for k in range(3):
                bx = x + 2 + k * 9
                by = y0 + 5 + r * 6
                c.rect(bx, by, 8, 5, WOOD(0.5)); c.hl(bx, by, 8, WOOD(1.5)); c.vl(bx, by, 5, WOOD(1.5))
                c.hl(bx, by + 4, 8, WOOD(-1)); c.vl(bx + 7, by, 5, WOOD(-1))
        c.vl(x, y0 + 3, h - 3, WOOD(1)); c.vl(x + w - 1, y0 + 3, h - 3, WOOD(-1.5))
        c.hl(x, yb - 1, w, OUTL)
    for r in range(2):
        for k in range(3):
            bx = x + 2 + k * 9
            by = y0 + 5 + r * 6
            c.p(bx + 3, by + 2, GOLD(1.5, True)); c.p(bx + 4, by + 2, GOLD(0, True)); c.p(bx + 4, by + 3, GOLD(-1.5, True))
    c.p(x, yb - 1, WOOD(-1, True)); c.p(x + w - 1, yb - 1, WOOD(-1, True))


def cushions(c):
    """Tva golvkuddar for besokaren."""
    shadow(c, 63, 101, 15, 2, [WOOD], -1)
    c.art(50, 92, [
        "..rrrrrrrrrrrrrrrrrrrrrr..",
        ".rRRRRRRRRRRRRRRRRRRRRRrr.",
        "grRRrRRRRRRRgRRRRRRRrRRrdg",
        "grRRRRRRRRRgGgRRRRRRRRrrdg",
        ".rrRRRRRRRRRgRRRRRRRRrrdd.",
        ".rrrrrrrrrrrrrrrrrrrrrddd.",
        "..dddddddddddddddddddddd..",
        "...dddddddddddddddddddd...",
    ], {'r': RED(0, True), 'R': RED(1, True), 'd': RED(-1, True), 'g': GOLD(0, True), 'G': GOLD(1.5, True)})
    c.art(53, 86, [
        "..tttttttttttttttt..",
        ".tTTTTTTTTTTTTTTTtt.",
        "gtTTtTTTTTTTTTtTTtdg",
        "gtTTTTTTTTTTTTTTttdg",
        ".ttTTTTTTTTTTTTttdd.",
        "..dddddddddddddddd..",
    ], {'t': TEAL(0.5, True), 'T': TEAL(1.5, True), 'd': TEAL(-0.5, True), 'g': GOLD(0, True)})


def censer_body(c):
    """Rokelsekar i massing pa en smal trefot."""
    x, yb = CENSER
    shadow(c, x, yb + 1, 8, 2, [WOOD], -1)
    # trefot
    c.vl(x, yb - 6, 3, GOLD(-1, True)); c.hl(x - 1, yb - 5, 3, GOLD(0, True)); c.p(x - 1, yb - 5, GOLD(1.5, True))
    for sd in (-1, 1):
        c.p(x + sd, yb - 3, GOLD(-1, True)); c.p(x + sd * 2, yb - 2, GOLD(-1 if sd > 0 else 0, True))
        c.p(x + sd * 3, yb - 1, GOLD(-1 if sd > 0 else 0, True)); c.p(x + sd * 4, yb, GOLD(-1.5 if sd > 0 else -0.5, True))
    c.p(x, yb - 3, GOLD(0, True)); c.p(x, yb - 2, GOLD(-1.5, True)); c.p(x, yb - 1, GOLD(-1.5, True)); c.p(x, yb, GOLD(-1.5, True))
    # karet
    c.art(x - 4, yb - 17, [
        "....g....",
        "...gGg...",
        "..gGGgd..",
        ".gGkGkgd.",
        ".gGGGggd.",
        "gGkGkGkgd",
        "GGGGGgggd",
        "ggggggddd",
        ".gGGggdd.",
        "..gggdd..",
        "...gdd...",
    ], {'g': GOLD(0, True), 'G': GOLD(1.5, True), 'd': GOLD(-1.5, True), 'k': F_DEEP})
    c.p(x - 1, yb - 12, F_ORANGE); c.p(x + 1, yb - 14, F_RED)


def smoke_draw(c, t, n):
    """Rok ur rokelsekaret: tva slingor som ringlar uppat och tunnas ut."""
    x0, y0 = CENSER[0], CENSER[1] - 18
    ph = 2 * math.pi * t / float(n)
    for (wi, off, amp0) in ((0, 0.0, 1.0), (1, math.pi, 0.7)):
        for k in range(0, 13 - wi * 3):
            amp = amp0 * (0.4 + k * 0.2)
            x = x0 + int(round(math.sin(k * 0.62 - ph + off) * amp)) + (wi * 2 - 1 if k > 6 else 0)
            y = y0 - k
            u = (k + t * 2 + wi * 3) % 8
            if k > 8 and u in (5, 6, 7):
                continue                               # slingan slapper uppat
            if k > 5 and u == 7:
                continue
            col = FOG4 if k < 4 else (FOG3 if k < 8 else (FOG2 if k < 11 else FOG1))
            c.p(x, y, col)
            if k in (3, 4, 5, 6) and wi == 0:
                c.p(x + 1, y, FOG2 if k < 5 else FOG1)


def rug(c):
    """Stor monstrad matta i perspektiv: bard, rutnat av romber och en medaljong i mitten."""
    y0, y1 = 101, 133
    for y in range(y0, y1 + 1):
        v = (y - y0) / float(y1 - y0)
        hw = 77 + 22 * v
        xa = int(round(TX - hw)); xb = int(round(TX + hw))
        for x in range(xa, xb + 1):
            u = (x - TX) / hw
            au = abs(u)
            if au > 0.965 or v < 0.045 or v > 0.955:
                col = GOLD(0, True)
            elif au > 0.89 or v < 0.17 or v > 0.85:
                # bard: blagron med gradde-rutor
                col = TEAL(0.5, True)
                if au > 0.89 and v >= 0.17 and v <= 0.85:
                    if int(v * 14) % 2 == 0 and 0.905 < au < 0.95:
                        col = PARCH(1, True)
                else:
                    vv = v if v < 0.5 else 1 - v
                    if int((u + 1) * 16) % 2 == 0 and 0.075 < vv < 0.14:
                        col = PARCH(1, True)
            elif au > 0.865 or v < 0.205 or v > 0.815:
                col = GOLD(0.5, True)
            else:
                m = (u / 0.30) ** 2 + ((v - 0.51) / 0.27) ** 2
                if m < 1.0:
                    if m > 0.78:
                        col = GOLD(0.5, True)
                    elif m > 0.5:
                        col = TEAL(0.5, True)
                    elif m > 0.36:
                        col = PARCH(1, True)
                    elif abs(u) / 0.30 + abs(v - 0.51) / 0.27 < 0.36:
                        col = GOLD(1.5, True)
                    else:
                        col = RED(1, True)
                else:
                    a = u * 5.5
                    b = (v - 0.51) * 3.4
                    d = abs((a + 0.5) % 1.0 - 0.5) * 2 + abs((b + 0.5) % 1.0 - 0.5) * 2
                    if d < 0.3:
                        col = GOLD(0.5, True)
                    elif d < 0.62:
                        col = RED(1.5, True)
                    else:
                        col = RED(0.5, True)
            c.p(x, y, col)
        # fransar pa kortsidorna
        if (y - y0) % 2 == 0:
            c.p(xa - 1, y, PARCH(0.5, True)); c.p(xa - 2, y, PARCH(-0.5, True))
            c.p(xb + 1, y, PARCH(0.5, True)); c.p(xb + 2, y, PARCH(-0.5, True))
    hw = 77 + 22
    c.hl(int(TX - hw), y1 + 1, int(hw * 2) + 1, OUTL)


def table(c):
    """Runt bord med blagron duk i veck, guldbroderad fall; tom stallning for kristallkulan."""
    rx, ry = 28, 5
    hem = 105
    tint(c, rect_pts(TX - rx + 1, hem + 1, rx * 2 - 1, 2), [RED, GOLD, TEAL, PARCH, WOOD], -1)
    tint(c, rect_pts(TX - rx + 5, hem + 3, rx * 2 - 9, 1), [RED, GOLD, TEAL, PARCH, WOOD], -0.5)
    # dukens sida: veck i ton, fall i uddar
    for x in range(TX - rx, TX + rx + 1):
        u = (x - TX) / float(rx)
        ytop = TY + int(round(ry * math.sqrt(max(0.0, 1 - u * u))))
        f = (x - TX + 60) % 8
        t = (0.5, 1, 0.5, 0, -0.5, -1, -0.5, 0)[f]
        t += 0.5 if u < -0.45 else (-0.5 if u > 0.5 else 0)
        yb = hem - (1 if f in (4, 5, 6) else 0) - (1 if abs(u) > 0.9 else 0)
        for y in range(ytop, yb + 1):
            c.p(x, y, TEAL(t - (0.5 if y < ytop + 2 else 0), True))
        # broderad bard: guldlinje + manfaser
        c.p(x, yb - 5, GOLD(-0.5 if t < 0 else 0, True))
        c.p(x, yb, GOLD(0 if f < 4 else -1, True))
        c.p(x, yb + 1, OUTL)
        if f == 1:
            c.p(x, yb - 3, GOLD(1, True)); c.p(x, yb - 2, GOLD(0, True)); c.p(x + 1, yb - 3, GOLD(0, True))
    c.vl(TX - rx - 1, TY + 1, hem - TY - 2, OUTL); c.vl(TX + rx + 1, TY + 1, hem - TY - 2, OUTL)
    # skivan (duken ovanpa): ljus ellips med guldbard langs kanten
    for y in range(TY - ry, TY + ry + 1):
        v = (y - TY) / float(ry)
        hw = int(round(rx * math.sqrt(max(0.0, 1 - ((y - TY) / (ry + 0.6)) ** 2))))
        for x in range(TX - hw, TX + hw + 1):
            u = (x - TX) / float(rx)
            d = u * u + v * v
            col = TEAL(1.5, True)
            if d > 0.80:
                col = GOLD(0, True) if d < 0.9 else TEAL(1, True)
            elif (u + 0.25) ** 2 + (v + 0.3) ** 2 < 0.12:
                col = TEAL(2, True)
            if x > TX + hw - 2 and v > -0.3:
                col = TEAL(0.5, True)
            c.p(x, y, col)
        c.p(TX - hw - 1, y, OUTL); c.p(TX + hw + 1, y, OUTL)
    c.hl(TX - 14, TY - ry - 1, 29, OUTL)
    # tom stallning for kristallkulan (massing, pa en liten sammetsduk)
    sx, sy = 123, 78
    c.hl(sx - 7, sy, 15, PURP(0.5, True)); c.hl(sx - 6, sy + 1, 13, PURP(-0.5, True)); c.hl(sx - 5, sy - 1, 11, PURP(1.5, True))
    c.art(sx - 4, sy - 9, [
        "G.......d",
        "G.......d",
        "Gg.....gd",
        ".GgggggD.",
        "..GgggD..",
        "...GgD...",
        "...GgD...",
        "..GgggD..",
        ".GgggggDd",
    ], {'g': GOLD(0, True), 'G': GOLD(1.5, True), 'd': GOLD(-1.5, True), 'D': GOLD(-1, True)})
    # tre kort (symboler, ingen text)
    for (kx, ky, sym) in ((131, 81, RED(0.5, True)), (137, 82, BLUE(1, True)), (143, 81, GOLD(0, True))):
        c.rect(kx, ky - 1, 5, 3, PARCH(2, True)); c.hl(kx, ky + 1, 5, PARCH(0.5, True)); c.p(kx + 2, ky, sym)
        c.p(kx + 4, ky - 1, PARCH(1, True))
    # ljus i stake
    candle(c, CANDLE[0], CANDLE[1], h=6, lit_=False)


BRASS = [
    "....k....",
    "...ggg...",
    "..gGGgd..",
    ".gGyGydd.",
    "gGyYyYygd",
    "gyYcYcYyd",
    "gGyYyYygd",
    ".gGyGydd.",
    "..gGgdd..",
    "...gdd...",
    "....g....",
    "....r....",
    "...rRr...",
    "....r....",
]


def lamp_draw(c, t, n):
    """Genombruten massingslampa i kedja over bordet."""
    x, y = LAMP
    for k in range(6, 12):
        c.p(x, y + k, IRON(1, True) if k % 2 == 0 else IRON(-1, True))
    pal = {'k': IRON(0, True), 'g': GOLD(0, True), 'G': GOLD(1.5, True), 'd': GOLD(-1.5, True), 'y': F_GOLD, 'Y': F_LIGHT,
           'c': F_CORE, 'r': RED(0, True), 'R': RED(1.5, True)}
    if t % 2 == 1:
        pal['y'] = F_LIGHT; pal['Y'] = F_CORE
    c.art(x - 4, y + 12, BRASS, pal)


def candle_draw(c, t, n):
    candle_flame(c, CANDLE[0], CANDLE[1] - 9, t)


def edges(c):
    """Kanterna (far beskaras): taltstang med rep till hoger."""
    with lit(-0.5):
        c.rect(248, 8, 4, FLOOR - 7, WOOD(0)); c.vl(248, 8, FLOOR - 7, WOOD(1)); c.vl(251, 8, FLOOR - 7, WOOD(-1.5))
        for k in range(20, FLOOR - 8, 23):
            c.vl(250, k, 9, WOOD(-0.5))
        c.hl(247, FLOOR, 6, OUTL)
    # lavendel pa stangen
    c.vl(257, 24, 3, THREAD)
    c.art(255, 27, [".g.g.", "ggdgg", ".gdg.", ".pgp.", "pgpgp", ".p.p."], {'g': GREEN(0), 'd': GREEN(-1), 'p': PURP(1.5)})


def build():
    c = Canvas(W, H)
    tent_wall(c)
    floor_planks(c, FLOOR, H, tone=0)
    lx, ly = LAMP[0], LAMP[1] + 18
    relight(c, (0, 0, W, FLOOR), [PURP, BLUE, GOLD], [(lx, ly + 8, 124, 2.6, 1.0), (CANDLE[0], 70, 30, 0.6, 1.0)], amb=-0.4, hi=1.0)
    relight(c, (0, FLOOR, W, H), [WOOD], [(lx, 106, 100, 2.4, 0.45)], amb=-0.9)
    pelmet(c)
    edges(c)
    star_curtain(c)
    amulets(c)
    hanging_shelf(c)
    tent_window(c)
    tent_door(c)
    rug(c)
    # lampans sken pa mattan: mitten ljus, kanterna ett steg morkare (samma bandade ljus som golvet)
    relight(c, (20, 101, 252, 135), [RED, GOLD, TEAL, PARCH], [(TX, 113, 150, 2.0, 0.3)], amb=-1.0, hi=0)
    drawer_chest(c)
    cushions(c)
    censer_body(c)
    table(c)

    anims = [
        {'id': 'smoke', 'rect': (CENSER[0] - 7, CENSER[1] - 30, 15, 13), 'n': 8, 'fps': 6, 'draw': smoke_draw},
        {'id': 'candle', 'rect': (CANDLE[0] - 4, CANDLE[1] - 18, 9, 10), 'n': 4, 'fps': 6, 'draw': candle_draw},
        {'id': 'lamp', 'rect': (LAMP[0] - 5, LAMP[1] + 6, 11, 21), 'n': 2, 'fps': 3, 'draw': lamp_draw},
    ]
    meta = {
        "outdoor": False,
        "spots": [
            {"id": "s1", "x": 40, "y": 127, "on": "floor"},
            {"id": "s2", "x": 92, "y": 131, "on": "floor"},
            {"id": "s3", "x": 150, "y": 132, "on": "floor"},
            {"id": "s4", "x": 208, "y": 127, "on": "floor"},
            {"id": "s5", "x": 149, "y": 80, "on": "table"},
            {"id": "s6", "x": 179, "y": 84, "on": "table"},
            {"id": "s7", "x": 62, "y": 58, "on": "wall"},
        ],
        "fixtures": [
            {"id": "curtain", "x": 24, "y": 12, "w": 23, "h": 87},
            {"id": "shelf", "x": 78, "y": 26, "w": 27, "h": 30},
            {"id": "table", "x": 107, "y": 70, "w": 59, "h": 36},
            {"id": "lamp", "x": 130, "y": 6, "w": 13, "h": 21},
            {"id": "window", "x": 165, "y": 23, "w": 29, "h": 31},
            {"id": "door", "x": 197, "y": 27, "w": 41, "h": 72},
        ],
        "lights": [
            {"x": LAMP[0], "y": LAMP[1] + 17, "r": 28, "c": "#f2b134"},
            {"x": CANDLE[0], "y": CANDLE[1] - 11, "r": 14, "c": "#ffd98a"},
            {"x": CENSER[0], "y": CENSER[1] - 12, "r": 8, "c": "#e06a4f"},
        ],
    }
    final, entry = finish('teller', c, anims, meta)
    return entry, final.im
