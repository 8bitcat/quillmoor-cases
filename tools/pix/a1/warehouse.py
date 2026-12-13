# -*- coding: utf-8 -*-
"""Hamnmagasinet."""
from lib import *

W, H = 264, 136
FLOOR = 98
SWAY = [0, 1, 1, 0, -1, -1]


def hook_draw(c, t, n):
    # nedre blocket och kroken gungar latt i draget fran porten
    a = SWAY[t % 6]
    for k in range(18):
        off = (a * k) // 17
        for rx in (122, 124, 126):
            c.p(rx + off, 23 + k, PARCH(-0.5, True) if rx != 124 else PARCH(0.5, True))
    bx = 121 + a
    c.rect(bx, 41, 7, 8, WOOD(1, True)); c.frame(bx, 41, 7, 8, OUTL)
    c.vl(bx + 1, 42, 6, WOOD(2, True)); c.rect(bx + 2, 43, 3, 3, IRON(0, True)); c.p(bx + 3, 44, IRON(2, True))
    c.vl(bx + 3, 49, 3, IRON(0.5, True))
    c.art(bx + 1, 52, ["..i..", "..i..", "i..i.", "i..i.", ".ii.."], {'i': IRON(1, True)})


def boat_draw(c, t, n):
    # skutan vid kajen guppar: skrov och mast flyttas en pixel
    dy = [0, 0, 1, 1][t % 4]
    c.rect(151, 76, 34, 10, BLUE(-0.5, True))
    for k in range(0, 34, 7):
        c.hl(151 + k + (t % 4), 79, 3, BLUE(0.5, True)); c.hl(151 + k + 3 - (t % 2), 83, 4, BLUE(0.5, True))
    c.hl(165, 76 + dy, 16, OUTL); c.hl(166, 77 + dy, 14, OUTL); c.hl(167, 78 + dy, 12, NIGHT1)
    c.hl(165, 75 + dy, 16, WOOD(-1, True))
    c.p(170, 74 + dy, F_GOLD)        # lanterna i aktern
    # kajkant framfor
    c.rect(151, 86, 35, 3, STONE(0, True)); c.hl(151, 86, 35, STONE(1.5, True))
    for xx in range(155, 186, 11):
        c.vl(xx, 87, 2, STONE(-1, True))
    bollard(c)


def bollard(c):
    # pollare med fortojningsrep och en mas som sitter och vilar
    c.art(155, 78, [".iii.", "iiiii", ".iii.", ".iii.", ".iii.", ".iii.", "iiiii", "iiiii"], {'i': IRON(0.5, True)})
    c.vl(156, 79, 6, IRON(2, True)); c.vl(159, 79, 7, IRON(-1, True))
    c.hl(154, 82, 7, PARCH(-0.5, True)); c.hl(154, 83, 7, PARCH(-1.5, True))
    c.art(154, 72, ["..ww.", ".wwwy", "wwww.", "gwww.", ".ww..", "..o.."], {'w': WHITE(1.5, True), 'g': WHITE(0, True), 'y': F_GOLD, 'o': F_ORANGE})
    c.p(157, 73, OUTL)


