# -*- coding: utf-8 -*-
"""Stadsbiblioteket."""
from lib import *

W, H = 264, 136
FLOOR = 98

# jordglobens "kontinenter" som en remsa man rullar forbi (pahittade former)
LAND = [
    "................................",
    "...gggg..........ggg............",
    "..gggggg........ggggg......gg...",
    "..ggggggg.......gggggg....gggg..",
    "...ggggg.........ggggg....ggggg.",
    "....ggg...gg......ggg......ggg..",
    ".....g...gggg......gg.......g...",
    ".........gggg.......g...........",
    "..........ggg...........ggg.....",
    "...gg......g...........ggggg....",
    "..gggg..................ggg.....",
    "...gg...........gg..............",
    "................................",
]


def globe_draw(c, t, n):
    cx, cy, r = 201, 75, 8
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy <= r * r + 2:
                # kulans yta -> langd/bredd
                hw = math.sqrt(max(1.0, r * r + 2 - dy * dy))
                lon = int((dx / hw) * 7 + 8 + t * 32 / n) % 32
                lat = int((dy + r) * 12 / (2 * r + 1))
                land = LAND[lat][lon] == 'g'
                d = (dx + 3) ** 2 + (dy + 3) ** 2
                if land:
                    col = GREEN(1, True) if d < 30 else (GREEN(0, True) if d < 110 else GREEN(-1, True))
                else:
                    col = BLUE(1.5, True) if d < 14 else (BLUE(1, True) if d < 60 else (BLUE(0, True) if d < 130 else BLUE(-1, True)))
                c.p(cx + dx, cy + dy, col)
    c.p(cx - 4, cy - 5, WHITE(2, True)); c.p(cx - 5, cy - 4, WHITE(2, True))
    # meridianbage i massing framfor
    for dy in range(-r - 1, r + 2):
        xx = cx + int(round(math.sqrt(max(0, (r + 1.5) ** 2 - dy * dy))))
        c.p(xx, cy + dy, GOLD(0, True)); c.p(xx + 1, cy + dy, GOLD(-1.5, True))
    c.p(cx, cy - r - 2, GOLD(1, True)); c.p(cx, cy + r + 2, GOLD(0, True))


def cloud_draw(c, t, n):
    # en molnslinga driver forbi manen bakom blysprojsen
    sky = (NIGHT1, FOG5, FOG4, hx('9cc7e8'))
    x0 = 106 - 14 + t * 44 // n
    for (dy, a, b) in ((24, 2, 12), (25, 0, 15), (26, 3, 13), (27, 6, 10)):
        for x in range(x0 + a, x0 + b):
            if 106 <= x < 136 and c.get(x, dy) in sky:
                c.p(x, dy, NIGHT2)


def moth_draw(c, t, n):
    # ljuskronans lagor + en mal som kretsar kring dem
    for i, x in enumerate((174, 181, 188)):
        candle_flame(c, x, 17, t + i)
    a = 2 * math.pi * t / n
    mx = 181 + int(round(11 * math.cos(a)))
    my = 14 + int(round(3 * math.sin(a)))
    behind = math.sin(a) < 0
    col = PARCH(0, True) if behind else PARCH(2, True)
    c.p(mx, my, col)
    if t % 2 == 0:
        c.p(mx - 1, my - 1, col); c.p(mx + 1, my - 1, col)
    else:
        c.p(mx - 1, my, col); c.p(mx + 1, my, col)


def lamp_draw(c, t, n):
    # lampans sken under den grona skarmen andas lite
    cols = [F_LIGHT, F_CORE, F_LIGHT, F_GOLD][t % 4]
    c.hl(143, 67, 9, cols)
    c.hl(144, 68, 7, F_LIGHT if t % 4 != 3 else F_GOLD)
    if t % 4 == 1:
        c.hl(145, 69, 5, F_LIGHT)


def sconce_draw(c, t, n):
    candle_flame(c, 37, 24, t + 2)


