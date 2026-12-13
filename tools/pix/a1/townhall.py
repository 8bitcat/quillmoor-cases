# -*- coding: utf-8 -*-
"""Borgmastarens kontor."""
from lib import *

W, H = 264, 136
FLOOR = 98


def drape(c, x, y, w, h, ramp=RED, tone=0, flip=False, hem=True):
    """Tungt draperi med djupa veck (period 6)."""
    pat = [1, 0.5, 0, -0.5, -1, -0.5]
    for i in range(w):
        k = (w - 1 - i) if flip else i
        t = tone + pat[k % 6]
        c.vl(x + i, y, h, ramp(t))
        # vecken faller olika langt
        if hem:
            drop = [0, 1, 2, 2, 1, 0][k % 6]
            c.vl(x + i, y + h, drop, ramp(t))
            c.p(x + i, y + h + drop, GOLD(-0.5, True))
            c.p(x + i, y + h + drop + 1, OUTL)


def fish_draw(c, t, n):
    # guldfisken simmar fram och tillbaka i skalen
    c.rect(228, 67, 9, 6, BLUE(0.5, True))
    c.hl(228, 67, 9, BLUE(1.5, True))
    c.p(230, 72, GREEN(0, True)); c.p(230, 71, GREEN(1, True)); c.p(231, 72, GREEN(0, True))
    path = [0, 1, 2, 3, 4, 3, 2, 1]
    fx = 229 + path[t % 8]
    right = (t % 8) < 4
    fy = 69 + (1 if t % 4 in (1, 2) else 0)
    if right:
        c.p(fx, fy, F_ORANGE); c.p(fx + 1, fy, F_GOLD); c.p(fx + 2, fy, F_GOLD); c.p(fx - 1, fy - (t % 2), F_RED)
    else:
        c.p(fx + 2, fy, F_ORANGE); c.p(fx + 1, fy, F_GOLD); c.p(fx, fy, F_GOLD); c.p(fx + 3, fy - (t % 2), F_RED)
    if t % 8 in (2, 3):
        c.p(235, 68, WHITE(2, True))       # bubbla
    c.p(228, 68, WHITE(2, True)); c.p(228, 69, WHITE(1, True))


def lamp_draw(c, t, n):
    c.rect(101, 65, 5, 6, F_LIGHT)
    c.art(102, 64, CANDLE_FRAMES[t % 4], {'o': F_GOLD, 'y': F_LIGHT, 'c': F_CORE})
    c.p(101, 65, hx('fbf7ee')); c.p(101, 66, hx('fbf7ee'))


def sconce_draw(c, t, n):
    candle_flame(c, 176, 26, t)
    candle_flame(c, 182, 26, t + 2)


def tower_draw(c, t, n):
    # radhusklockans visare i fonstret flyttar sig ett steg
    cx, cy = 139, 26
    c.ell(cx, cy, 3, 3, F_LIGHT, OUTL)
    ang = [(0, -2), (1, -2), (2, -1), (2, 0), (2, 1), (1, 2), (0, 2), (-1, 2), (-2, 1), (-2, 0), (-2, -1), (-1, -2)][t % 12]
    c.line(cx, cy, cx + ang[0], cy + ang[1], OUTL)
    c.p(cx, cy - 1, OUTL)