def moth_draw(c, t, n):
    lantern(c, 143, 34, chain=3, frame=t // 2)
    a = 2 * math.pi * t / n
    mx = 143 + int(round(6 * math.cos(a)))
    my = 42 + int(round(4 * math.sin(a * 2)))
    col = PARCH(2, True)
    c.p(mx, my, col)
    if t % 2 == 0:
        c.p(mx - 1, my - 1, col); c.p(mx + 1, my - 1, col)
    else:
        c.p(mx - 1, my, col); c.p(mx + 1, my, col)


def stencil(c, x, y, kind, col):
    arts = {
        'anchor': [".o.", "ooo", ".o.", ".o.", "ooo", "o.o"][0:0] or ["..o..", ".ooo.", "..o..", "..o..", "o.o.o", ".ooo."],
        'fish': ["......", ".ooo.o", "oooooo", ".ooo.o", "......"],
        'up': ["..o..", ".ooo.", "o.o.o", "..o..", "..o.."],
        'glass': ["o...o", ".o.o.", "..o..", "..o..", ".ooo."],
        'quill': ["...oo", "..oo.", ".oo..", ".o...", "o...."],
    }
    c.art(x, y, arts[kind], {'o': col})


def build():
    c = Canvas(W, H)
    # ---------------- vagg: stående mork plank, stenfot
    c.rect(0, 0, W, FLOOR, WOOD(-0.5))
    x = 0
    i = 0
    while x < W:
        bw = [9, 11, 8, 10][i % 4]
        t = -0.5 + [0, 0.5, 0, -0.5, 0][i % 5]
        c.rect(x, 10, bw, FLOOR - 10, WOOD(t))
        c.vl(x, 10, FLOOR - 10, WOOD(t + 0.5)); c.vl(x + bw - 1, 10, FLOOR - 10, WOOD(t - 1.5))
        c.vl(x + bw // 2, 16 + (i * 13) % 30, 14, WOOD(t - 0.5))
        c.vl(x + bw // 2 + 1, 52 + (i * 7) % 20, 10, WOOD(t - 0.5))
        if i % 3 == 1:
            ky = 30 + (i * 11) % 40
            c.art(x + 2, ky, [".kk.", "k..k", ".kk."], {'k': WOOD(t - 1)})       # kvist
        x += bw
        i += 1
    # reglar
    beam_h(c, 0, 0, W, 10, tone=0)
    for by in (40,):
        c.rect(0, by, W, 4, WOOD(0)); c.hl(0, by, W, WOOD(1)); c.hl(0, by + 3, W, WOOD(-1.5)); c.hl(0, by + 4, W, WOOD(-2))
    for bx in (18, 104, 218):
        beam_v(c, bx, 10, 6, FLOOR - 10, tone=0)
    # stenfot
    stones(c, 0, 88, W, 10, STONE, tone=-0.5, courses=(5, 5), widths=(14, 10, 16, 12))
    floor_flags(c, FLOOR, H, PLAS, tone=-0.5, rows=(4, 5, 6, 7, 8, 8))
    wall_lights = [(143, 44, 90, 2.6, 1.0), (98, 22, 70, 2.2, 1.0)]
    relight(c, (0, 0, W, FLOOR), [WOOD, STONE], wall_lights, amb=-1.0)
    relight(c, (0, FLOOR, W, H), [PLAS], [(132, 104, 80, 2.8, 0.5), (84, 102, 60, 1.6, 0.5)], amb=-1.2)

    # ---------------- litet gallerfonster
    wx, wy, ww, wh = 66, 14, 25, 21
    night_sky(c, wx + 2, wy + 2, ww - 4, wh - 4, fog_from=0.7, moon=(14, 6, 3), stars=((3, 3), (8, 8)))
    window_frame(c, wx, wy, ww, wh, cols=1, rows=1, tone=0, sill=True)
    for bx in (wx + 6, wx + 12, wx + 18):
        c.vl(bx, wy + 2, wh - 4, IRON(-1, True))
    c.p(wx + 6, wy + 3, IRON(1, True)); c.p(wx + 12, wy + 3, IRON(1, True))
    # spindelvav i fonstrets horn
    c.line(wx + ww, wy, wx + ww + 6, wy, FOG1); c.line(wx + ww, wy, wx + ww, wy - 3, FOG1); c.line(wx + ww + 1, wy - 1, wx + ww + 4, wy - 3, FOG1)

    # ---------------- porten mot kajen
    gx0, gx1, gy0 = 150, 186, 24
    # utsikt
    c.rect(gx0, gy0, gx1 - gx0, FLOOR - gy0, NIGHT1)
    c.rect(gx0, gy0 + 22, gx1 - gx0, 40, NIGHT2)
    for xx in range(gx0, gx1):
        if (xx + gy0) % 2 == 0:
            c.p(xx, gy0 + 21, NIGHT2)
    c.ell(gx0 + 9, gy0 + 9, 4, 4, FOG5); c.ell(gx0 + 10, gy0 + 10, 2, 2, FOG4); c.hl(gx0 + 3, gy0 + 11, 13, NIGHT1)
    for (sx, sy) in ((22, 5), (30, 12), (18, 16), (33, 3)):
        c.p(gx0 + sx, gy0 + sy, hx('9cc7e8'))
    # fyren langt bort
    c.rect(gx0 + 4, gy0 + 34, 2, 10, OUTL); c.rect(gx0 + 4, gy0 + 32, 2, 2, F_GOLD); c.hl(gx0 + 6, gy0 + 32, 5, hx('8f5a16')); c.hl(gx0 + 6, gy0 + 33, 3, hx('5e4c38'))
    # dimma over vattnet
    c.rect(gx0, gy0 + 42, gx1 - gx0, 10, FOG1)
    for xx in range(gx0, gx1):
        if (xx + gy0) % 2 == 0:
            c.p(xx, gy0 + 41, FOG1)
    c.hl(gx0 + 2, gy0 + 44, 14, FOG2); c.hl(gx0 + 18, gy0 + 47, 15, FOG2); c.hl(gx0 + 6, gy0 + 46, 8, FOG2)
    # mast och rigg
    c.vl(172, gy0 + 14, 38, OUTL); c.hl(167, gy0 + 20, 11, OUTL); c.hl(168, gy0 + 28, 9, OUTL)
    c.line(172, gy0 + 15, 181, gy0 + 51, OUTL); c.line(172, gy0 + 15, 165, gy0 + 51, OUTL)
    c.rect(gx0, 76, gx1 - gx0, 12, BLUE(-0.5, True))
    # kaj, pollare med mas
    c.rect(gx0, 86, gx1 - gx0, 12, STONE(0, True)); c.hl(gx0, 86, gx1 - gx0, STONE(1.5, True))
    for xx in range(gx0 + 5, gx1, 11):
        c.vl(xx, 87, 11, STONE(-1, True))
    c.hl(gx0, 92, gx1 - gx0, STONE(-1, True))
    bollard(c)
    # portomfattning
    for (px_, hi_) in ((gx0 - 4, True), (gx1, False)):
        pass
    c.rect(gx0 - 5, gy0 - 5, gx1 - gx0 + 34, 5, WOOD(0.5, True)); c.hl(gx0 - 5, gy0 - 5, gx1 - gx0 + 34, WOOD(1.5, True)); c.hl(gx0 - 5, gy0 - 1, gx1 - gx0 + 34, OUTL)
    # hoger dorrblad (stangt)
    with lit(0):
        lx0, lx1 = gx1, 214
        c.rect(lx0, gy0, lx1 - lx0, FLOOR - gy0, WOOD(0.5))
        for k in range(lx0, lx1, 7):
            c.vl(k, gy0, FLOOR - gy0, WOOD(-1)); c.vl(k + 1, gy0, FLOOR - gy0, WOOD(1.5))
        for sy in (gy0 + 8, gy0 + 60):
            c.rect(lx0, sy, lx1 - lx0, 3, IRON(-0.5)); c.hl(lx0, sy, lx1 - lx0, IRON(1))
            for rx in range(lx0 + 3, lx1, 7):
                c.p(rx, sy + 1, IRON(2))
        for k in range(28):
            c.p(lx0 + k, gy0 + 12 + (k * 46) // 27, WOOD(1.5)); c.p(lx0 + k, gy0 + 13 + (k * 46) // 27, WOOD(-0.5)); c.p(lx0 + k, gy0 + 14 + (k * 46) // 27, WOOD(-1))
        c.vl(lx0, gy0, FLOOR - gy0, OUTL); c.vl(lx1 - 1, gy0, FLOOR - gy0, OUTL)
        c.art(lx0 + 2, gy0 + 34, ["ii", "ii", "i.", "i.", "i.", "ii", "ii"], {'i': IRON(1.5)})
    # vanster dorrblad, uppslaget inat (sett fran kanten)
    c.rect(gx0 - 7, gy0, 7, FLOOR - gy0, WOOD(0, True)); c.vl(gx0 - 7, gy0, FLOOR - gy0, WOOD(1.5, True)); c.vl(gx0 - 1, gy0, FLOOR - gy0, OUTL)
    c.vl(gx0 - 4, gy0, FLOOR - gy0, WOOD(-1, True))
    for sy in (gy0 + 8, gy0 + 60):
        c.rect(gx0 - 7, sy, 6, 3, IRON(-0.5, True)); c.hl(gx0 - 7, sy, 6, IRON(1, True))
    # troskel
    c.rect(gx0 - 7, FLOOR - 2, 73, 3, STONE(0.5, True)); c.hl(gx0 - 7, FLOOR - 2, 73, STONE(2, True)); c.hl(gx0 - 7, FLOOR, 73, STONE(-1.5, True))
    # manljus och dimma in over golvet
    moon = []
    for y in range(FLOOR + 1, H - 6):
        k = y - FLOOR
        for xx in range(gx0 - k // 2, gx1 - 2 + k // 3):
            moon.append((xx, y))
    remap(c, moon, PLAS, STONE, 1)

    # ---------------- lykta pa portstolpen
    c.hl(138, 33, 6, IRON(0, True)); c.p(138, 34, IRON(-1, True)); c.p(137, 33, IRON(1.5, True))

    # ---------------- hanglykta i takbjalken
    lantern(c, 98, 10, chain=4, frame=0)
    # ---------------- blockhiss
    c.rect(114, 10, 22, 3, IRON(-0.5, True)); c.hl(114, 10, 22, IRON(1, True))
    c.rect(121, 13, 7, 9, WOOD(1, True)); c.frame(121, 13, 7, 9, OUTL); c.vl(122, 14, 7, WOOD(2, True))
    c.rect(123, 15, 3, 4, IRON(0, True)); c.p(124, 16, IRON(2, True))
    # halrep till knap pa stolpen
    c.line(121, 20, 109, 56, PARCH(-0.5, True))
    c.art(105, 55, ["i.....i", "iiiiiii", "..iii.."], {'i': IRON(1, True)})
    c.ell(108, 62, 2, 5, None, PARCH(-0.5, True)); c.vl(109, 58, 9, PARCH(0.5, True)); c.hl(107, 57, 3, PARCH(0.5, True))
    # liten talja vid porten
    c.vl(202, 10, 4, IRON(0, True)); c.ell(202, 17, 3, 3, WOOD(1, True), OUTL); c.p(202, 17, IRON(2, True))
    c.vl(200, 19, 8, PARCH(-0.5, True)); c.line(205, 18, 216, 30, PARCH(-0.5, True))

    # ---------------- ladstaplar till vanster
    shadow(c, 42, 106, 22, 3, [PLAS], -1)
    with lit(0.5):
        crate(c, 24, 104, 34, 26, tone=0.5)
        crate(c, 28, 78, 26, 22, tone=1)
    stencil(c, 38, 86, 'anchor', WOOD(-1.5, True))
    stencil(c, 38, 62, 'up', WOOD(-1, True))
    # lada som bord (plats for foremal ovanpa)
    shadow(c, 73, 106, 16, 3, [PLAS], -1)
    with lit(0.5):
        crate(c, 60, 104, 27, 24, tone=0.5, brace=False)
    stencil(c, 71, 89, 'fish', WOOD(-1.5, True))
    c.rect(60, 79, 27, 2, WOOD(2, True)); c.hl(60, 79, 27, WOOD(3, True)); c.hl(59, 81, 29, OUTL)
    # tunnor i kanten
    with lit(-0.5):
        barrel(c, 2, 104, 18, 24)
        barrel(c, 5, 80, 16, 20)
    # tunna i forgrunden
    shadow(c, 98, 113, 12, 3, [PLAS, STONE], -1)
    with lit(0.5):
        barrel(c, 88, 113, 19, 26)
    # ---------------- lang lada under kroken, med presenning i ena anden
    shadow(c, 124, 106, 22, 3, [PLAS, STONE], -1)
    with lit(0.5):
        crate(c, 110, 104, 32, 19, tone=0.5)
    c.rect(110, 84, 32, 2, WOOD(2, True)); c.hl(110, 84, 32, WOOD(3, True)); c.hl(109, 86, 34, OUTL)
    stencil(c, 123, 92, 'quill', WOOD(-1.5, True))

    # ---------------- nat, rep och flöten till hoger
    for xx in range(220, 264):
        u = (xx - 220) / 43.0
        top = 46 + int(round(8 * math.sin(u * math.pi)))
        bot = 78 + int(round(10 * math.sin(u * math.pi)))
        for yy in range(top, bot):
            if (xx + yy) % 6 == 0 or (xx - yy) % 6 == 0:
                c.p(xx, yy, PARCH(-0.5, True) if yy < top + 14 else PARCH(-1.5, True))
        c.p(xx, top, PARCH(0.5, True)); c.p(xx, top + 1, PARCH(-1, True))
        if (xx - 220) % 9 == 4:
            c.ell(xx, top, 2, 2, WOOD(1.5, True), OUTL); c.p(xx - 1, top - 1, WOOD(2.5, True))
    c.p(220, 45, IRON(1.5, True)); c.p(263, 45, IRON(1.5, True))
    # glasflote i natet
    c.ell(240, 76, 4, 4, TEAL(0.5, True), OUTL); c.p(238, 74, TEAL(2, True)); c.p(239, 73, TEAL(2, True)); c.line(236, 76, 244, 76, PARCH(-1, True)); c.line(240, 72, 240, 80, PARCH(-1, True))
    # repharva pa krok
    c.p(228, 16, IRON(1.5, True))
    c.ell(227, 26, 4, 9, None, PARCH(0.5, True)); c.ell(229, 27, 4, 9, None, PARCH(-0.5, True)); c.ell(228, 27, 3, 8, None, PARCH(-1.5, True))
    c.rect(225, 19, 7, 2, PARCH(1, True)); c.hl(225, 21, 7, PARCH(-1.5, True)); c.vl(228, 17, 2, PARCH(0, True))
    # rep pa golvet + lada vid vaggen
    shadow(c, 248, 106, 12, 2, [PLAS], -1)
    rope_coil(c, 248, 105, 8)
    with lit(0):
        crate(c, 222, 102, 16, 12, tone=0.5, brace=False)
    stencil(c, 228, 93, 'glass', WOOD(-1.5, True))
    # arbetshandskar som nagon lagt ifran sig pa tunnan
    c.art(92, 84, [".gg.gg.", "ggggggg", "ggdgggd", ".dd.dd."], {'g': PARCH(-0.5, True), 'd': PARCH(-1.5, True)})

    # tom krok pa vaggen ovanfor ladorna
    nail(c, 40, 20)

    base = c
    anims = [
        {'id': 'hook', 'rect': (119, 23, 11, 35), 'n': 6, 'fps': 4, 'draw': hook_draw},
        {'id': 'boat', 'rect': (150, 72, 36, 17), 'n': 4, 'fps': 2, 'draw': boat_draw},
        {'id': 'moth', 'rect': (136, 34, 15, 17), 'n': 8, 'fps': 7, 'draw': moth_draw},
    ]
    meta = {
        "outdoor": False,
        "spots": [
            {"id": "s1", "x": 44, "y": 131, "on": "floor"},
            {"id": "s2", "x": 128, "y": 131, "on": "floor"},
            {"id": "s3", "x": 172, "y": 129, "on": "floor"},
            {"id": "s4", "x": 222, "y": 131, "on": "floor"},
            {"id": "s5", "x": 73, "y": 80, "on": "table"},
            {"id": "s6", "x": 127, "y": 85, "on": "table"},
            {"id": "s7", "x": 40, "y": 50, "on": "wall"},
        ],
        "fixtures": [
            {"id": "door", "x": 143, "y": 19, "w": 71, "h": 81},
            {"id": "window", "x": 64, "y": 12, "w": 29, "h": 26},
            {"id": "crate", "x": 24, "y": 56, "w": 34, "h": 48},
            {"id": "barrel", "x": 88, "y": 86, "w": 19, "h": 27},
            {"id": "rope", "x": 220, "y": 44, "w": 44, "h": 46},
        ],
        "lights": [
            {"x": 143, "y": 43, "r": 26, "c": "#f2b134"},
            {"x": 98, "y": 20, "r": 22, "c": "#f2b134"},
        ],
    }
    return finish('warehouse', base, anims, meta)
