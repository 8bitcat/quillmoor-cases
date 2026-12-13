# -*- coding: utf-8 -*-
"""Portierns kontor - trofesamlingen (264 x 160)."""
from lib import *

W, H = 264, 160
FLOOR = 118
SLOT_X0, SLOT_DX = 76, 20
SHELF_Y = [32, 56, 80]          # hyllplanens ovankant; trofeerna star pa dem


def lamp_draw(c, t, n):
    c.rect(99, 88, 3, 6, F_LIGHT)
    c.art(99, 87, CANDLE_FRAMES[t % 4], {'o': F_GOLD, 'y': F_LIGHT, 'c': F_CORE})


def steam_draw(c, t, n):
    # anga fran tekoppen
    for (bx, p) in ((150, 0.0), (153, 0.5)):
        u = ((t / float(n)) + p) % 1.0
        y = 94 - int(u * 7)
        sway = [0, 1, 0, -1][int(u * 4) % 4]
        if u < 0.85:
            col = FOG4 if u < 0.45 else FOG2
            c.p(bx + sway, y, col); c.p(bx + sway, y - 1, col)


def beam_draw(c, t, n):
    # fyren langt borta: ljuset sveper over natthimlen i fonstret
    bx, by = 231, 44
    ang = [-2, -1, 0, 1, 2, None, None, None][t % 8]
    if ang is not None:
        for k in range(1, 12):
            x = bx - k if ang <= 0 else bx + k
            if ang in (-2, 2):
                y = by - k // 2
            elif ang in (-1, 1):
                y = by - k // 4
            else:
                x = bx - k; y = by - k
            if ang == 0:
                x = bx; y = by - k
            if 211 <= x <= 240 and 24 <= y <= 57 and c.get(x, y) in (NIGHT1, NIGHT2):
                c.p(x, y, hx('8f5a16') if k > 6 else hx('c9861f'))
    c.rect(bx, by, 2, 2, F_CORE if ang is not None else F_GOLD)