def build():
    c = Canvas(W, H)
    # ---------------- vagg: vinrod tapet, panel nertill
    c.rect(0, 0, W, FLOOR, PURP(-0.5))
    for x in range(2, W, 10):
        for y in range(12, 64, 10):
            yy = y + ((x // 10) % 2) * 5
            c.art(x, yy, [".a.", "a.a", ".a.", ".b."], {'a': PURP(0), 'b': PURP(-1)})
    c.rect(0, 0, W, 8, WOOD(-0.5)); c.hl(0, 5, W, WOOD(0.5)); c.hl(0, 6, W, WOOD(-1.5)); c.hl(0, 7, W, WOOD(-2))
    wainscot(c, 0, W, 66, FLOOR, tone=0, board=9)
    floor_planks(c, FLOOR, H, tone=0)
    wall_lights = [(147, 68, 76, 2.4, 1.0), (181, 18, 60, 2.0, 1.0), (37, 22, 30, 1.6, 1.0)]
    relight(c, (0, 0, W, FLOOR), [PURP, WOOD], wall_lights, amb=-0.9, hi=1.5)
    floor_lights = [(160, 104, 76, 2.5, 0.45)]
    relight(c, (0, FLOOR, W, H), [WOOD], floor_lights, amb=-0.9)

    # ---------------- lang matta
    ry0, ry1 = 110, 126
    for y in range(ry0, ry1):
        k = y - ry0
        c.hl(0, y, W, RED(0, True))
    c.hl(0, ry0, W, RED(1, True)); c.hl(0, ry1 - 1, W, RED(-1.5, True))
    c.hl(0, ry0 + 2, W, GOLD(-0.5, True)); c.hl(0, ry1 - 3, W, GOLD(-1, True))
    for x in range(6, W, 14):
        c.art(x - 3, ry0 + 5, ["...g...", "..gpg..", ".gpppg.", "..gpg..", "...g..."], {'g': GOLD(-0.5, True), 'p': PURP(0, True)})
    relight(c, (0, ry0, W, ry1), [RED, GOLD, PURP], [(160, 112, 80, 1.3, 0.5)], amb=0.0)

    # ---------------- manljus genom fonstret: kall ruta pa golv och matta
    moon = []
    for y in range(FLOOR + 2, H - 2):
        k = y - FLOOR
        xa = 100 + k // 2; xb = 128 + k
        for x in range(xa, xb):
            u = (x - xa) / float(xb - xa)
            v = (y - FLOOR - 2) / float(H - 4 - FLOOR)
            if abs(u - 0.5) < 0.035 or abs(v - 0.5) < 0.04:
                continue                                         # sprojsens skugga
            moon.append((x, y))
    remap(c, moon, WOOD, STONE, 0.5)
    remap(c, moon, RED, BLUE, 0.5)
    remap(c, moon, GOLD, STONE, 1)

    # ---------------- dorr
    with lit(-0.5):
        dx, dy, dw, dh = 26, 38, 23, 60
        c.rect(dx - 2, dy - 3, dw + 4, dh + 3, WOOD(-1)); c.hl(dx - 2, dy - 3, dw + 4, WOOD(0.5)); c.vl(dx - 2, dy - 3, dh + 3, WOOD(0))
        c.rect(dx, dy, dw, dh, WOOD(0)); c.vl(dx, dy, dh, WOOD(1)); c.vl(dx + dw - 1, dy, dh, WOOD(-1.5))
        for (py, ph) in ((dy + 4, 20), (dy + 28, 12), (dy + 44, 12)):
            c.rect(dx + 4, py, dw - 8, ph, WOOD(-0.5)); c.hl(dx + 4, py, dw - 8, WOOD(-1.5)); c.vl(dx + 4, py, ph, WOOD(-1.5))
            c.hl(dx + 5, py + ph - 1, dw - 9, WOOD(1)); c.vl(dx + dw - 5, py + 1, ph - 1, WOOD(1))
        c.ell(dx + dw - 4, dy + 26, 1, 1, GOLD(0)); c.p(dx + dw - 5, dy + 25, GOLD(2))
    # massingsskylt med ugglesymbol pa dorren (tystnad!)
    c.rect(34, 46, 7, 7, GOLD(0, True)); c.frame(34, 46, 7, 7, GOLD(-1.5, True))
    c.art(35, 47, ["o...o", "ooooo", "okoko", "ooooo", ".ooo."], {'o': WOOD(-1, True), 'k': GOLD(1.5, True)})

    # ---------------- bokhylla A med stege
    bookshelf(c, 52, 9, 48, 90, [26, 42, 58, 74, 90], seed=0,
              gaps={1: [(84, 97)], 3: [(55, 70)], 4: [(78, 97)]})
    # liggande bocker + uggla som bokstod
    for k, r in enumerate((TEAL, RED, PARCH)):
        c.rect(85, 39 - k * 3, 11 - k, 3, r(0, True)); c.hl(85, 39 - k * 3, 11 - k, r(1, True)); c.p(86, 40 - k * 3, GOLD(1, True))
    c.art(56, 64, ["b...b", "bbbbb", "bwbwb", "bbybb", "bbbbb", "bbbbb", ".bbb.", "ddddd", "ddddd", "ddddd"],
          {'b': GOLD(-0.5, True), 'w': INK, 'y': GOLD(1.5, True), 'd': WOOD(0, True)})
    c.rect(63, 68, 6, 6, PARCH(0, True)); c.hl(63, 68, 6, PARCH(1.5, True)); c.vl(63, 68, 6, RED(0, True))      # bok med framsidan fram
    # kartrullar i nedersta facket
    for k, (r, wd) in enumerate(((BLUE, 17), (WOOD, 15), (GREEN, 16))):
        yy = 86 - k * 4
        c.rect(79, yy, wd, 4, r(0, True)); c.hl(79, yy, wd, r(1, True)); c.hl(79, yy + 3, wd, r(-1, True))
        c.vl(79 + wd - 1, yy + 1, 2, PARCH(1.5, True)); c.p(81, yy + 1, GOLD(1, True)); c.p(81, yy + 2, GOLD(1, True))
    # spindelvav i ovre hornet
    c.line(55, 13, 61, 13, FOG2); c.line(55, 13, 55, 19, FOG2); c.line(55, 13, 60, 18, FOG2); c.p(58, 15, FOG2); c.p(57, 17, FOG2); c.p(59, 14, FOG2)
    # stege pa skena
    c.hl(52, 20, 48, GOLD(-1, True)); c.hl(52, 21, 48, INK)
    for k in range(0, 86):
        y = 20 + k
        xl = 76 - k * 6 // 85 + 6 - 6
        xl = 70 + (k * 6) // 85
        for (xx, cc) in ((xl, WOOD(2, True)), (xl + 1, WOOD(0.5, True)), (xl + 10, WOOD(1.5, True)), (xl + 11, WOOD(0, True))):
            c.p(xx, y, cc)
        c.p(xl + 2, y, INK); c.p(xl + 12, y, INK)
        if k % 9 == 6:
            c.hl(xl + 2, y, 8, WOOD(1.5, True)); c.hl(xl + 2, y + 1, 8, WOOD(-0.5, True)); c.hl(xl + 2, y + 2, 8, INK)
    c.rect(70, 19, 2, 2, GOLD(1, True)); c.rect(80, 19, 2, 2, GOLD(1, True))
    c.hl(75, 106, 3, OUTL); c.hl(85, 106, 3, OUTL)
    # en bok som nagon glomt pa ett stegsteg
    c.rect(75, 68, 7, 2, TEAL(1, True)); c.hl(75, 68, 7, TEAL(2, True)); c.p(81, 69, PARCH(2, True))

    # ---------------- blysprojsat fonster med fonsterbank
    wx, wy, ww, wh = 106, 10, 30, 50
    top = {}
    for j in range(15):
        ins = int(round(15 - math.sqrt(15.0 ** 2 - (15 - j - 0.5) ** 2)))
        top[j] = (ins, ww - 1 - ins)
    # stenomfattning: samma form, tre pixlar storre
    for j in range(-3, wh):
        if j < 15:
            dy = 15 - j - 0.5
            half = math.sqrt(max(0.0, 18.0 ** 2 - dy * dy))
            a = int(round(15 - half)); b = ww - 1 - a
        else:
            a, b = -3, ww + 2
        c.hl(wx + a, wy + j, b - a + 1, STONE(1, True))
        c.p(wx + a, wy + j, STONE(2, True)); c.p(wx + b, wy + j, STONE(-0.5, True))
    for j in range(wh):
        a, b = top.get(j, (0, 29))
        c.hl(wx + a, wy + j, b - a + 1, NIGHT1 if j < 22 else NIGHT2)
    # mane och dimma bakom blyet
    c.ell(wx + 17, wy + 16, 6, 6, FOG5); c.ell(wx + 19, wy + 18, 3, 3, FOG4); c.p(wx + 14, wy + 14, FOG4); c.hl(wx + 10, wy + 20, 16, NIGHT2)
    for (sx, sy) in ((6, 10), (24, 9), (9, 27), (23, 30)):
        c.p(wx + sx, wy + sy, hx('9cc7e8'))
    c.rect(wx, wy + 36, ww, 14, FOG1); c.hl(wx + 2, wy + 39, 12, FOG2); c.hl(wx + 14, wy + 43, 13, FOG2); c.hl(wx + 5, wy + 46, 9, FOG2)
    # blysprojs i romber
    for j in range(wh):
        a, b = top.get(j, (0, 29))
        for i in range(a, b + 1):
            if (i + j) % 8 == 0 or (i - j) % 8 == 0:
                c.p(wx + i, wy + j, OUTL)
    c.vl(wx + 15, wy, wh, WOOD(-1.5, True)); c.hl(wx, wy + 24, ww, WOOD(-1.5, True))
    for j in range(wh):
        a, b = top.get(j, (0, 29))
        c.p(wx + a - 1, wy + j, STONE(-1, True)); c.p(wx + b + 1, wy + j, STONE(-1, True))
    for (kx, ky) in ((wx - 3, wy + 20), (wx - 3, wy + 30), (wx - 3, wy + 40), (wx + ww + 1, wy + 20), (wx + ww + 1, wy + 30), (wx + ww + 1, wy + 40)):
        c.hl(kx, ky, 2, STONE(-0.5, True))
    c.vl(wx + 14, wy - 3, 3, STONE(-0.5, True)); c.vl(wx + 16, wy - 3, 3, STONE(-0.5, True))      # slutsten
    c.rect(wx - 4, wy + wh, ww + 8, 3, STONE(1.5, True)); c.hl(wx - 4, wy + wh, ww + 8, STONE(2.5, True)); c.hl(wx - 3, wy + wh + 3, ww + 6, STONE(-1, True))
    # fonsterbank med dyna
    with lit(0):
        c.rect(101, 89, 40, 15, WOOD(0)); c.frame(101, 89, 40, 15, OUTL)
        for px0 in (104, 122):
            c.rect(px0, 92, 16, 9, WOOD(-0.5)); c.hl(px0, 92, 16, WOOD(-1.5)); c.vl(px0, 92, 9, WOOD(-1.5)); c.hl(px0 + 1, 100, 15, WOOD(1))
        c.vl(102, 90, 13, WOOD(1))
    c.rect(100, 86, 42, 3, TEAL(0, True)); c.hl(100, 86, 42, TEAL(1.5, True)); c.hl(100, 88, 42, TEAL(-1, True))
    c.p(100, 86, OUTL); c.p(141, 86, OUTL)
    for k in (108, 121, 134):
        c.p(k, 87, TEAL(-1, True))                                # knappar i dynan
    # manljus pa dynan
    c.hl(110, 86, 20, hx('8fe0c8'))

    # ---------------- lasbord med gron lampa
    shadow(c, 164, 107, 28, 3, [WOOD, RED], -1)
    with lit(0.5):
        for lx in (143, 183):
            c.rect(lx, 85, 4, 22, WOOD(-0.5)); c.vl(lx, 85, 22, WOOD(0.5)); c.vl(lx + 3, 85, 22, WOOD(-1.5)); c.hl(lx, 106, 4, OUTL)
            c.rect(lx - 1, 90, 6, 2, WOOD(0)); c.hl(lx - 1, 90, 6, WOOD(1))
        c.rect(142, 82, 46, 4, WOOD(0)); c.hl(142, 85, 46, WOOD(-1.5))
        c.rect(140, 78, 50, 3, WOOD(1.5)); c.hl(140, 78, 50, WOOD(2.5)); c.rect(140, 81, 50, 1, WOOD(0))
        c.p(140, 78, WOOD(1)); c.p(189, 78, WOOD(1))
    # skrivunderlagg i gront skinn
    c.hl(151, 78, 14, GREEN(0, True))
    # gron lampa
    c.art(141, 62, [
        "...hggggggd..",
        "..hggggggggd.",
        ".hggggggggggd",
        ".hggggggggggd",
        "ddddddddddddd",
    ], {'h': GREEN(2, True), 'g': GREEN(1, True), 'd': GREEN(-0.5, True)})
    c.hl(143, 67, 9, F_LIGHT); c.hl(144, 68, 7, F_LIGHT)
    c.vl(147, 67, 9, GOLD(0, True)); c.vl(148, 69, 7, GOLD(-1, True))
    c.rect(144, 76, 8, 2, GOLD(0, True)); c.hl(144, 76, 8, GOLD(1.5, True)); c.hl(144, 77, 8, GOLD(-1.5, True))
    c.p(150, 70, GOLD(0, True)); c.p(151, 71, GOLD(1, True)); c.p(151, 72, GOLD(1, True))       # dragkedja
    # uppslagen bok pa litet stod, med glasogon
    c.art(153, 71, [
        ".wwwww.wwwww.",
        "wppppwwpppppw",
        "wplllpwpllppw",
        "wpppppwpppppw",
        "wplllpwplllpw",
        "wpppppwpppppw",
        "bbbbbbrbbbbbb",
    ], {'w': PARCH(2, True), 'p': PARCH(1.5, True), 'l': PARCH(-0.5, True), 'b': RED(0, True), 'r': GOLD(0, True)})
    c.vl(159, 78, 1, RED(1, True))
    # ---------------- stol (ryggen mot oss)
    with lit(0.5):
        c.rect(152, 100, 2, 10, WOOD(-0.5)); c.rect(165, 100, 2, 10, WOOD(-1)); c.hl(152, 109, 2, OUTL); c.hl(165, 109, 2, OUTL)
        c.rect(151, 96, 17, 4, WOOD(0.5)); c.hl(151, 96, 17, WOOD(1.5)); c.hl(151, 99, 17, WOOD(-1))
        c.rect(152, 82, 2, 14, WOOD(0.5)); c.rect(165, 82, 2, 14, WOOD(0))
        c.rect(152, 82, 15, 3, WOOD(1)); c.hl(152, 82, 15, WOOD(2)); c.hl(153, 85, 13, WOOD(-1))
        for sx in (156, 159, 162):
            c.vl(sx, 85, 11, WOOD(0.5)); c.vl(sx + 1, 85, 11, WOOD(-1))
        c.p(152, 81, WOOD(1.5)); c.p(166, 81, WOOD(1.5))

    # ---------------- jordglob pa golvstativ
    shadow(c, 203, 106, 10, 2, [WOOD, RED], -1)
    c.vl(201, 85, 12, WOOD(0.5, True)); c.vl(202, 85, 12, WOOD(-1, True))
    c.rect(199, 90, 5, 2, WOOD(1, True))
    c.line(201, 97, 194, 105, WOOD(0.5, True)); c.line(202, 97, 209, 105, WOOD(-0.5, True)); c.vl(201, 97, 9, WOOD(0, True))
    c.hl(193, 105, 3, OUTL); c.hl(208, 105, 3, OUTL); c.hl(200, 106, 3, OUTL)
    c.hl(194, 85, 16, GOLD(-0.5, True)); c.hl(196, 86, 12, GOLD(-1.5, True))

    # ---------------- tavla + ljuskrona + vaggkrok
    picture(c, 191, 24, 19, 15, 'hill')
    c.p(200, 22, IRON(1, True))
    c.vl(181, 8, 6, IRON(0, True)); c.p(181, 9, IRON(-1, True)); c.p(181, 11, IRON(-1, True))
    c.hl(172, 20, 19, GOLD(0, True)); c.hl(172, 21, 19, GOLD(-1.5, True)); c.p(172, 20, GOLD(1.5, True))
    c.line(181, 14, 174, 20, GOLD(-0.5, True)); c.line(181, 14, 188, 20, GOLD(-0.5, True))
    for x in (174, 181, 188):
        c.vl(x, 17, 3, PARCH(2, True)); c.p(x, 22, GOLD(0, True))
    nail(c, 160, 28)
    # vagglampett ovanfor dorren
    c.art(34, 24, ["...p...", "...p...", "...p...", ".ggggg.", "..ggg..", "...g...", "...gg..", "....g.."],
          {'p': PARCH(2, True), 'g': GOLD(0, True)})
    c.p(35, 27, GOLD(2, True))

    # ---------------- bokhylla B
    bookshelf(c, 216, 9, 50, 90, [26, 42, 58, 74, 90], seed=7, gaps={0: [(219, 231)], 2: [(240, 263)]})
    # byst pa oversta hyllan
    c.art(221, 14, [
        "..www..",
        ".wwwwd.",
        ".wkwkd.",
        ".wwwwd.",
        "..wwd..",
        ".wwwwd.",
        "wwwwwwd",
        "wwwwwdd",
        ".ddddd.",
        "..sss..",
        ".sssss.",
        ".sssss.",
    ], {'w': WHITE(0.5, True), 'd': WHITE(-0.5, True), 'k': WHITE(-1.5, True), 's': STONE(0, True)})
    # nagon har satt en mossa pa bysten
    c.art(222, 12, [".rrr.", "rrrrr"], {'r': RED(0.5, True)}); c.p(224, 11, WHITE(2, True))
    # blackhorn + pennor i mugg pa hyllan dar bocker saknas
    c.rect(243, 51, 5, 7, TEAL(0, True)); c.vl(243, 51, 7, TEAL(1.5, True)); c.p(244, 49, WHITE(2, True)); c.p(245, 48, WHITE(2, True)); c.p(246, 50, GOLD(0, True)); c.p(246, 49, GOLD(0, True))
    c.rect(251, 52, 9, 6, WOOD(1, True)); c.hl(251, 52, 9, WOOD(2, True)); c.rect(253, 50, 5, 2, PARCH(1, True))       # kortlada

    base = c
    anims = [
        {'id': 'globe', 'rect': (192, 65, 20, 21), 'n': 8, 'fps': 4, 'draw': globe_draw},
        {'id': 'cloud', 'rect': (106, 32, 30, 6), 'n': 8, 'fps': 2, 'draw': cloud_draw},
        {'id': 'lamp', 'rect': (143, 67, 9, 3), 'n': 4, 'fps': 4, 'draw': lamp_draw},
        {'id': 'moth', 'rect': (168, 9, 27, 10), 'n': 8, 'fps': 7, 'draw': moth_draw},
        {'id': 'sconce', 'rect': (36, 18, 3, 6), 'n': 4, 'fps': 6, 'draw': sconce_draw},
    ]
    meta = {
        "outdoor": False,
        "spots": [
            {"id": "s1", "x": 38, "y": 129, "on": "floor"},
            {"id": "s2", "x": 68, "y": 132, "on": "floor"},
            {"id": "s3", "x": 124, "y": 131, "on": "floor"},
            {"id": "s4", "x": 228, "y": 130, "on": "floor"},
            {"id": "s5", "x": 121, "y": 87, "on": "table"},
            {"id": "s6", "x": 177, "y": 79, "on": "table"},
            {"id": "s7", "x": 160, "y": 52, "on": "wall"},
        ],
        "fixtures": [
            {"id": "door", "x": 24, "y": 35, "w": 27, "h": 63},
            {"id": "shelf", "x": 52, "y": 9, "w": 48, "h": 90},
            {"id": "ladder", "x": 70, "y": 20, "w": 19, "h": 87},
            {"id": "window", "x": 102, "y": 8, "w": 38, "h": 56},
            {"id": "globe", "x": 192, "y": 64, "w": 20, "h": 43},
        ],
        "lights": [
            {"x": 147, "y": 69, "r": 24, "c": "#ffd98a"},
            {"x": 181, "y": 16, "r": 22, "c": "#f2b134"},
            {"x": 37, "y": 21, "r": 14, "c": "#ffd98a"},
        ],
    }
    return finish('library', base, anims, meta)
