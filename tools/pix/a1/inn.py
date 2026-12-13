# -*- coding: utf-8 -*-
"""The Inkhorn - skankrummet."""
from lib import *

W, H = 264, 136
FLOOR = 98


def fire_draw(c, t, n):
    # eld + kittelns anga, ritas i eldstadens oppning
    flame(c, 145, 91, 24, 21, t, n)
    sparks(c, 145, 91, 9, 16, t, n)
    # vedtran framfor lagornas fot
    logs(c)
    # anga ur kitteln: tva sma moln som stiger
    for (xo, p) in ((-2, 0.0), (2, 0.5)):
        u = ((t / float(n)) + p) % 1.0
        y = 65 - int(u * 5)
        x = 145 + xo + (1 if u > 0.5 else 0)
        if u < 0.8:
            c.p(x, y, FOG2); c.p(x + 1, y - 1, FOG1)


def logs(c):
    # tva vedtran pa eldhundar
    c.rect(134, 91, 23, 3, WOOD(-1, True))
    c.hl(134, 91, 23, WOOD(0, True))
    c.hl(137, 92, 5, F_DEEP); c.hl(147, 92, 6, F_RED); c.p(144, 91, F_GOLD); c.p(152, 91, F_ORANGE)
    c.rect(137, 94, 18, 2, WOOD(-1.5, True)); c.hl(140, 94, 4, F_EMBER); c.hl(148, 94, 3, F_DEEP)
    # andar med arsringar
    c.rect(133, 91, 3, 3, WOOD(1.5, True)); c.p(134, 92, WOOD(0, True))
    c.rect(155, 91, 3, 3, WOOD(1, True)); c.p(156, 92, WOOD(-0.5, True))
    # eldhundar
    for ax in (131, 158):
        c.vl(ax, 85, 11, IRON(-1, True)); c.p(ax, 84, GOLD(1, True)); c.p(ax, 85, GOLD(-1, True))
        c.hl(ax - 1, 95, 3, IRON(-1, True))


def candle_draw(c, t, n):
    candle_flame(c, 70, 71, t)


def lantern_draw(c, t, n):
    lantern(c, 187, 10, chain=4, frame=t)