def build():
    c = Canvas(W, H)
    # ---------------- vagg: mork gron tapet med monster, hog panel
    c.rect(0, 0, W, FLOOR, GREEN(-0.5))
    for x in range(1, W, 12):
        for y in range(11, 60, 12):
            yy = y + ((x // 12) % 2) * 6
            c.art(x, yy, ["..a..", ".a.a.", "a.b.a", ".a.a.", "..a..", "..b.."], {'a': GREEN(0), 'b': GREEN(-1)})
    # taklist med guldrand
    c.rect(0, 0, W, 8, WOOD(-0.5)); c.hl(0, 4, W, GOLD(-1)); c.hl(0, 5, W, WOOD(0.5)); c.hl(0, 6, W, WOOD(-1.5)); c.hl(0, 7, W, WOOD(-2))
    # panel med speglar
    py0 = 62
    c.rect(0, py0, W, FLOOR - py0, WOOD(0))
    c.rect(0, py0, W, 3, WOOD(0.5)); c.hl(0, py0, W, WOOD(1.5)); c.hl(0, py0 + 3, W, WOOD(-1.5))
    for x in range(2, W, 26):
        c.rect(x, py0 + 7, 22, 22, WOOD(-0.5)); c.hl(x, py0 + 7, 22, WOOD(-1.5)); c.vl(x, py0 + 7, 22, WOOD(-1.5))
        c.hl(x + 1, py0 + 28, 21, WOOD(1)); c.vl(x + 21, py0 + 8, 21, WOOD(1))
        c.rect(x + 4, py0 + 11, 14, 14, WOOD(0)); c.hl(x + 4, py0 + 11, 14, WOOD(1)); c.vl(x + 4, py0 + 11, 14, WOOD(1))
        c.hl(x + 5, py0 + 24, 13, WOOD(-1.5)); c.vl(x + 17, py0 + 12, 13, WOOD(-1.5))
    c.rect(0, FLOOR - 3, W, 3, WOOD(-0.5)); c.hl(0, FLOOR - 3, W, WOOD(0.5)); c.hl(0, FLOOR - 1, W, WOOD(-1.5))
    floor_planks(c, FLOOR, H, tone=0.5)
    wall_lights = [(104, 66, 70, 2.4, 1.0), (179, 26, 60, 2.2, 1.0)]
    relight(c, (0, 0, W, FLOOR), [GREEN, WOOD, GOLD], wall_lights, amb=-0.9, hi=1.5)
    relight(c, (0, FLOOR, W, H), [WOOD], [(120, 104, 80, 2.4, 0.45), (200, 104, 50, 1.4, 0.45)], amb=-0.9)

    # ---------------- stor bla matta
    ry0, ry1 = 108, 129
    for y in range(ry0, ry1):
        k = y - ry0
        xa = 86 - k // 2; xb = 186 + k // 2
        c.hl(xa, y, xb - xa + 1, BLUE(-0.5, True))
        c.p(xa, y, GOLD(-0.5, True)); c.p(xb, y, GOLD(-1, True))
        c.p(xa + 4, y, GOLD(-1, True)); c.p(xb - 4, y, GOLD(-1, True))
        if k % 2 == 0:
            c.p(xa - 1, y, PARCH(-0.5, True)); c.p(xb + 1, y, PARCH(-1, True))
    c.hl(86, ry0, 101, BLUE(0.5, True)); c.hl(76, ry1 - 1, 121, BLUE(-1.5, True))
    c.hl(90, ry0 + 2, 93, GOLD(-1, True)); c.hl(82, ry1 - 3, 109, GOLD(-1, True))
    for k in range(6):
        cx_ = 96 + k * 16
        c.art(cx_ - 3, ry0 + 7, ["...g...", "..grg..", ".grrrg.", "..grg..", "...g..."], {'g': GOLD(-0.5, True), 'r': RED(0, True)})
    relight(c, (40, ry0, 230, ry1), [BLUE, GOLD, RED], [(126, 110, 60, 1.4, 0.5)], amb=0.0)

    # ---------------- dubbeldorr
    with lit(-0.5):
        dx, dy, dw, dh = 26, 34, 25, 64
        c.rect(dx - 2, dy - 4, dw + 4, dh + 4, WOOD(-1)); c.hl(dx - 2, dy - 4, dw + 4, WOOD(0.5)); c.vl(dx - 2, dy - 4, dh + 4, WOOD(0))
        c.rect(dx - 3, dy - 6, dw + 6, 2, WOOD(0)); c.hl(dx - 3, dy - 6, dw + 6, GOLD(-1))
        c.rect(dx, dy, dw, dh, WOOD(0.5)); c.vl(dx, dy, dh, WOOD(1.5)); c.vl(dx + dw - 1, dy, dh, WOOD(-1.5))
        c.vl(dx + 12, dy, dh, OUTL); c.vl(dx + 13, dy, dh, WOOD(1.5))
        for lx_ in (dx + 2, dx + 15):
            for (py, ph) in ((dy + 4, 24), (dy + 32, 26)):
                c.rect(lx_, py, 8, ph, WOOD(0)); c.hl(lx_, py, 8, WOOD(-1.5)); c.vl(lx_, py, ph, WOOD(-1.5))
                c.hl(lx_ + 1, py + ph - 1, 7, WOOD(1.5)); c.vl(lx_ + 7, py + 1, ph - 1, WOOD(1.5))
        c.rect(dx + 10, dy + 30, 2, 4, GOLD(0)); c.rect(dx + 14, dy + 30, 2, 4, GOLD(0)); c.p(dx + 10, dy + 30, GOLD(2)); c.p(dx + 14, dy + 30, GOLD(2))

    # ---------------- hatthylla
    shelf_board(c, 54, 34, 44, tone=1)
    c.rect(54, 39, 44, 3, WOOD(0.5, True)); c.hl(54, 39, 44, WOOD(1.5, True)); c.hl(54, 42, 44, GREEN(-1.5, True))
    for px_ in (58, 68, 78, 88, 95):
        c.rect(px_, 40, 2, 2, GOLD(0, True)); c.p(px_, 40, GOLD(2, True)); c.p(px_ + 1, 43, GOLD(-1, True)); c.p(px_, 43, GOLD(0, True))
    # hog hatt
    c.art(56, 22, [
        "..hkkkkk..",
        "..hkkkkk..",
        "..hkkkkk..",
        "..hkkkkk..",
        "..hkkkkk..",
        "..hkkkkk..",
        "..hkkkkk..",
        "..rrrrrr..",
        "..hkkkkk..",
        ".hkkkkkkk.",
        "hkkkkkkkkd",
        ".dddddddd.",
    ], {'k': NIGHT1, 'h': NIGHT2, 'd': OUTL, 'r': RED(0.5, True)})
    # plommonstop
    c.art(68, 26, [
        "...hbbb...",
        "..hbbbbb..",
        ".hbbbbbbd.",
        ".hbbbbbbd.",
        ".gggggggg.",
        "hbbbbbbbbd",
        "bbbbbbbbbd",
        ".dddddddd.",
    ], {'b': WOOD(0, True), 'h': WOOD(1.5, True), 'd': WOOD(-1.5, True), 'g': GOLD(-0.5, True)})
    # halmhatt med band
    c.art(80, 28, [
        "...hssss...",
        "..hsssssd..",
        "..bbbbbbb..",
        "hsssssssssd",
        "sssssssssdd",
        ".ddddddddd.",
    ], {'s': PARCH(1, True), 'h': PARCH(2, True), 'd': PARCH(-0.5, True), 'b': BLUE(0, True)})
    # tom plats pa hyllan dar borgmastarens stora hatt brukar sta: ett dammfritt avtryck
    c.hl(92, 33, 6, WOOD(2.5, True))
    # rock pa forsta kroken
    c.art(53, 42, [
        "...kk....",
        "..pppp...",
        ".pppppp..",
        ".plppdpp.",
        "pplppdpp.",
        "pplppdpp.",
        "pplppdpd.",
        "pplppdpd.",
        "pplppdpd.",
        "pplppdpd.",
        "pplppdpd.",
        "pplppdpd.",
        "pplppdpd.",
        "pplppdpd.",
        "pplppdpd.",
        "pplppdpd.",
        ".plppdpd.",
        ".plppdpd.",
        ".pgppdpd.",
        ".plppdpd.",
        ".plppddd.",
        ".plppdd..",
        ".ppppdd..",
        "..dddd...",
    ], {'p': PURP(0, True), 'l': PURP(1, True), 'd': PURP(-1, True), 'k': GOLD(0, True), 'g': GOLD(1, True)})
    # paraply pa sista kroken
    c.art(93, 43, [".w.", "w.w", "..w", ".b.", ".b.", "bbb", "bbb", "bbb", "bbb", "bbb", "bbd", "bbd", "bbd", ".b.", ".b.", ".b.", ".b.", ".i."],
          {'w': WOOD(1.5, True), 'b': TEAL(0, True), 'd': TEAL(-1, True), 'i': IRON(2, True)})

    # ---------------- fonster med tunga gardiner
    wx, wy, ww, wh = 112, 10, 41, 46
    night_sky(c, wx + 2, wy + 2, ww - 4, wh - 4, fog_from=0.74, moon=(8, 9, 4), stars=((3, 20), (17, 4), (33, 5), (30, 16)))
    # radhustornet med lysande urtavla
    c.rect(wx + 22, wy + 10, 11, 34, OUTL)
    c.poly([(wx + 21, wy + 10), (wx + 27, wy + 2), (wx + 33, wy + 10)], OUTL)
    c.vl(wx + 27, wy - 1 + 2, 2, OUTL)
    c.rect(wx + 24, wy + 26, 2, 4, NIGHT1); c.rect(wx + 29, wy + 26, 2, 4, NIGHT1)
    c.rect(wx + 6, wy + 30, 14, 14, OUTL); c.poly([(wx + 5, wy + 30), (wx + 13, wy + 24), (wx + 21, wy + 30)], OUTL)
    c.rect(wx + 9, wy + 33, 3, 3, F_GOLD); c.rect(wx + 15, wy + 33, 3, 3, NIGHT1)
    c.rect(wx + 2, wy + 37, ww - 4, 7, FOG1); c.hl(wx + 4, wy + 39, 14, FOG2); c.hl(wx + 20, wy + 41, 15, FOG2)
    for i in range(wx + 2, wx + ww - 2):
        if (i + wy) % 2 == 0:
            c.p(i, wy + 36, FOG1)
    window_frame(c, wx, wy, ww, wh, cols=3, rows=3, tone=0.5)
    glass_glint(c, wx + 4, wy + 18, 3); glass_glint(c, wx + 30, wy + 34, 3)
    # draperier till golvet + kappa med guldfrans
    drape(c, 97, 10, 15, 84, RED, 0)
    drape(c, 153, 10, 15, 84, RED, 0, flip=True)
    relight(c, (97, 10, 112, 98), [RED], [(104, 66, 40, 1.3, 1.0)], amb=-0.1)
    relight(c, (153, 10, 168, 98), [RED], [(179, 26, 36, 1.3, 1.0)], amb=-0.1)
    c.rect(95, 8, 75, 7, RED(0.5, True)); c.hl(95, 8, 75, GOLD(0, True)); c.hl(95, 9, 75, GOLD(-1.5, True))
    for i in range(75):
        f = i % 10
        hh = [0, 1, 2, 3, 4, 4, 3, 2, 1, 0][f]
        c.vl(95 + i, 15, hh, RED(0.5 if f < 5 else -0.5, True))
        c.p(95 + i, 15 + hh, GOLD(0 if i % 2 else 1, True))
        c.p(95 + i, 16 + hh, GOLD(-1.5, True)) if i % 2 == 0 else None
    # tofsar som haller gardinerna
    for tx in (104, 160):
        c.hl(tx - 7, 58, 15, GOLD(0, True)); c.hl(tx - 7, 59, 15, GOLD(-1.5, True))
        c.art(tx - 1, 60, ["g", "g", "gg", "gg", "dg"], {'g': GOLD(0.5, True), 'd': GOLD(-1, True)})

    # ---------------- vagglampett mellan fonster och portratt
    c.art(174, 26, ["..p.....p..", "..p.....p..", "..p.....p..", ".ggg...ggg.", "..g.....g..", "..gg...gg..", "...ggggg...", "....ggg....", ".....g.....", "....ggg...."],
          {'p': PARCH(2, True), 'g': GOLD(0, True)})
    c.p(175, 29, GOLD(2, True)); c.p(181, 29, GOLD(2, True))

    # ---------------- portratt i guldram: en tidigare borgmastare med annu storre hatt
    fx, fy, fw, fh = 188, 14, 25, 33
    c.rect(fx, fy, fw, fh, GOLD(-0.5, True))
    c.hl(fx, fy, fw, GOLD(1.5, True)); c.vl(fx, fy, fh, GOLD(1, True)); c.hl(fx, fy + fh - 1, fw, GOLD(-2, True)); c.vl(fx + fw - 1, fy, fh, GOLD(-2, True))
    c.frame(fx + 2, fy + 2, fw - 4, fh - 4, GOLD(-2, True)); c.hl(fx + 3, fy + fh - 3, fw - 5, GOLD(1, True))
    for (kx, ky) in ((fx, fy), (fx + fw - 2, fy), (fx, fy + fh - 2), (fx + fw - 2, fy + fh - 2)):
        c.rect(kx, ky, 2, 2, GOLD(1.5, True))
    c.rect(fx + 3, fy + 3, fw - 6, fh - 6, hx('3a2018'))
    c.art(fx + 3, fy + 3, [
        "...................",
        "......w.w..........",
        ".....w.w.w.........",
        ".....tttttttt......",
        "...tttttttttttt....",
        "..tttttttttttttt...",
        "..rrrrrrrrrrrrrr...",
        ".tttttttttttttttt..",
        "tttttttttttttttttt.",
        "....sssssssss......",
        "....ssksssksd......",
        "....sssssssdd......",
        "....swwwwwwwd......",
        "....wwwsssdww......",
        ".....ssssssd.......",
        "......ssssd........",
        "....ppgppppgp......",
        "..ppppgppppgpppp...",
        ".pppppggggggppppp..",
        "ppppppppgggpppppppp",
        "pppppppppgppppppppp",
        "ppppppppppppppppppp",
        "ppppppppppppppppppp",
        "ppppppppppppppppppp",
        "ppppppppppppppppppp",
        "ppppppppppppppppppp",
        "ppppppppppppppppppp",
    ], {'t': PURP(-0.5, True), 'r': GOLD(0, True), 'w': WHITE(1, True), 's': hx('dba77c'), 'd': hx('b07a55'), 'k': OUTL,
        'p': PURP(0, True), 'g': GOLD(0.5, True)})
    c.p(200, 12, IRON(1, True))

    # ---------------- stadsvapen: fjaderpenna och vag
    sx, sy = 219, 14
    shield = [
        "ggggggggggggggggggg",
        "gbbbbbbbbbbbbbbbbbg",
        "gbbbbbbbbbbbbbbwwbg",
        "gbbbbbbbbbbbbbwwfbg",
        "gbbyyyyyyyyyywwfbbg",
        "gbbybbbbybbbwwfybbg",
        "gbybybbbybbwwfbybyg",
        "gbybybbbybwwfbbybyg",
        "gyyyyybbywwfbbyyyyy",
        "gbyyybbbwwfbbbbyyyg",
        "gbbbbbbwwybbbbbbbbg",
        "gbbbbbbqfybbbbbbbbg",
        "gbbbbbqbbybbbbbbbbg",
        ".gbbbqbbbybbbbbbbg.",
        ".gbbbbbbbybbbbbbbg.",
        "..gbbbbbyyybbbbbg..",
        "...gbbbyyyyybbbg...",
        "....ggbbbbbbbgg....",
        "......ggbbbgg......",
        "........ggg........",
    ]
    c.art(sx, sy, shield, {'g': GOLD(0, True), 'b': BLUE(0, True), 'y': GOLD(1, True), 'w': WHITE(2, True), 'f': WHITE(0.5, True), 'q': PARCH(0, True)})
    c.vl(sx, sy, 13, GOLD(1.5, True)); c.hl(sx, sy, 19, GOLD(1.5, True)); c.vl(sx + 18, sy + 1, 12, GOLD(-1.5, True))
    # band under skolden
    c.art(sx - 1, sy + 21, ["rr.................rr", "rrrrrrrrrrrrrrrrrrrrr", ".rrrrrrrrrrrrrrrrrrr.", "d.d...............d.d"], {'r': RED(0.5, True), 'd': RED(-1, True)})
    c.hl(sx + 3, sy + 22, 13, RED(1.5, True))

    # ---------------- borgmastarens stol (bakom skrivbordet)
    c.art(151, 50, [
        "....gggggggggg....",
        "..ggrrrrrrrrrrgg..",
        ".grrrrrrrrrrrrrrg.",
        ".grrlrrrrrrrrrdrg.",
        "grrlrrrrrrrrrrrdrg",
        "grrlrrkrrrrkrrrdrg",
        "grrlrrrrrrrrrrrdrg",
        "grrlrrrrrrrrrrrdrg",
        "grrlrrkrrrrkrrrdrg",
        "grrlrrrrrrrrrrrdrg",
    ], {'g': WOOD(0.5, True), 'r': RED(0, True), 'l': RED(1, True), 'd': RED(-1, True), 'k': GOLD(0, True)})
    for y in range(60, 78):
        c.hl(151, y, 18, RED(0, True)); c.p(151, y, WOOD(0.5, True)); c.p(168, y, WOOD(-0.5, True)); c.p(154, y, RED(1, True)); c.p(166, y, RED(-1, True))
        if y % 5 == 0:
            c.p(157, y, GOLD(0, True)); c.p(162, y, GOLD(0, True))
    c.p(151, 50, GREEN(-0.5, True))

    # ---------------- stort skrivbord
    shadow(c, 136, 107, 46, 3, [WOOD, BLUE, GOLD], -1)
    with lit(0.5):
        c.rect(96, 83, 82, 22, WOOD(-1.5))                       # knahalets morker
        for px0 in (96, 151):
            c.rect(px0, 83, 27, 22, WOOD(0)); c.vl(px0, 83, 22, WOOD(1)); c.vl(px0 + 26, 83, 22, WOOD(-1.5))
            for dy_ in (85, 92, 99):
                c.rect(px0 + 3, dy_, 21, 5, WOOD(0.5)); c.hl(px0 + 3, dy_, 21, WOOD(1.5)); c.hl(px0 + 3, dy_ + 4, 21, WOOD(-1)); c.vl(px0 + 23, dy_, 5, WOOD(-1))
                c.p(px0 + 13, dy_ + 2, GOLD(1)); c.p(px0 + 14, dy_ + 2, GOLD(-1))
            c.hl(px0, 104, 27, OUTL)
        # mittpanel med snidad fjaderpenna
        c.rect(123, 83, 28, 15, WOOD(-0.5)); c.hl(123, 97, 28, WOOD(-1.5)); c.frame(126, 85, 22, 11, WOOD(0.5))
        c.art(131, 86, [
            ".........ggg.",
            ".......gghhg.",
            ".....gghhgg..",
            "....ghhhgg...",
            "...ghhgg.....",
            "..gggg.......",
            ".gd..........",
            "gd...........",
            "d............",
        ], {'g': GOLD(-0.5), 'h': GOLD(0.5), 'd': GOLD(-1.5)})
        c.rect(92, 78, 90, 3, WOOD(1.5)); c.hl(92, 78, 90, WOOD(2.5)); c.hl(94, 79, 30, WOOD(2))
        c.rect(92, 81, 90, 2, WOOD(0.5)); c.hl(92, 82, 90, WOOD(-1)); c.p(92, 78, WOOD(1)); c.p(181, 78, WOOD(1))
    # skrivunderlagg
    c.hl(122, 78, 28, GREEN(0, True)); c.hl(123, 79, 26, GREEN(-0.5, True))
    # fotogenlampa med glaskupa
    c.rect(100, 76, 8, 2, GOLD(0, True)); c.hl(100, 76, 8, GOLD(1.5, True)); c.hl(100, 77, 8, GOLD(-1.5, True))
    c.rect(102, 72, 4, 4, GOLD(-0.5, True)); c.vl(102, 72, 4, GOLD(1, True))
    c.art(100, 60, ["..www..", ".w...w.", ".w...w.", ".w...w.", "w.....w", "w.....w", "w.....w", "w.....w", "w.....w", ".w...w.", ".w...w.", "ggggggg"],
          {'w': hx('fbf7ee'), 'g': GOLD(0, True)})
    c.rect(101, 65, 5, 6, F_LIGHT)
    # pappershog med stampel
    c.rect(110, 75, 9, 3, PARCH(1.5, True)); c.hl(110, 75, 9, PARCH(2, True)); c.hl(110, 76, 9, PARCH(0, True)); c.hl(111, 74, 8, PARCH(2, True))
    c.art(113, 68, [".www.", ".www.", "..w..", "..w..", ".rrr.", "rrrrr"], {'w': WOOD(1, True), 'r': RED(0, True)})
    # blackhorn + fjader, ringklocka, namnskylt utan text
    c.rect(153, 74, 5, 4, IRON(-0.5, True)); c.hl(153, 74, 5, IRON(1, True)); c.p(155, 73, GOLD(0, True))
    c.art(155, 60, [".....ww", "....wwf", "...wwf.", "...wf..", "..wwf..", "..wf...", ".wf....", ".q.....", "q......", "q......", "q......", "q......", "q......"],
          {'w': WHITE(1.5, True), 'f': WHITE(0.5, True), 'q': PARCH(0, True)})
    c.art(171, 72, ["..g..", ".hgd.", ".hgd.", "hggdd", "ddddd", ".ggg."], {'g': GOLD(0, True), 'h': GOLD(1.5, True), 'd': GOLD(-1, True)})

    # ---------------- lagt skap under vapnet
    shadow(c, 214, 106, 30, 3, [WOOD, BLUE, GOLD], -1)
    with lit(0.5):
        c.rect(186, 79, 56, 24, WOOD(0)); c.vl(186, 79, 24, WOOD(1)); c.vl(241, 79, 24, WOOD(-1.5))
        for px0 in (189, 215):
            c.rect(px0, 82, 24, 17, WOOD(-0.5)); c.hl(px0, 82, 24, WOOD(-1.5)); c.vl(px0, 82, 17, WOOD(-1.5)); c.hl(px0 + 1, 98, 23, WOOD(1)); c.vl(px0 + 23, 83, 16, WOOD(1))
            c.rect(px0 + 4, 86, 16, 9, WOOD(0)); c.hl(px0 + 4, 86, 16, WOOD(1))
        c.p(211, 90, GOLD(1)); c.p(216, 90, GOLD(1)); c.p(211, 91, GOLD(-1)); c.p(216, 91, GOLD(-1))
        c.rect(185, 101, 58, 4, WOOD(-1)); c.hl(185, 101, 58, WOOD(0)); c.hl(185, 104, 58, OUTL)
        c.rect(184, 75, 60, 3, WOOD(1.5)); c.hl(184, 75, 60, WOOD(2.5)); c.rect(184, 78, 60, 1, WOOD(-0.5))
        c.p(184, 75, WOOD(1)); c.p(243, 75, WOOD(1))
    # liggare till vanster
    for k, r in enumerate((RED, GREEN, WOOD)):
        c.rect(187, 72 - k * 3, 12 - k, 3, r(0, True)); c.hl(187, 72 - k * 3, 12 - k, r(1, True)); c.vl(187 + 11 - k, 73 - k * 3, 2, PARCH(1.5, True))
    # guldfiskskal till hoger
    c.art(226, 63, [
        "...wwwwwww...",
        "..w.......w..",
        ".w.........w.",
        "w...........w",
        "w...........w",
        "w...........w",
        "w...........w",
        "w...........w",
        "w...........w",
        ".w.........w.",
        "..w.......w..",
        "...wwwwwww...",
    ], {'w': hx('9cc7e8')})
    c.rect(227, 67, 11, 6, BLUE(0.5, True)); c.hl(228, 73, 9, BLUE(0.5, True)); c.hl(229, 74, 7, BLUE(0, True))
    c.hl(229, 74, 7, PARCH(0, True))       # sand

    base = c
    anims = [
        {'id': 'fish', 'rect': (228, 67, 9, 6), 'n': 8, 'fps': 4, 'draw': fish_draw},
        {'id': 'lamp', 'rect': (101, 61, 5, 10), 'n': 4, 'fps': 5, 'draw': lamp_draw},
        {'id': 'sconce', 'rect': (175, 20, 9, 6), 'n': 4, 'fps': 6, 'draw': sconce_draw},
        {'id': 'tower', 'rect': (135, 22, 9, 9), 'n': 12, 'fps': 1, 'draw': tower_draw},
    ]
    meta = {
        "outdoor": False,
        "spots": [
            {"id": "s1", "x": 38, "y": 129, "on": "floor"},
            {"id": "s2", "x": 66, "y": 126, "on": "floor"},
            {"id": "s3", "x": 136, "y": 132, "on": "floor"},
            {"id": "s4", "x": 216, "y": 130, "on": "floor"},
            {"id": "s5", "x": 136, "y": 79, "on": "table"},
            {"id": "s6", "x": 212, "y": 76, "on": "table"},
            {"id": "s7", "x": 78, "y": 68, "on": "wall"},
        ],
        "fixtures": [
            {"id": "door", "x": 24, "y": 28, "w": 29, "h": 70},
            {"id": "window", "x": 97, "y": 8, "w": 71, "h": 50},
            {"id": "curtain", "x": 153, "y": 10, "w": 15, "h": 40},
            {"id": "desk", "x": 92, "y": 78, "w": 90, "h": 27},
            {"id": "portrait", "x": 188, "y": 14, "w": 25, "h": 33},
        ],
        "lights": [
            {"x": 103, "y": 67, "r": 24, "c": "#ffd98a"},
            {"x": 179, "y": 24, "r": 20, "c": "#f2b134"},
        ],
    }
    return finish('townhall', base, anims, meta)