def build():
    c = Canvas(W, H)
    # ---------------- vagg: varm randig tapet, brostpanel
    c.rect(0, 0, W, FLOOR, PLAS(0.5))
    for x in range(2, W, 8):
        c.vl(x, 8, 86, PLAS(0)); c.vl(x + 1, 8, 86, PLAS(1))
    c.rect(0, 0, W, 8, WOOD(-0.5)); c.hl(0, 5, W, WOOD(0.5)); c.hl(0, 6, W, WOOD(-1.5)); c.hl(0, 7, W, WOOD(-2))
    wainscot(c, 0, W, 92, FLOOR, tone=0.5, board=9)
    floor_planks(c, FLOOR, H, tone=0.5, rows=(4, 5, 6, 8, 9, 10))
    wall_lights = [(134, 14, 110, 2.2, 1.0), (100, 90, 70, 2.2, 1.0)]
    relight(c, (0, 0, W, FLOOR), [PLAS, WOOD], wall_lights, amb=-0.6)
    relight(c, (0, FLOOR, W, H), [WOOD], [(120, 126, 90, 2.6, 0.45)], amb=-0.9)

    # ---------------- matta
    ry0, ry1 = 130, 152
    for y in range(ry0, ry1):
        k = y - ry0
        xa = 74 - k // 2; xb = 196 + k // 2
        c.hl(xa, y, xb - xa + 1, TEAL(-0.5, True))
        c.p(xa, y, PARCH(0, True)); c.p(xb, y, PARCH(-0.5, True))
        c.p(xa + 4, y, GOLD(-1, True)); c.p(xb - 4, y, GOLD(-1, True))
        if k % 2 == 0:
            c.p(xa - 1, y, PARCH(-0.5, True)); c.p(xb + 1, y, PARCH(-1, True))
    c.hl(74, ry0, 123, TEAL(0.5, True)); c.hl(64, ry1 - 1, 143, TEAL(-1.5, True))
    c.hl(78, ry0 + 2, 115, GOLD(-1, True)); c.hl(70, ry1 - 3, 131, GOLD(-1, True))
    for k in range(7):
        cx_ = 87 + k * 16
        c.art(cx_ - 3, ry0 + 8, ["...g...", "..gpg..", ".gpppg.", "..gpg..", "...g..."], {'g': GOLD(-0.5, True), 'p': PARCH(0, True)})
    relight(c, (50, ry0, 220, ry1), [TEAL, GOLD, PARCH], [(125, 134, 60, 1.4, 0.5)], amb=0.0)

    # ---------------- troféhyllan: tre hyllor mot mork sammet
    ux0, ux1, uy0, uy1 = 68, 200, 9, 86
    c.rect(ux0, uy0, ux1 - ux0, uy1 - uy0, BLUE(-1.5, True))
    # sammetens veck: mjuka staende band bakom varje plats
    for i in range(6):
        sx = SLOT_X0 + i * SLOT_DX
        c.rect(sx - 1, uy0 + 3, 18, uy1 - uy0 - 3, BLUE(-1, True))
        c.vl(sx - 1, uy0 + 3, uy1 - uy0 - 3, BLUE(-0.5, True))
    relight(c, (ux0, uy0, ux1, uy1), [BLUE], [(134, 6, 90, 2.2, 1.0)], amb=-0.6, hi=1)
    for sy in SHELF_Y:
        c.hl(ux0 + 3, sy - 17, ux1 - ux0 - 6, INK) if sy != SHELF_Y[0] else None
        c.rect(ux0 + 3, sy, ux1 - ux0 - 6, 3, WOOD(1, True)); c.hl(ux0 + 3, sy, ux1 - ux0 - 6, WOOD(2.5, True)); c.hl(ux0 + 3, sy + 2, ux1 - ux0 - 6, WOOD(-0.5, True))
        c.hl(ux0 + 3, sy + 3, ux1 - ux0 - 6, INK)
        for i in range(6):
            sx = SLOT_X0 + i * SLOT_DX
            c.hl(sx + 5, sy + 1, 6, GOLD(0, True)); c.p(sx + 5, sy + 1, GOLD(1.5, True)); c.p(sx + 10, sy + 1, GOLD(-1, True))    # liten massingsbricka
    # stomme
    for gx in (ux0, ux1 - 3):
        c.rect(gx, uy0, 3, uy1 - uy0, WOOD(0.5, True)); c.vl(gx, uy0, uy1 - uy0, WOOD(1.5, True)); c.vl(gx + 2, uy0, uy1 - uy0, WOOD(-1, True))
    c.rect(ux0 - 2, uy0 - 1, ux1 - ux0 + 4, 5, WOOD(1, True)); c.hl(ux0 - 2, uy0 - 1, ux1 - ux0 + 4, WOOD(2.5, True)); c.hl(ux0 - 2, uy0 + 3, ux1 - ux0 + 4, WOOD(-1.5, True))
    for k in range(ux0 + 2, ux1 - 2, 5):
        c.p(k, uy0 + 1, WOOD(-0.5, True)); c.p(k + 1, uy0 + 1, WOOD(2, True))
    c.rect(ux0 - 1, uy1 - 3, ux1 - ux0 + 2, 4, WOOD(0.5, True)); c.hl(ux0 - 1, uy1 - 3, ux1 - ux0 + 2, WOOD(1.5, True)); c.hl(ux0 - 1, uy1, ux1 - ux0 + 2, OUTL)
    c.vl(ux0 - 1, uy0 + 4, uy1 - uy0 - 4, OUTL); c.vl(ux1, uy0 + 4, uy1 - uy0 - 4, OUTL)
    # tavelbelysning i massing overst
    c.rect(118, 5, 33, 3, GOLD(0, True)); c.hl(118, 5, 33, GOLD(1.5, True)); c.hl(118, 7, 33, GOLD(-1.5, True))
    c.hl(120, 8, 29, F_LIGHT); c.vl(134, 2, 3, GOLD(-1, True))
    # ett fjaderpenne-emblem mitt pa kronlisten
    c.art(131, 9, ["....gg.", "..ggg..", ".gg....", "g......"], {'g': GOLD(0.5, True)})

    # ---------------- korktavla
    kx, ky, kw, kh = 16, 26, 44, 40
    cork = hx('b07a55'); cork_d = hx('8c5f42'); cork_l = hx('c9925a')
    c.rect(kx, ky, kw, kh, WOOD(0, True)); c.hl(kx, ky, kw, WOOD(1.5, True)); c.vl(kx, ky, kh, WOOD(1, True)); c.hl(kx, ky + kh - 1, kw, WOOD(-1.5, True)); c.vl(kx + kw - 1, ky, kh, WOOD(-1.5, True))
    c.rect(kx + 2, ky + 2, kw - 4, kh - 4, cork)
    c.hl(kx + 2, ky + 2, kw - 4, cork_d); c.vl(kx + 2, ky + 2, kh - 4, cork_d)
    for (fx_, fy_, fl) in ((6, 8, 3), (30, 5, 2), (20, 30, 3), (36, 26, 2), (8, 22, 2), (26, 16, 2)):
        c.hl(kx + fx_, ky + fy_, fl, cork_d); c.p(kx + fx_ + 1, ky + fy_ + 1, cork_l)
    # lappar, skiss och karta
    c.rect(kx + 5, ky + 5, 10, 12, PARCH(1.5, True)); c.hl(kx + 5, ky + 16, 10, PARCH(0, True))
    for ly in (8, 10, 12, 14):
        c.hl(kx + 7, ky + ly, 6 if ly != 12 else 4, PARCH(-0.5, True))
    c.rect(kx + 27, ky + 6, 12, 10, PARCH(1, True)); c.vl(kx + 38, ky + 6, 10, PARCH(0, True))
    c.art(kx + 29, ky + 7, ["..kkk...", ".kkkkk..", ".kkkkk..", "..kkk...", ".kkkkk..", "kkkkkkk.", "kkkkkkk."], {'k': NIGHT2})      # skiss: en silhuett med fragetecken? nej - bara silhuett
    c.rect(kx + 8, ky + 22, 13, 11, hx('d4c19a')); c.line(kx + 9, ky + 25, kx + 13, ky + 29, BLUE(0, True)); c.line(kx + 13, ky + 29, kx + 19, ky + 26, BLUE(0, True))
    c.p(kx + 17, ky + 30, RED(1, True)); c.p(kx + 16, ky + 31, RED(1, True)); c.p(kx + 18, ky + 31, RED(1, True)); c.p(kx + 17, ky + 32, RED(1, True))   # kryss pa kartan
    c.rect(kx + 27, ky + 23, 10, 9, PARCH(2, True)); c.hl(kx + 29, ky + 26, 6, PARCH(0, True)); c.hl(kx + 29, ky + 28, 4, PARCH(0, True))
    # nalar och rod trad mellan dem
    pins = [(kx + 10, ky + 5), (kx + 33, ky + 6), (kx + 14, ky + 22), (kx + 32, ky + 23)]
    c.line(pins[0][0], pins[0][1], pins[1][0], pins[1][1], RED(0.5, True))
    c.line(pins[1][0], pins[1][1], pins[2][0], pins[2][1], RED(0.5, True))
    c.line(pins[2][0], pins[2][1], pins[3][0], pins[3][1], RED(0.5, True))
    for i, (px_, py_) in enumerate(pins):
        col = [F_GOLD, RED(1.5, True), TEAL(1.5, True), F_GOLD][i]
        c.p(px_, py_, col); c.p(px_ + 1, py_, col); c.p(px_, py_ + 1, OUTL)

    # ---------------- fonster med fyren langt bort
    wx, wy, ww, wh = 208, 22, 36, 38
    night_sky(c, wx + 2, wy + 2, ww - 4, wh - 4, fog_from=0.76, moon=(8, 8, 4), stars=((16, 5), (24, 10), (28, 3), (4, 18)),
              masts=((8, 18, 34, ((22, 3), (27, 4))),))
    c.rect(231, 46, 2, 12, OUTL); c.rect(231, 44, 2, 2, F_GOLD)
    window_frame(c, wx, wy, ww, wh, cols=2, rows=2, tone=0.5)
    glass_glint(c, wx + 4, wy + 22, 3)
    with lit(0.5):
        c.rect(wx - 3, wy - 4, ww + 6, 2, WOOD(0.5)); c.p(wx - 4, wy - 4, GOLD(0)); c.p(wx + ww + 3, wy - 4, GOLD(0))
        curtain(c, wx - 3, wy - 2, 7, 44, TEAL, 0, 'l', tie=26)
        curtain(c, wx + ww - 4, wy - 2, 7, 44, TEAL, 0, 'r', tie=26)
    # krukvaxt pa fonsterbradan
    c.art(wx + 22, wy + wh - 8, ["..g.g..", ".gdgg.g", "g.gdgg.", ".ggdg..", "..ttt..", "..ttt.."], {'g': GREEN(1, True), 'd': GREEN(0, True), 't': TERRA(0.5, True)})

    # ---------------- rock och mossa pa krokar (portierns grona rock)
    c.rect(210, 70, 30, 3, WOOD(1, True)); c.hl(210, 70, 30, WOOD(2, True)); c.hl(210, 73, 30, PLAS(-1.5, True))
    for hx_ in (215, 225, 235):
        c.p(hx_, 73, GOLD(0, True)); c.p(hx_, 74, GOLD(-1, True))
    c.art(208, 74, [
        ".....kk.......",
        "....gggg......",
        "..gggwwggg....",
        ".ggglwwgdggg..",
        "ggglllggddggg.",
        "gggllyggdgggg.",
        "gggllgggdgggg.",
        "gg.llyggdg.gg.",
        "gg.llgggdg.gg.",
        "gg.llyggdg.gg.",
        "gg.llgggdg.gg.",
        "gg.llyggdg.gg.",
        "dd.llgggdg.dd.",
        "...llgggdg....",
        "...llgggdg....",
        "...llgggdd....",
        "...lggggdd....",
        "...dddddd.....",
    ], {'g': GREEN(0, True), 'l': GREEN(1, True), 'd': GREEN(-1, True), 'k': GOLD(0, True), 'y': GOLD(1, True), 'w': WHITE(1, True)})
    c.art(230, 74, ["..ggggg..", ".ggggggg.", "gggggggdd", "kkkkkkkkk", ".ddddddd."], {'g': GREEN(0, True), 'd': GREEN(-1, True), 'k': NIGHT1})

    # ---------------- skrivbord under hyllan
    shadow(c, 136, 128, 46, 3, [WOOD], -1)
    with lit(0.5):
        c.rect(96, 105, 80, 22, WOOD(-1.5))
        for px0 in (94, 153):
            c.rect(px0, 105, 26, 22, WOOD(0)); c.vl(px0, 105, 22, WOOD(1)); c.vl(px0 + 25, 105, 22, WOOD(-1.5))
            for dy_ in (107, 114, 120):
                hh = 5 if dy_ < 120 else 6
                c.rect(px0 + 3, dy_, 20, hh, WOOD(0.5)); c.hl(px0 + 3, dy_, 20, WOOD(1.5)); c.hl(px0 + 3, dy_ + hh - 1, 20, WOOD(-1)); c.vl(px0 + 22, dy_, hh, WOOD(-1))
                c.p(px0 + 12, dy_ + 2, GOLD(1)); c.p(px0 + 13, dy_ + 2, GOLD(-1))
            c.hl(px0, 127, 26, OUTL)
        c.rect(120, 105, 33, 6, WOOD(0)); c.hl(120, 110, 33, WOOD(-1.5)); c.p(136, 107, GOLD(1)); c.p(137, 107, GOLD(-1))
        c.rect(90, 100, 92, 3, WOOD(1.5)); c.hl(90, 100, 92, WOOD(2.5)); c.hl(92, 101, 34, WOOD(2))
        c.rect(90, 103, 92, 2, WOOD(0.5)); c.hl(90, 104, 92, WOOD(-1)); c.p(90, 100, WOOD(1)); c.p(181, 100, WOOD(1))
    # lampa: massingsfot och glas
    c.rect(96, 98, 9, 2, GOLD(0, True)); c.hl(96, 98, 9, GOLD(1.5, True)); c.hl(96, 99, 9, GOLD(-1.5, True))
    c.rect(98, 94, 5, 4, GOLD(-0.5, True)); c.vl(98, 94, 4, GOLD(1, True))
    c.art(97, 82, ["..www..", ".w...w.", ".w...w.", ".w...w.", "w.....w", "w.....w", "w.....w", "w.....w", "w.....w", "w.....w", ".w...w.", "ggggggg"],
          {'w': hx('fbf7ee'), 'g': GOLD(0, True)})
    c.rect(98, 86, 5, 7, F_LIGHT)
    # uppslagen fallakt med forstoringsglas
    c.rect(112, 97, 26, 3, PARCH(1, True)); c.hl(112, 97, 26, PARCH(2, True)); c.vl(125, 97, 3, PARCH(-0.5, True))
    c.hl(110, 99, 30, hx('8c5f42')); c.hl(110, 100, 30, hx('5e4c38'))
    for lx_ in (114, 118, 128, 132):
        c.hl(lx_, 98, 3, PARCH(-0.5, True))
    c.ell(131, 95, 3, 3, hx('9cc7e8'), GOLD(0, True)); c.p(130, 94, WHITE(2, True)); c.line(134, 97, 138, 99, WOOD(-0.5, True)); c.line(134, 98, 137, 99, WOOD(1, True))
    # tekopp pa fat
    c.art(147, 95, ["wwwwwww..", "wtttttwww", "wwwwwww.w", ".wwwww.w.", "..www....", "ddddddd.."], {'w': WHITE(1.5, True), 't': TERRA(0, True), 'd': WHITE(0, True)})
    # akter i hog, hopbundna med snore
    for k in range(4):
        r = [PARCH, TEAL, PARCH, RED][k]
        c.rect(160, 97 - k * 3, 16 - (k % 2), 3, r(0.5, True)); c.hl(160, 97 - k * 3, 16 - (k % 2), r(1.5, True)); c.hl(160, 99 - k * 3, 16 - (k % 2), r(-0.5, True))
    c.vl(167, 88, 12, WOOD(-0.5, True)); c.p(166, 87, WOOD(-0.5, True)); c.p(168, 87, WOOD(-0.5, True))
    # blackhorn med fjader
    c.rect(141, 96, 4, 4, IRON(-0.5, True)); c.hl(141, 96, 4, IRON(1, True))
    c.art(142, 86, ["...ww", "..wwf", "..wf.", ".wf..", ".wf..", "wf...", "q....", "q....", "q....", "q...."], {'w': WHITE(1.5, True), 'f': WHITE(0.5, True), 'q': PARCH(0, True)})

    # ---------------- fatolj
    shadow(c, 44, 140, 30, 3, [WOOD], -1)
    T = lambda i: TEAL(i, True)
    # rygg: hog och rundad, med knappar
    for y in range(84, 120):
        k = y - 84
        ins = 4 if k == 0 else (2 if k == 1 else (1 if k < 4 else 0))
        xa, xb = 27 + ins, 61 - ins
        for x in range(xa, xb + 1):
            u = (x - 27) / 34.0
            t = 1 if u < 0.12 else (0.5 if u < 0.3 else (0 if u < 0.8 else -1))
            if k < 2:
                t += 0.5
            c.p(x, y, T(t))
        c.p(xa - 1, y, OUTL); c.p(xb + 1, y, OUTL)
    c.hl(31, 83, 27, OUTL)
    c.hl(32, 85, 20, T(2))
    for (bx_, by_) in ((36, 92), (44, 92), (52, 92), (40, 100), (48, 100), (36, 108), (44, 108), (52, 108)):
        c.p(bx_, by_, GOLD(0, True)); c.p(bx_, by_ + 1, T(-1.5)); c.p(bx_ - 1, by_, T(-1)); c.p(bx_ + 1, by_, T(1))
    # sits
    c.rect(29, 118, 31, 6, T(0.5)); c.hl(29, 118, 31, T(2)); c.hl(29, 119, 31, T(1)); c.hl(29, 123, 31, T(-1)); c.hl(29, 124, 31, OUTL)
    c.rect(29, 125, 31, 10, T(-0.5)); c.hl(29, 125, 31, T(0)); c.hl(29, 134, 31, T(-1.5))
    for fx_ in range(31, 60, 4):
        c.vl(fx_, 127, 7, T(-1))                      # kappa med veck
    # armstod: rullade, det vanstra far lampans ljus
    for (ax, lit_) in ((19, 0.5), (57, -0.5)):
        c.rect(ax, 108, 12, 28, T(lit_)); c.frame(ax, 107, 12, 30, OUTL)
        c.hl(ax + 1, 108, 10, T(lit_ + 1.5)); c.hl(ax + 1, 109, 10, T(lit_ + 1)); c.vl(ax + 1, 110, 25, T(lit_ + 0.5)); c.vl(ax + 10, 110, 25, T(lit_ - 1))
        c.p(ax, 107, PLAS(-1, True)); c.p(ax + 11, 107, PLAS(-1, True))
        c.ell(ax + 5, 113, 3, 3, T(lit_ + 0.5), T(lit_ - 1)); c.p(ax + 5, 113, GOLD(0, True))
    c.hl(19, 136, 12, OUTL); c.hl(57, 136, 12, OUTL)
    for fx_ in (21, 27, 59, 65):
        c.rect(fx_, 137, 2, 3, WOOD(0.5, True)); c.p(fx_, 139, OUTL); c.p(fx_ + 1, 139, OUTL)
    # kudde mot ryggen och en rutig pläd over armstodet
    c.art(36, 109, [
        "..rrrrrrrrrr..",
        ".rrhrrrrrrrrr.",
        "rrhrrrrrrrrrrd",
        "rrrrryyrrrrrdd",
        "rrrrryyrrrrrdd",
        "rrrrrrrrrrrrdd",
        ".rrrrrrrrrrdd.",
        "..dddddddddd..",
        "...dddddddd...",
    ], {'r': RED(0.5, True), 'h': RED(1.5, True), 'd': RED(-0.5, True), 'y': GOLD(0, True)})
    c.art(58, 105, [
        ".pppppppppp.",
        "pbppbppbppbp",
        "pppppppppppp",
        "pbppbppbppbp",
        "pppppppppppd",
        "pbppbppbppbd",
        "pppppppppppd",
        "pbppbppbppbd",
        "pppppppppppd",
        "pbppbppbppbd",
        "pppppppppppd",
        "pbppbppbppbd",
        "ppddppddppdd",
        "p.p.p.p.p.p.",
    ], {'p': PARCH(0.5, True), 'b': BLUE(0, True), 'd': PARCH(-0.5, True)})

    # ---------------- katten Blots korg
    shadow(c, 226, 141, 22, 3, [WOOD], -1)
    bx0, by0 = 205, 126
    basket = [
        "......oooooooooooooooooooooooo......",
        "....oorrrrrrrrrrrrrrrrrrrrrrrroo....",
        "..oorrrRrrrrRrrrrRrrrrRrrrrRrrrroo..",
        ".obbrrrrrrrrrrrrrrrrrrrrrrrrrrrrbbo.",
        "obwbbbrrrrrrrrrrrrrrrrrrrrrrrrbbbwdo",
        "obbwbwbbbbbbbbbbbbbbbbbbbbbbbbwbwbdo",
        "owbbwbbwbwbbwbwbbwbwbbwbwbbwbbbwbbdo",
        "obwbbwbbbwbbbbwbbbbwbbbbwbbbbwbbwddo",
        "obbwbbwbwbbwbwbbwbwbbwbwbbwbwbbwbddo",
        ".obbwbbbbwbbbbwbbbbwbbbbwbbbbwbbddo.",
        ".odbbwbwbbwbwbbwbwbbwbwbbwbwbbwdddo.",
        "..oddddddddddddddddddddddddddddddo..",
        "...oooooooooooooooooooooooooooooo...",
    ]
    c.art(bx0, by0, basket, {'o': OUTL, 'r': RED(0.5, True), 'R': WHITE(1, True), 'b': WOOD(1.5, True), 'w': WOOD(2.5, True), 'd': WOOD(0, True)})
    # garnnystan och fiskleksak bredvid korgen
    c.ell(248, 137, 4, 4, PURP(0.5, True), OUTL); c.line(245, 136, 250, 134, PURP(1.5, True)); c.line(246, 139, 251, 137, PURP(-0.5, True)); c.p(246, 135, PURP(2, True))
    c.line(244, 141, 238, 143, PURP(0.5, True)); c.p(237, 142, PURP(0.5, True))
    c.art(196, 141, [".ttt..t", "tktttt.", ".ttt..t"], {'t': TEAL(1, True), 'k': OUTL})
    # tassavtryck-monster? nej - en liten skal
    c.art(250, 124, [".wwwww.", "wbbbbbd", ".ddddd."], {'w': WHITE(1, True), 'b': BLUE(0, True), 'd': BLUE(-1, True)})

    base = c
    anims = [
        {'id': 'lamp', 'rect': (98, 83, 5, 10), 'n': 4, 'fps': 5, 'draw': lamp_draw},
        {'id': 'steam', 'rect': (148, 85, 8, 10), 'n': 8, 'fps': 6, 'draw': steam_draw},
        {'id': 'beam', 'rect': (219, 32, 22, 16), 'n': 8, 'fps': 3, 'draw': beam_draw},
    ]
    slots = []
    for sy in SHELF_Y:
        for i in range(6):
            slots.append({"x": SLOT_X0 + i * SLOT_DX, "y": sy - 16})
    meta = {
        "outdoor": False,
        "slots": slots,
        "fixtures": [
            {"id": "shelf", "x": 66, "y": 8, "w": 136, "h": 79},
            {"id": "desk", "x": 90, "y": 82, "w": 92, "h": 46},
            {"id": "window", "x": 205, "y": 18, "w": 42, "h": 44},
        ],
        "lights": [
            {"x": 100, "y": 89, "r": 24, "c": "#ffd98a"},
            {"x": 134, "y": 9, "r": 30, "c": "#f2b134"},
        ],
    }
    return finish('office', base, anims, meta)