def build():
    c = Canvas(W, H)
    # ---------------- vagg
    c.rect(0, 0, W, FLOOR, PLAS(0))
    # putsens liv: nagra formade lagningar och en spricka
    for (px_, py_, pw_) in ((60, 14, 7), (106, 30, 5), (196, 56, 6), (8, 30, 6), (236, 52, 5)):
        c.hl(px_, py_, pw_, PLAS(0.5)); c.hl(px_ + 1, py_ + 1, pw_ - 2, PLAS(0.5))
    c.line(108, 12, 110, 18, PLAS(-0.5)); c.line(110, 18, 109, 24, PLAS(-0.5))
    c.line(200, 50, 197, 60, PLAS(-0.5))
    wainscot(c, 0, W, 66, FLOOR, tone=0.5)
    # korsvirke
    beam_h(c, 0, 0, W, 10, tone=0)
    c.hl(0, 10, W, PLAS(-1))
    for bx in (59, 109, 196):
        beam_v(c, bx, 10, 5, 56, tone=0)
        c.vl(bx + 5, 10, 56, PLAS(-1))
    # bjalkandar (takbjalkar som sticker ut)
    for bx in (16, 86, 226):
        c.rect(bx, 10, 6, 4, WOOD(-1.5)); c.hl(bx, 13, 6, WOOD(-2)); c.vl(bx, 10, 4, WOOD(-0.5))
    floor_planks(c, FLOOR, H)

    wall_lights = [(145, 84, 130, 2.6, 1.0), (70, 68, 30, 1.2, 1.0), (187, 22, 36, 1.4, 1.0)]
    relight(c, (0, 0, W, FLOOR), [PLAS, WOOD], wall_lights, amb=-1.05)
    floor_lights = [(145, 100, 84, 3.0, 0.45), (70, 104, 30, 0.8, 0.4), (200, 102, 34, 0.9, 0.4)]
    relight(c, (0, FLOOR, W, H), [WOOD], floor_lights, amb=-0.7)

    # mushal i sockeln, med en ostsmula utanfor
    c.art(112, 93, [".kkk.", "kkkkk", "kkkkk", "kkkkk"], {'k': INK})
    c.p(111, 96, WOOD(-1.5, True)); c.p(117, 96, WOOD(-1.5, True))
    c.rect(119, 99, 2, 1, F_GOLD); c.p(120, 98, F_LIGHT)
    # puts som slappt: tegel skymtar ovanfor trappan
    c.art(5, 22, ["..pppppp...", ".pbbbmbbbp.", "pbbmbbbmbbp", "pmbbbmbbbmp", ".pbbmbbbmp.", "...pppmpp.."],
          {'p': PLAS(-1.5, True), 'b': BRICK(-0.5, True), 'm': BRICK(-2, True)})
    # ---------------- trappa i vansterkanten (far beskaras)
    with lit(-1):
        for k in range(5):
            sx = 23 - 5 * k
            sy = 91 - 7 * k
            c.rect(0, sy, sx, 7, WOOD(0))
            c.hl(0, sy, sx + 1, WOOD(1.5)); c.hl(0, sy + 1, sx + 1, WOOD(0.5))
            c.vl(sx, sy + 1, 6, WOOD(-1))
            c.hl(0, sy + 6, sx, WOOD(-0.5))
        # racke
        c.rect(21, 72, 3, 20, WOOD(0.5)); c.vl(21, 72, 20, WOOD(1.5)); c.vl(23, 72, 20, WOOD(-1))
        c.rect(20, 69, 5, 3, WOOD(1)); c.hl(21, 68, 3, WOOD(1.5)); c.p(21, 68, WOOD(2))
        for k in range(22):
            c.p(21 - k, 71 - int(k * 1.4), WOOD(1.5)); c.p(21 - k, 72 - int(k * 1.4), WOOD(0))
        for k in (6, 11, 16):
            c.vl(21 - k, 73 - int(k * 1.4), int(k * 1.4) + 12 - (k // 5) * 7 + 2, WOOD(0))

    # ---------------- dorr
    with lit(-0.5):
        dx, dy, dw, dh = 27, 36, 28, 62
        c.rect(dx, dy, dw, dh, WOOD(-1.5))
        c.hl(dx, dy, dw, WOOD(0)); c.vl(dx, dy, dh, WOOD(0)); c.vl(dx + dw - 1, dy, dh, WOOD(-2))
        c.rect(dx - 1, dy - 3, dw + 2, 3, WOOD(-0.5)); c.hl(dx - 1, dy - 3, dw + 2, WOOD(0.5))
        for k in range(4):
            bx = dx + 3 + k * 6 - (1 if k else 0) + (1 if k else 0)
            c.rect(dx + 3 + k * 5 + (k // 2), dy + 3, 5, dh - 5, WOOD(0.5 if k % 2 == 0 else 0))
        for k in range(1, 4):
            c.vl(dx + 3 + k * 5 + (k // 2), dy + 3, dh - 5, WOOD(-1))
        c.vl(dx + 3, dy + 3, dh - 5, WOOD(1))
        c.rect(dx + 23, dy + 3, 2, dh - 5, WOOD(0))
        # litet gallerfonster
        c.rect(dx + 9, dy + 8, 10, 10, WOOD(-1.5))
        c.rect(dx + 10, dy + 9, 8, 8, NIGHT1)
        c.rect(dx + 10, dy + 14, 8, 3, NIGHT2)
        c.vl(dx + 13, dy + 9, 8, IRON(-1)); c.hl(dx + 10, dy + 12, 8, IRON(-1)); c.vl(dx + 16, dy + 9, 8, IRON(-1))
        c.p(dx + 11, dy + 10, hx('9cc7e8'))
        # jarnband
        for sy in (dy + 24, dy + 50):
            c.rect(dx + 3, sy, 17, 2, IRON(-1)); c.hl(dx + 3, sy, 17, IRON(0))
            c.p(dx + 20, sy, IRON(-1)); c.p(dx + 21, sy + 1, IRON(-1))
            for rx in (dx + 5, dx + 11, dx + 17):
                c.p(rx, sy, IRON(2))
        # ringhandtag
        c.art(dx + 19, dy + 33, [".gg.", "g..d", "g..d", ".dd."], {'g': GOLD(1), 'd': GOLD(-1)})
        c.p(dx + 20, dy + 32, IRON(1)); c.p(dx + 21, dy + 32, IRON(1))
        # troskel
        c.rect(dx - 1, FLOOR - 1, dw + 2, 2, STONE(0)); c.hl(dx - 1, FLOOR - 1, dw + 2, STONE(1))
    # hastsko over dorren
    c.art(37, 24, ["i.....i", "i.....i", "i.....i", "ii...ii", ".iiiii."], {'i': IRON(1)})
    c.p(37, 24, IRON(2)); c.p(40, 22, IRON(2)); c.p(40, 23, IRON(-1))
    # dorrmatta
    c.rect(29, 100, 24, 4, WOOD(1, True)); c.hl(29, 100, 24, PARCH(0, True)); c.hl(29, 103, 24, WOOD(-1, True))
    for k in range(30, 52, 4):
        c.p(k, 101, RED(0, True)); c.p(k + 1, 102, RED(0, True))

    # ---------------- fonster mot natten
    wx, wy, ww, wh = 68, 17, 37, 35
    night_sky(c, wx + 2, wy + 2, ww - 4, wh - 4, fog_from=0.66, moon=(24, 8, 4),
              stars=((3, 3), (11, 6), (16, 2), (30, 4)),
              masts=((7, 9, 31, ((13, 3), (19, 4))), (14, 14, 31, ((18, 3),))), beacon=(27, 20))
    window_frame(c, wx, wy, ww, wh, cols=3, rows=2, tone=-0.5)
    glass_glint(c, wx + 4, wy + 4, 3); glass_glint(c, wx + 16, wy + 20, 2)
    # kappa och draperier i vinrott
    with lit(0.5):
        c.rect(wx - 3, wy - 3, ww + 6, 2, WOOD(0.5)); c.p(wx - 4, wy - 3, GOLD(0)); c.p(wx + ww + 3, wy - 3, GOLD(0))
        for i in range(ww + 4):
            f = i % 6
            hh = 5 if f in (2, 3) else (4 if f in (1, 4) else 3)
            for j in range(hh):
                c.p(wx - 2 + i, wy - 1 + j, RED(0.5 if f == 2 else (-0.5 if f == 5 else 0)))
            c.p(wx - 2 + i, wy - 1 + hh, RED(-1.5))
        curtain(c, wx - 3, wy + 3, 7, 34, RED, 0, 'l', tie=20)
        curtain(c, wx + ww - 4, wy + 3, 7, 34, RED, 0, 'r', tie=20)

    # ---------------- oppen spis
    fx0, fx1 = 116, 174
    stones(c, fx0, 10, fx1 - fx0, FLOOR - 10, STONE, tone=0)
    relight(c, (fx0, 10, fx1, FLOOR), [STONE], [(145, 88, 70, 2.0, 1.0)], amb=-0.2)
    c.vl(fx0, 10, FLOOR - 10, STONE(-2.5)); c.vl(fx1 - 1, 10, FLOOR - 10, STONE(-2.5))
    c.vl(fx0 + 1, 10, FLOOR - 10, STONE(1)); c.vl(fx1, 10, FLOOR - 10, PLAS(-1.5))
    # eldstadens oppning med valv
    ox0, ox1 = 128, 162
    arch = {61: (136, 154), 62: (133, 157), 63: (131, 159), 64: (130, 160), 65: (129, 161)}
    # valvstenar
    for y in range(57, FLOOR):
        if y in arch:
            a, b = arch[y]
        elif y < 61:
            continue
        else:
            a, b = ox0, ox1
        c.hl(a - 3, y, b - a + 7, STONE(1.5, True))
    c.hl(133, 58, 25, STONE(1.5, True)); c.hl(131, 59, 29, STONE(1.5, True)); c.hl(129, 60, 33, STONE(1.5, True))
    c.hl(134, 57, 23, STONE(2, True))
    for (vx, vy) in ((127, 68), (127, 78), (127, 88), (163, 68), (163, 78), (163, 88)):
        c.hl(vx - 2, vy, 4, STONE(-1, True))
    for (vx, vy, dxy) in ((138, 58, 1), (145, 57, 0), (152, 58, -1), (132, 60, 1), (158, 60, -1)):
        c.vl(vx, vy, 4, STONE(-0.5, True))
    for y in range(61, FLOOR):
        a, b = arch.get(y, (ox0, ox1))
        c.hl(a, y, b - a + 1, INK)
    # sotigt tegel bak i eldstaden, varmare nertill
    for y in range(66, 96, 4):
        row = (y - 66) // 4
        warm = y >= 82
        for x in range(ox0 + 1 - (4 if row % 2 else 0), ox1, 8):
            xa = max(ox0 + 1, x); xb = min(ox1, x + 7)
            if xb > xa:
                c.rect(xa, y, xb - xa, 3, BRICK(-1 if warm else -2, True))
                if warm:
                    c.hl(xa, y, xb - xa, BRICK(-0.5 if y < 90 else 0, True))
    c.vl(ox0, 66, 31, OUTL); c.vl(ox1, 66, 31, OUTL)
    # kittel i kedja
    c.vl(145, 61, 6, IRON(0, True)); c.p(145, 63, IRON(-1, True))
    c.art(141, 67, [".hmmmmmd.", "hmmmmmmdd", "hmmmmmddd", ".mmmmddd.", "..ddddd.."],
          {'h': IRON(0.5, True), 'm': IRON(-0.5, True), 'd': IRON(-1.5, True)})
    c.hl(142, 66, 7, IRON(0, True)); c.p(141, 66, IRON(-1, True)); c.p(149, 66, IRON(-1, True))
    c.hl(142, 71, 5, F_RED); c.hl(143, 72, 3, F_EMBER)   # eldsken under kitteln
    c.p(142, 68, IRON(2, True)); c.p(142, 69, IRON(1.5, True)); c.hl(143, 67, 3, IRON(1.5, True))
    # varm kant pa valvets insida
    for y in range(66, FLOOR - 1):
        c.p(ox0 - 1, y, hx('c9a37c')); c.p(ox1 + 1, y, hx('c9a37c'))
    for (ax_, ay_) in ((129, 65), (130, 64), (131, 63), (132, 62), (133, 62), (134, 61), (135, 61), (161, 65), (160, 64), (159, 63), (158, 62), (157, 62), (156, 61), (155, 61)):
        c.p(ax_ - (1 if ax_ < 145 else -1), ay_ - 1, hx('c9a37c'))
    c.hl(136, 60, 19, hx('c9a37c'))
    # spiselkrans (bjalke)
    with lit(0.5):
        c.rect(112, 50, 66, 6, WOOD(0)); c.hl(112, 50, 66, WOOD(1.5)); c.hl(112, 51, 66, WOOD(0.5))
        c.hl(112, 55, 66, WOOD(-1.5)); c.hl(114, 56, 62, INK)
        c.hl(120, 53, 22, WOOD(-0.5)); c.hl(150, 52, 18, WOOD(-0.5))
        c.vl(112, 50, 6, WOOD(1)); c.vl(177, 50, 6, WOOD(-1.5))
        # konsoler
        for kx in (118, 169):
            c.rect(kx, 56, 3, 4, WOOD(-0.5)); c.p(kx, 59, STONE(0, True)); c.p(kx + 2, 59, WOOD(-1.5))
    # harden (stenhall framfor)
    c.rect(119, FLOOR - 1, 52, 6, STONE(0.5, True))
    c.hl(119, FLOOR - 1, 52, STONE(2, True)); c.hl(119, FLOOR + 3, 52, STONE(-0.5, True)); c.hl(119, FLOOR + 4, 52, STONE(-1.5, True))
    c.vl(136, FLOOR - 1, 5, STONE(-0.5, True)); c.vl(155, FLOOR - 1, 5, STONE(-0.5, True))
    c.hl(128, FLOOR - 1, 35, hx('c9a37c')); c.hl(132, FLOOR, 27, hx('a8937f'))   # eldsken pa hallen
    # blasbalg till vanster, eldgaffel och skyffel till hoger
    c.p(121, 66, IRON(1, True))
    c.art(119, 67, [".bbb.", "blllb", "bllld", "blldd", ".bdd.", "..n..", "..n.."],
          {'b': WOOD(1, True), 'l': RED(0, True), 'd': RED(-1, True), 'n': GOLD(0, True)})
    c.p(168, 64, IRON(1, True)); c.vl(168, 65, 24, IRON(0, True)); c.p(168, 65, GOLD(1, True)); c.p(168, 66, GOLD(0, True))
    c.p(167, 88, IRON(0, True))
    c.p(171, 64, IRON(1, True)); c.vl(171, 65, 19, IRON(-0.5, True)); c.p(171, 65, GOLD(1, True))
    c.rect(170, 84, 3, 5, IRON(0, True)); c.vl(170, 84, 5, IRON(1, True))
    # pa spiselkransen: ljusstake, liten skuta, tenntallrikar
    candle(c, 120, 50, h=6, lit_=False)
    c.art(124, 44, ["...m..", "..sm..", ".ssm..", "...m..", "hhhhhh", ".hhhh."],
          {'m': WOOD(-1, True), 's': WHITE(1, True), 'h': TEAL(0, True)})
    for (pcx, pr) in ((163, 5), (171, 4)):
        c.ell(pcx, 50 - pr - 1, pr, pr, IRON(1, True), OUTL)
        c.ell(pcx, 50 - pr - 1, pr - 2, pr - 2, IRON(0, True))
        c.p(pcx - pr + 2, 50 - pr - 3, IRON(3, True)); c.p(pcx - pr + 3, 50 - pr - 4, IRON(3, True))
    # tom krok pa murstocken (vaggplatsen)
    nail(c, 145, 20)

    # ---------------- tavla + hanglykta mellan spis och disk
    picture(c, 179, 36, 15, 12, 'ship')
    c.p(186, 34, IRON(1)); c.p(185, 35, PARCH(-1)); c.p(187, 35, PARCH(-1))

    # ---------------- knippen i takbjalken
    for (hx_, kind) in ((100, 'herb'), (112, 'onion')):
        c.vl(hx_, 10, 3, PARCH(-1, True))
        if kind == 'herb':
            c.art(hx_ - 2, 13, [".gdg.", "gdgdg", "ggdgg", ".gdg.", "..g.."], {'g': GREEN(0), 'd': GREEN(-1)})
        else:
            c.art(hx_ - 2, 13, [".oo..", "oood.", ".od..", "..oo.", ".oood", "..od."], {'o': PARCH(0), 'd': PARCH(-1.5)})
    # kopparpanna vid spisen
    c.p(180, 10, IRON(1)); c.vl(180, 11, 5, IRON(-1))
    c.ell(180, 20, 4, 4, COPPER(0), OUTL); c.ell(180, 20, 2, 2, COPPER(1)); c.p(178, 18, COPPER(2))

    # ---------------- bord under fonstret
    shadow(c, 84, 107, 30, 4, [WOOD], -1)
    with lit(0.5):
        for lx in (64, 105):
            c.rect(lx, 88, 4, 19, WOOD(-0.5)); c.vl(lx, 88, 19, WOOD(0.5)); c.vl(lx + 3, 88, 19, WOOD(-1.5))
            c.hl(lx, 106, 4, OUTL)
        c.rect(68, 100, 37, 2, WOOD(-1)); c.hl(68, 100, 37, WOOD(0))
        c.rect(63, 85, 47, 4, WOOD(0)); c.hl(63, 88, 47, WOOD(-1.5)); c.hl(63, 85, 47, WOOD(-1))
        c.rect(60, 80, 53, 3, WOOD(1.5)); c.hl(60, 80, 53, WOOD(2.5)); c.hl(61, 81, 20, WOOD(2))
        c.rect(60, 83, 53, 2, WOOD(0.5)); c.hl(60, 84, 53, WOOD(-0.5))
        c.p(60, 80, WOOD(1)); c.p(112, 80, WOOD(1))
        c.vl(78, 83, 2, WOOD(-0.5)); c.vl(96, 83, 2, WOOD(-0.5))
    candle(c, 70, 81, h=7, lit_=False)
    c.p(71, 74, PARCH(2, True)); c.p(72, 76, PARCH(1, True))   # stearindroppe
    mug(c, 76, 81)
    # pall
    with lit(0.5):
        c.line(68, 97, 66, 109, WOOD(-0.5)); c.line(69, 97, 67, 109, WOOD(0.5))
        c.line(79, 97, 81, 109, WOOD(-1)); c.line(78, 97, 80, 109, WOOD(0))
        c.hl(68, 104, 12, WOOD(-0.5))
        c.rect(65, 94, 18, 3, WOOD(1)); c.hl(65, 94, 18, WOOD(2)); c.hl(65, 96, 18, WOOD(-1))
        c.p(65, 94, OUTL); c.p(82, 94, OUTL)

    # ---------------- matta framfor brasan
    rug_y0, rug_y1 = 107, 119
    for y in range(rug_y0, rug_y1):
        k = y - rug_y0
        xa = 122 - k // 3; xb = 168 + k // 3
        c.hl(xa, y, xb - xa + 1, RED(0.5, True))
        c.p(xa, y, PARCH(0, True)); c.p(xb, y, PARCH(0, True))
        if k % 2 == 0:
            c.p(xa - 1, y, PARCH(-0.5, True)); c.p(xb + 1, y, PARCH(-0.5, True))   # fransar
    c.hl(122, rug_y0, 47, RED(1.5, True)); c.hl(119, rug_y1 - 1, 53, RED(-1, True))
    c.hl(124, rug_y0 + 2, 43, GOLD(0, True)); c.hl(122, rug_y1 - 3, 47, GOLD(-0.5, True))
    for k in range(5):
        cx_ = 129 + k * 8
        c.art(cx_ - 2, rug_y0 + 4, ["..g..", ".gtg.", "gtttg", ".gtg.", "..g.."], {'g': GOLD(0, True), 't': TEAL(0, True)})
    # eldsken over mattans mitt
    tint(c, ell_pts(145, 108, 16, 3, dither=True), [RED, GOLD, TEAL], 0.5)

    # ---------------- tunna
    shadow(c, 190, 108, 12, 3, [WOOD], -1)
    with lit(0.5):
        barrel(c, 177, 108, 18, 25)
    # tappkran
    c.rect(184, 97, 3, 2, GOLD(0, True)); c.p(185, 99, GOLD(-1, True)); c.p(184, 96, GOLD(1, True))
    mug(c, 181, 83, foam=False)

    # ---------------- disk med nyckeltavla
    shadow(c, 230, 106, 40, 3, [WOOD], -1)
    with lit(0.5):
        c.rect(199, 77, 65, 27, WOOD(0))
        for px0 in (202, 233):
            c.rect(px0, 80, 28, 18, WOOD(-0.5))
            c.hl(px0, 80, 28, WOOD(-1.5)); c.vl(px0, 80, 18, WOOD(-1.5))
            c.hl(px0 + 1, 97, 27, WOOD(1)); c.vl(px0 + 27, 81, 17, WOOD(1))
            c.rect(px0 + 4, 84, 20, 10, WOOD(0)); c.hl(px0 + 4, 84, 20, WOOD(1)); c.vl(px0 + 4, 84, 10, WOOD(1))
            c.hl(px0 + 5, 93, 19, WOOD(-1.5)); c.vl(px0 + 23, 85, 9, WOOD(-1.5))
        c.vl(199, 77, 27, WOOD(1)); c.vl(231, 78, 22, WOOD(0.5))
        c.rect(198, 101, 66, 4, WOOD(-1)); c.hl(198, 101, 66, WOOD(0)); c.hl(198, 104, 66, OUTL)
        c.rect(196, 72, 68, 3, WOOD(1.5)); c.hl(196, 72, 68, WOOD(2.5)); c.hl(197, 73, 30, WOOD(2))
        c.rect(196, 75, 68, 2, WOOD(0.5)); c.hl(196, 76, 68, WOOD(-1)); c.hl(198, 77, 66, WOOD(-1.5))
        c.p(196, 72, WOOD(1))
    # massingsstang for fotterna
    c.hl(199, 99, 65, GOLD(0, True)); c.hl(199, 100, 65, GOLD(-1.5, True))
    for sx in (204, 232, 260):
        c.vl(sx, 99, 3, GOLD(-1, True)); c.p(sx, 99, GOLD(1.5, True))
    c.hl(210, 99, 9, GOLD(1.5, True))
    # blackhorn med fjaderpenna (vardshusets marke)
    c.art(200, 55, [
        "........ww..",
        ".......wwf..",
        "......wwf...",
        ".....wwff...",
        "....wwff....",
        "....wff.....",
        "...wwf......",
        "...wf.......",
        "..wf........",
        "..q.........",
        ".q..........",
        ".q..........",
        "hkkkd.......",
        "kkkkd.......",
        "hkkkd.......",
        "kkkdd.......",
        ".kkd........",
    ], {'w': WHITE(1.5, True), 'f': WHITE(0.5, True), 'q': PARCH(0, True), 'h': IRON(1, True), 'k': IRON(-0.5, True), 'd': IRON(-1.5, True)})
    c.hl(200, 67, 4, GOLD(0, True))
    # ringklocka
    c.art(243, 66, ["...g...", "..hgg..", ".hgggd.", ".hgggd.", "hggggdd", "ddddddd"],
          {'g': GOLD(0, True), 'h': GOLD(1.5, True), 'd': GOLD(-1, True)})
    # liggare i kanten
    c.rect(254, 69, 10, 3, PARCH(1, True)); c.hl(254, 69, 10, PARCH(2, True)); c.hl(254, 71, 10, RED(0, True))
    # nyckeltavlan
    with lit(0.5):
        bx0, by0, bw_, bh_ = 205, 15, 43, 31
        c.rect(bx0, by0, bw_, bh_, WOOD(-0.5)); c.rect(bx0 + 2, by0 + 2, bw_ - 4, bh_ - 4, TEAL(-0.5))
        c.hl(bx0, by0, bw_, WOOD(1)); c.vl(bx0, by0, bh_, WOOD(1)); c.hl(bx0, by0 + bh_ - 1, bw_, WOOD(-1.5)); c.vl(bx0 + bw_ - 1, by0, bh_, WOOD(-1.5))
        c.hl(bx0 + 2, by0 + 2, bw_ - 4, TEAL(-1.5)); c.vl(bx0 + 2, by0 + 2, bh_ - 4, TEAL(-1.5))
        c.hl(bx0 + 3, by0 + 15, bw_ - 6, TEAL(-1))
    tags = [RED, PARCH, BLUE, GOLD, PURP, GREEN, RED, None, PARCH, BLUE]
    for i in range(10):
        kx = 212 + (i % 5) * 7
        ky = 20 + (i // 5) * 13
        if i == 7:
            c.p(kx, ky - 1, IRON(1, True))   # tom krok: nagon har nyckeln
            c.p(kx, ky, IRON(-1, True))
            continue
        keyart(c, kx, ky, tags[i])
    # liten hylla med flaskor langst till hoger (kant)
    shelf_board(c, 250, 40, 14, tone=0.5, brackets=False)
    bottle(c, 252, 40, TEAL, 10, 4); bottle(c, 258, 40, RED, 9, 4)

    base = c
    anims = [
        {'id': 'fire', 'rect': (128, 58, 36, 40), 'n': 8, 'fps': 9, 'draw': fire_draw},
        {'id': 'candle', 'rect': (66, 62, 9, 10), 'n': 4, 'fps': 6, 'draw': candle_draw},
        {'id': 'lantern', 'rect': (182, 10, 11, 18), 'n': 2, 'fps': 3, 'draw': lantern_draw},
    ]
    meta = {
        "outdoor": False,
        "spots": [
            {"id": "s1", "x": 41, "y": 127, "on": "floor"},
            {"id": "s2", "x": 94, "y": 131, "on": "floor"},
            {"id": "s3", "x": 146, "y": 132, "on": "floor"},
            {"id": "s4", "x": 214, "y": 129, "on": "floor"},
            {"id": "s5", "x": 98, "y": 82, "on": "table"},
            {"id": "s6", "x": 227, "y": 74, "on": "table"},
            {"id": "s7", "x": 145, "y": 47, "on": "wall"},
        ],
        "fixtures": [
            {"id": "door", "x": 26, "y": 33, "w": 30, "h": 65},
            {"id": "window", "x": 66, "y": 14, "w": 41, "h": 40},
            {"id": "fireplace", "x": 116, "y": 50, "w": 58, "h": 52},
            {"id": "barrel", "x": 177, "y": 82, "w": 18, "h": 26},
            {"id": "counter", "x": 196, "y": 72, "w": 68, "h": 33},
        ],
        "lights": [
            {"x": 145, "y": 84, "r": 40, "c": "#f2b134"},
            {"x": 70, "y": 68, "r": 16, "c": "#ffd98a"},
            {"x": 187, "y": 20, "r": 20, "c": "#f2b134"},
        ],
    }
    return finish('inn', base, anims, meta)
