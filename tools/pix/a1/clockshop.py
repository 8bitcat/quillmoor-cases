# -*- coding: utf-8 -*-
"""Adas urmakeri."""
from lib import *

W, H = 264, 136
FLOOR = 98
SWING8 = [0, 2, 3, 2, 0, -2, -3, -2]
SWING6 = [0, 2, 2, 0, -2, -2]
SWING4 = [0, 1, 0, -1]


def big_pendulum(c, t, n):
    # golvurets pendel bakom glaset
    c.rect(188, 52, 11, 30, WOOD(-2, True))
    c.vl(188, 52, 30, INK)
    for (wx_, wl) in ((190, 16), (196, 21)):      # lod
        c.vl(wx_, 52, wl, IRON(0, True))
        c.rect(wx_ - 1, 52 + wl, 3, 6, GOLD(0, True)); c.vl(wx_ - 1, 52 + wl, 6, GOLD(1.5, True)); c.vl(wx_ + 1, 52 + wl, 6, GOLD(-1, True))
    a = SWING8[t % 8]
    c.line(193, 52, 193 + a, 74, GOLD(-0.5, True))
    c.ell(193 + a, 76, 3, 3, GOLD(0, True), GOLD(-1.5, True))
    c.p(192 + a, 75, GOLD(2, True)); c.p(192 + a, 74, GOLD(1.5, True))
    # glasglans
    c.p(197, 54, hx('5a8fc7')); c.p(196, 55, hx('5a8fc7')); c.p(195, 56, hx('3a5f9e'))


def cuckoo_pendulum(c, t, n):
    a = SWING4[t % 4] * 2
    c.line(113, 33, 113 + a, 41, WOOD(1, True))
    c.art(112 + a, 41, [".g.", "ggd", "gdd", ".d."], {'g': GREEN(1, True), 'd': GREEN(0, True)})


def school_pendulum(c, t, n):
    c.rect(162, 30, 7, 10, WOOD(-2, True))
    a = SWING6[t % 6]
    c.line(165, 30, 165 + a, 36, GOLD(-0.5, True))
    c.ell(165 + a, 37, 1, 1, GOLD(1, True))
    c.p(164 + a, 36, GOLD(2, True))
    c.p(167, 31, hx('3a5f9e'))


def lamp_draw(c, t, n):
    # bordslampans laga bakom glaset
    c.rect(114, 66, 3, 5, F_LIGHT)
    rows = CANDLE_FRAMES[t % 4]
    c.art(114, 65, rows, {'o': F_GOLD, 'y': F_LIGHT, 'c': F_CORE})
    c.vl(113, 66, 5, GOLD(-1, True)); c.vl(117, 66, 5, GOLD(-1.5, True))


def dome_draw(c, t, n):
    # arsurets fyra kulor snurrar under glaskupan
    c.rect(248, 68, 9, 4, WOOD(-2, True))
    c.vl(252, 68, 2, GOLD(-1, True))
    xs = [(-3, 3), (-2, 2), (0, 0), (2, -2)][t % 4]
    c.hl(252 + min(xs), 70, abs(xs[0] - xs[1]) + 1, GOLD(-1, True))
    for i, dx in enumerate(xs):
        front = (i == 0)
        c.p(252 + dx, 70, GOLD(1.5 if front else 0, True)); c.p(252 + dx, 71, GOLD(0.5 if front else -1, True))


def gear(c, cx, cy, r, ramp=GOLD, tone=0, rot=0):
    """Kugghjul sett uppifran: ring med tander och ekrar."""
    n = 8 if r >= 3 else 6
    for k in range(n):
        a = (k + rot * 0.5) * 2 * math.pi / n
        c.p(int(round(cx + (r + 1) * math.cos(a))), int(round(cy + (r + 1) * math.sin(a))), ramp(tone - 0.5, True))
    c.ell(cx, cy, r, r, ramp(tone, True), ramp(tone - 1, True))
    if r >= 3:
        c.ell(cx, cy, r - 2, r - 2, ramp(tone - 1.5, True))
        c.hl(cx - r + 1, cy, 2 * r - 1, ramp(tone, True)); c.vl(cx, cy - r + 1, 2 * r - 1, ramp(tone, True))
    c.p(cx, cy, WOOD(-1, True))
    c.p(cx - r + 1, cy - r + 1, ramp(tone + 1.5, True))


def movement_draw(c, t, n):
    # oppet urverk pa banken: tva hjul som griper i varandra
    c.ell(171, 73, 5, 4, GOLD(-1.5, True), OUTL)
    gear(c, 169, 73, 2, GOLD, 0.5, rot=t)
    gear(c, 173, 72, 1, GOLD, 1, rot=-t)
    c.p(173 + (1 if t % 2 == 0 else 0), 74 + (0 if t % 2 == 0 else 1), RED(1, True))   # rubin


def build():
    c = Canvas(W, H)
    # ---------------- vagg: tapet i teal med rander, brostpanel i tra
    c.rect(0, 0, W, FLOOR, TEAL(-0.5))
    for x in range(3, W, 8):
        c.vl(x, 9, 57, TEAL(-1))
        c.vl(x + 1, 9, 57, TEAL(0))
        for y in range(14, 60, 14):
            yy = y + ((x // 8) % 2) * 7                      # liten romb i tapetmonstret
            c.p(x + 4, yy, TEAL(0)); c.hl(x + 3, yy + 1, 3, TEAL(0)); c.p(x + 4, yy + 2, TEAL(-1))
    # taklist
    c.rect(0, 0, W, 9, WOOD(-0.5)); c.hl(0, 5, W, WOOD(0.5)); c.hl(0, 6, W, WOOD(-1.5)); c.hl(0, 8, W, WOOD(-2))
    for x in range(4, W, 12):
        c.rect(x, 1, 6, 3, WOOD(0)); c.hl(x, 1, 6, WOOD(0.5)); c.vl(x + 5, 1, 3, WOOD(-1.5))
    wainscot(c, 0, W, 66, FLOOR, tone=0.5, board=10)
    floor_planks(c, FLOOR, H, tone=0)
    wall_lights = [(116, 66, 70, 2.3, 1.0), (236, 22, 56, 2.2, 1.0), (80, 56, 40, 0.8, 1.0)]
    relight(c, (0, 0, W, FLOOR), [TEAL, WOOD], wall_lights, amb=-0.6, hi=1)
    floor_lights = [(132, 104, 76, 2.6, 0.45), (232, 104, 56, 2.2, 0.45), (80, 102, 34, 0.9, 0.4)]
    relight(c, (0, FLOOR, W, H), [WOOD], floor_lights, amb=-0.6)

    # ---------------- matta med rundade horn
    ry0, ry1 = 110, 128
    for y in range(ry0, ry1):
        k = y - ry0
        cut = 2 if k in (0, ry1 - ry0 - 1) else (1 if k in (1, ry1 - ry0 - 2) else 0)
        xa = 104 - k // 3 + cut; xb = 196 + k // 3 - cut
        c.hl(xa, y, xb - xa + 1, PURP(-0.5, True))
        c.p(xa, y, PARCH(0, True)); c.p(xb, y, PARCH(-0.5, True))
        if k % 2 == 1:
            c.p(xa - 1, y, PARCH(-0.5, True)); c.p(xb + 1, y, PARCH(-1, True))
        c.p(xa + 3, y, GOLD(-0.5, True)); c.p(xb - 3, y, GOLD(-0.5, True))
    c.hl(106, ry0, 89, PURP(0.5, True)); c.hl(101, ry1 - 1, 99, PURP(-1.5, True))
    c.hl(107, ry0 + 2, 87, GOLD(-0.5, True)); c.hl(103, ry1 - 3, 95, GOLD(-0.5, True))
    for k in range(7):
        cx_ = 114 + k * 12
        c.art(cx_ - 2, 116, ["..t..", ".tgt.", "tgggt", ".tgt.", "..t.."], {'t': TEAL(0.5, True), 'g': GOLD(0, True)})
    tint(c, ell_pts(140, 115, 26, 4, dither=True), [PURP, GOLD, TEAL, PARCH], 0.5)
    # ---------------- forklade pa krok och paraplystall i vansterkanten
    nail(c, 12, 40)
    c.art(6, 42, [
        "...l..l...",
        "...l..l...",
        "..llllll..",
        "..lmmmml..",
        "..lmmmmd..",
        ".llmmmmdd.",
        ".lmmmmmmd.",
        ".lmmppmmd.",
        ".lmmppmmd.",
        ".lmmmmmmd.",
        ".lmmmmmmd.",
        ".lmmmmmmd.",
        ".lmmmmmdd.",
        "..ddddd...",
    ], {'l': WOOD(1.5, True), 'm': WOOD(0.5, True), 'd': WOOD(-0.5, True), 'p': WOOD(-0.5, True)})
    c.rect(7, 86, 10, 14, IRON(-0.5, True)); c.frame(7, 86, 10, 14, OUTL); c.vl(8, 87, 12, IRON(0.5, True)); c.hl(8, 90, 8, GOLD(-0.5, True)); c.hl(8, 96, 8, GOLD(-0.5, True))
    c.line(10, 86, 8, 68, RED(0, True)); c.line(11, 86, 9, 68, RED(-1, True)); c.art(7, 64, [".ww", "w..", "w..", ".w."], {'w': WOOD(1, True)})
    c.line(14, 86, 17, 72, BLUE(0, True)); c.line(15, 86, 18, 72, BLUE(-1, True)); c.p(18, 71, GOLD(0, True)); c.p(18, 70, GOLD(1, True))
    # ---------------- butiksdorr
    with lit(0):
        dx, dy, dw, dh = 26, 38, 25, 60
        c.rect(dx - 1, dy - 2, dw + 2, 2, WOOD(0.5)); c.hl(dx - 1, dy - 2, dw + 2, WOOD(1.5))
        c.rect(dx, dy, dw, dh, WOOD(-1)); c.vl(dx, dy, dh, WOOD(0)); c.vl(dx + dw - 1, dy, dh, WOOD(-2))
        c.rect(dx + 2, dy + 2, dw - 4, dh - 3, WOOD(0.5))
        c.vl(dx + 2, dy + 2, dh - 3, WOOD(1.5)); c.vl(dx + dw - 3, dy + 2, dh - 3, WOOD(-0.5))
        # glas i ovre halvan, fyra rutor
        gx, gy, gw, gh = dx + 5, dy + 5, dw - 10, 24
        night_sky(c, gx, gy, gw, gh, fog_from=0.7, stars=((2, 3), (10, 5)))
        c.rect(gx + 9, gy + 6, 6, 18, OUTL); c.rect(gx + 11, gy + 12, 2, 3, F_GOLD)       # hus mittemot, ett tant fonster
        c.frame(gx - 1, gy - 1, gw + 2, gh + 2, WOOD(-1.5))
        c.vl(gx + gw // 2, gy, gh, WOOD(-1)); c.hl(gx, gy + gh // 2, gw, WOOD(-1))
        glass_glint(c, gx + 1, gy + 1, 3)
        # nedre spegel
        c.rect(dx + 5, dy + 34, dw - 10, 20, WOOD(0))
        c.hl(dx + 5, dy + 34, dw - 10, WOOD(-1.5)); c.vl(dx + 5, dy + 34, 20, WOOD(-1.5))
        c.hl(dx + 6, dy + 53, dw - 11, WOOD(1.5)); c.vl(dx + dw - 6, dy + 35, 19, WOOD(1.5))
        c.rect(dx + 8, dy + 38, dw - 16, 12, WOOD(0.5)); c.hl(dx + 8, dy + 38, dw - 16, WOOD(1.5))
        # handtag i massing
        c.rect(dx + dw - 5, dy + 28, 2, 5, GOLD(0)); c.p(dx + dw - 5, dy + 28, GOLD(2)); c.p(dx + dw - 4, dy + 32, GOLD(-1.5))
    # dorrklocka pa fjader
    c.art(51, 33, ["ii....", "..i...", "...i..", "...g..", "..hgd.", "..hgd.", ".hggdd", "...d.."],
          {'i': IRON(1), 'g': GOLD(0), 'h': GOLD(1.5), 'd': GOLD(-1)})
    # dorrmatta
    c.rect(28, 100, 22, 4, GREEN(-0.5, True)); c.hl(28, 100, 22, GREEN(0.5, True)); c.hl(28, 103, 22, OUTL)
    # tom krok ovanfor dorren (vaggplatsen)
    nail(c, 38, 14)

    # ---------------- skyltfonster
    wx, wy, ww, wh = 57, 26, 46, 56
    gx, gy, gw, gh = wx + 2, wy + 2, ww - 4, wh - 4
    night_sky(c, gx, gy, gw, gh, fog_from=0.72, moon=None, stars=((4, 3), (15, 6), (30, 2), (37, 8), (24, 4)))
    # hus pa andra sidan gatan
    c.poly([(gx + 20, gy + 18), (gx + 30, gy + 8), (gx + 41, gy + 18)], OUTL)
    c.rect(gx + 21, gy + 18, 21, 26, OUTL)
    c.rect(gx + 25, gy + 22, 5, 6, F_GOLD); c.vl(gx + 27, gy + 22, 6, OUTL); c.hl(gx + 25, gy + 24, 5, OUTL)
    c.rect(gx + 34, gy + 22, 5, 6, NIGHT1); c.rect(gx + 34, gy + 32, 5, 7, NIGHT1)
    c.rect(gx + 30, gy + 4, 3, 5, OUTL)   # skorsten
    # gatlykta med sken
    lx, ly = gx + 9, gy + 20
    for (ox, oy) in ell_pts(lx, ly, 7, 7, dither=True):
        if gx <= ox < gx + gw and gy <= oy < gy + gh and c.get(ox, oy) in (NIGHT1, NIGHT2, FOG1):
            c.p(ox, oy, hx('5e4c38'))
    for (ox, oy) in ell_pts(lx, ly, 4, 4, dither=True):
        if c.get(ox, oy) != OUTL:
            c.p(ox, oy, hx('8f5a16'))
    c.vl(lx, ly + 3, gh - 23, OUTL); c.hl(lx - 2, ly + 3, 5, OUTL); c.hl(lx - 1, ly - 3, 3, OUTL)
    c.rect(lx - 1, ly - 2, 3, 5, F_GOLD); c.p(lx, ly, F_CORE); c.p(lx, ly - 1, F_LIGHT)
    # butikens skylt utanfor: ett fickur i silhuett
    c.hl(gx, gy + 5, 9, OUTL); c.vl(gx + 5, gy + 5, 3, OUTL)
    c.ell(gx + 5, gy + 12, 4, 4, OUTL); c.ell(gx + 5, gy + 12, 2, 2, NIGHT2); c.p(gx + 5, gy + 12, OUTL); c.p(gx + 5, gy + 11, OUTL); c.p(gx + 6, gy + 12, OUTL)
    # dimma framfor husets fot
    c.rect(gx, gy + gh - 8, gw, 8, FOG1)
    for i in range(gx, gx + gw):
        if (i + gy + gh) % 2 == 0:
            c.p(i, gy + gh - 9, FOG1)
    c.hl(gx + 3, gy + gh - 6, 15, FOG2); c.hl(gx + 22, gy + gh - 4, 14, FOG2); c.hl(gx + 6, gy + gh - 5, 8, FOG2)
    c.vl(lx, gy + gh - 8, 8, NIGHT2)
    window_frame(c, wx, wy, ww, wh, cols=3, rows=1, tone=0, sill=False)
    c.hl(wx + 2, wy + 13, ww - 4, WOOD(0)); c.hl(wx + 2, wy + 14, ww - 4, WOOD(-1.5))
    glass_glint(c, wx + 5, wy + 18, 4); glass_glint(c, wx + 33, wy + 4, 3); glass_glint(c, wx + 20, wy + 30, 3)
    # skyltbradan med tre ur sedda bakifran (de vander sig mot gatan)
    c.rect(wx - 2, wy + wh - 1, ww + 4, 3, WOOD(1.5)); c.hl(wx - 2, wy + wh - 1, ww + 4, WOOD(2.5)); c.hl(wx - 1, wy + wh + 2, ww + 2, WOOD(-1.5))
    by = wy + wh - 1
    # 1: bordsur med handtag
    c.rect(62, by - 12, 10, 12, WOOD(0)); c.frame(62, by - 12, 10, 12, OUTL); c.vl(63, by - 11, 10, WOOD(1.5))
    c.hl(64, by - 14, 6, GOLD(0)); c.p(64, by - 13, GOLD(-1)); c.p(69, by - 13, GOLD(-1))
    c.rect(65, by - 8, 4, 5, WOOD(-1)); c.p(67, by - 6, GOLD(1.5)); c.p(66, by - 5, GOLD(0))
    # 2: vackarklocka med tva klockor
    c.ell(80, by - 6, 5, 5, IRON(1, True), OUTL); c.ell(80, by - 6, 3, 3, IRON(0, True))
    c.p(77, by - 9, IRON(3, True)); c.p(80, by - 6, GOLD(1, True)); c.p(81, by - 5, GOLD(-1, True))
    c.ell(76, by - 12, 2, 1, GOLD(0, True)); c.ell(84, by - 12, 2, 1, GOLD(0, True)); c.p(75, by - 13, GOLD(2, True))
    c.vl(80, by - 14, 2, IRON(0, True)); c.p(76, by - 1, OUTL); c.p(84, by - 1, OUTL)
    # 3: hogt smalt ur med uppdragsnyckel som sticker ut
    c.rect(90, by - 16, 8, 16, WOOD(0.5)); c.frame(90, by - 16, 8, 16, OUTL); c.vl(91, by - 15, 14, WOOD(1.5))
    c.hl(91, by - 18, 6, WOOD(-0.5)); c.hl(92, by - 19, 4, WOOD(0.5)); c.hl(90, by - 17, 8, OUTL)
    c.p(94, by - 9, OUTL); c.hl(95, by - 9, 3, GOLD(0)); c.vl(98, by - 11, 5, GOLD(1)); c.p(99, by - 11, GOLD(-1)); c.p(99, by - 7, GOLD(-1))

    # ---------------- klockvaggen
    # gokur
    c.poly([(113, 11), (105, 19), (121, 19)], WOOD(-1, True), OUTL)
    c.line(112, 13, 107, 18, WOOD(0.5, True))
    c.rect(108, 19, 11, 14, WOOD(0.5, True)); c.frame(107, 19, 13, 15, OUTL)
    c.vl(108, 20, 13, WOOD(1.5, True))
    c.rect(112, 20, 3, 3, INK); c.p(113, 21, F_GOLD); c.p(114, 21, F_ORANGE)     # goken kikar ut
    clock_face(c, 113, 28, 4, hour=3, minute=8)
    c.art(105, 25, ["g.", "gg", ".g"], {'g': GREEN(0.5, True)}); c.art(120, 25, [".g", "gg", "g."], {'g': GREEN(-0.5, True)})
    for (wx_, wl) in ((110, 13), (116, 18)):
        for k in range(wl):
            c.p(wx_, 34 + k, IRON(1, True) if k % 2 == 0 else IRON(-1, True))
        c.art(wx_ - 1, 34 + wl, ["wwd", "wdd", "wwd", "wdd", ".d."], {'w': WOOD(1, True), 'd': WOOD(-1, True)})
    # stort stationsur
    c.ell(133, 22, 10, 10, WOOD(-1, True), OUTL)
    clock_face(c, 133, 22, 9, hour=10, minute=2, ticks=False)
    for k in range(12):
        a = k * math.pi / 6
        c.p(int(round(133 + 7 * math.sin(a))), int(round(22 - 7 * math.cos(a))), WOOD(-1, True) if k % 3 else OUTL)
    c.p(127, 15, GOLD(2, True)); c.p(126, 16, GOLD(2, True))
    c.p(133, 11, IRON(1, True))
    # solur (stralar i massing)
    for k in range(8):
        a = k * math.pi / 4
        c.line(int(round(132 + 4 * math.cos(a))), int(round(43 + 4 * math.sin(a))), int(round(132 + 6 * math.cos(a))), int(round(43 + 6 * math.sin(a))), GOLD(0 if k % 2 else 1, True))
    clock_face(c, 132, 43, 3, hour=7, minute=5, ticks=False)
    # banjour
    c.rect(148, 20, 3, 15, WOOD(0.5, True)); c.vl(148, 20, 15, WOOD(1.5, True)); c.vl(150, 20, 15, WOOD(-1, True))
    c.vl(147, 20, 15, OUTL); c.vl(151, 20, 15, OUTL)
    c.rect(146, 35, 7, 11, WOOD(0.5, True)); c.frame(145, 34, 9, 13, OUTL); c.rect(147, 37, 5, 7, BLUE(-1, True))
    c.p(149, 40, GOLD(1, True)); c.vl(149, 37, 3, GOLD(-1, True)); c.p(148, 38, hx('5a8fc7'))
    c.ell(149, 16, 5, 5, WOOD(-0.5, True), OUTL)
    clock_face(c, 149, 16, 4, hour=1, minute=6)
    c.p(149, 10, GOLD(0, True)); c.p(149, 9, GOLD(1.5, True))
    # skolur: attkantig tavla och pendelskap
    c.rect(160, 27, 11, 16, WOOD(0, True)); c.frame(160, 27, 11, 16, OUTL); c.vl(161, 28, 14, WOOD(1, True))
    c.hl(162, 43, 7, OUTL); c.hl(163, 44, 5, WOOD(-1, True)); c.hl(164, 45, 3, OUTL)
    c.poly([(161, 12), (169, 12), (173, 16), (173, 24), (169, 28), (161, 28), (157, 24), (157, 16)], WOOD(0.5, True), OUTL)
    c.line(161, 13, 158, 16, WOOD(1.5, True)); c.hl(161, 13, 8, WOOD(1.5, True))
    clock_face(c, 165, 20, 6, hour=6, minute=11)
    # uggleur
    c.art(173, 33, [
        "o.....o",
        "oo...oo",
        "obbbbbo",
        "bwkbwkb",
        "bwwbwwb",
        "bbbybbb",
        "bpppppb",
        "bpkpppb",
        "bppkkpb",
        "bpppppb",
        ".bpppb.",
        ".o...o.",
    ], {'o': WOOD(-1, True), 'b': WOOD(0.5, True), 'w': PARCH(2, True), 'k': OUTL, 'y': F_GOLD, 'p': PARCH(1, True)})
    c.p(176, 31, IRON(1, True))

    # ---------------- arbetsbank
    shadow(c, 142, 106, 38, 3, [WOOD], -1)
    with lit(0.5):
        for lx_ in (110, 171):
            c.rect(lx_, 84, 4, 22, WOOD(-0.5)); c.vl(lx_, 84, 22, WOOD(0.5)); c.vl(lx_ + 3, 84, 22, WOOD(-1.5)); c.hl(lx_, 105, 4, OUTL)
        c.rect(114, 100, 57, 2, WOOD(-1)); c.hl(114, 100, 57, WOOD(0))
        # ladhurts
        c.rect(109, 83, 67, 9, WOOD(0)); c.hl(109, 91, 67, WOOD(-1.5)); c.hl(109, 83, 67, WOOD(-1))
        for dx_ in (112, 133, 154):
            c.rect(dx_, 85, 19, 5, WOOD(0.5)); c.hl(dx_, 85, 19, WOOD(1.5)); c.hl(dx_, 89, 19, WOOD(-1)); c.vl(dx_ + 18, 85, 5, WOOD(-1))
            c.p(dx_ + 9, 87, GOLD(1)); c.p(dx_ + 10, 87, GOLD(-1))
        c.rect(106, 78, 73, 3, WOOD(1.5)); c.hl(106, 78, 73, WOOD(2.5)); c.hl(108, 79, 26, WOOD(2))
        c.rect(106, 81, 73, 2, WOOD(0.5)); c.hl(106, 82, 73, WOOD(-0.5))
        c.p(106, 78, WOOD(1)); c.p(178, 78, WOOD(1))
    # en lada star pa glant - en fjader sticker ut
    c.rect(154, 85, 19, 6, WOOD(1.5, True)); c.hl(154, 85, 19, WOOD(2.5, True)); c.hl(154, 90, 19, WOOD(-1, True)); c.hl(154, 84, 19, INK)
    c.p(163, 88, GOLD(1, True)); c.p(164, 88, GOLD(-1, True))
    c.art(167, 81, ["..s", ".s.", "s..", "s.."], {'s': IRON(2, True)})   # urfjader
    # fotogenlampa med gron skarm
    c.art(109, 59, [
        "....hgg....",
        "...hgggd...",
        "..hgggggd..",
        ".hgggggggd.",
        "hgggggggggd",
        "ddddddddddd",
    ], {'h': TEAL(2, True), 'g': TEAL(1, True), 'd': TEAL(-0.5, True)})
    c.hl(110, 65, 9, F_LIGHT)
    c.rect(113, 66, 5, 5, F_LIGHT)
    c.rect(112, 71, 7, 2, GOLD(0, True)); c.hl(112, 71, 7, GOLD(1.5, True))
    c.rect(113, 73, 5, 3, GOLD(-0.5, True)); c.vl(113, 73, 3, GOLD(1, True))
    c.rect(111, 76, 9, 2, GOLD(0, True)); c.hl(111, 76, 9, GOLD(1.5, True)); c.hl(111, 77, 9, GOLD(-1.5, True))
    c.p(120, 72, GOLD(0, True)); c.p(121, 72, GOLD(-1, True))   # vekskruv
    # lupp pa stativ
    c.rect(154, 76, 7, 2, IRON(0, True)); c.hl(154, 76, 7, IRON(2, True))
    c.vl(157, 64, 12, IRON(0.5, True)); c.p(157, 64, IRON(2, True))
    c.line(157, 64, 162, 67, IRON(0.5, True))
    c.ell(164, 70, 4, 4, hx('9cc7e8'), GOLD(0, True)); c.ell(164, 70, 2, 2, hx('d8dedb'))
    c.p(162, 68, WHITE(2, True)); c.p(163, 67, WHITE(2, True)); c.p(166, 72, hx('5a8fc7'))
    # kugghjul, skruvmejsel, pincett
    gear(c, 145, 75, 2, GOLD, 0)
    gear(c, 150, 76, 1, GOLD, 1)
    c.hl(122, 77, 2, RED(1, True)); c.hl(124, 77, 5, IRON(2, True))        # mejsel (i kanten av den fria ytan)
    # fickur med kedja, uppslaget
    c.art(124, 71, [".....", ".....", ".....", "....."], {})
    # ---------------- pall
    with lit(0.5):
        c.line(150, 96, 148, 108, WOOD(-0.5)); c.line(151, 96, 149, 108, WOOD(0.5))
        c.line(161, 96, 163, 108, WOOD(-1)); c.line(160, 96, 162, 108, WOOD(0))
        c.hl(150, 103, 12, WOOD(-0.5))
        c.rect(148, 92, 16, 2, RED(0)); c.hl(148, 92, 16, RED(1)); c.hl(149, 91, 14, RED(0.5))
        c.rect(147, 94, 18, 2, WOOD(1)); c.hl(147, 95, 18, WOOD(-1)); c.p(147, 94, OUTL); c.p(164, 94, OUTL)

    # ---------------- golvur
    shadow(c, 196, 104, 13, 3, [WOOD], -1)
    with lit(0.5):
        gx0 = 183
        # fot
        c.rect(gx0, 86, 21, 17, WOOD(0)); c.frame(gx0, 86, 21, 17, OUTL)
        c.vl(gx0 + 1, 87, 15, WOOD(1)); c.rect(gx0 + 4, 90, 13, 9, WOOD(-0.5)); c.hl(gx0 + 4, 90, 13, WOOD(-1.5)); c.hl(gx0 + 5, 98, 12, WOOD(1))
        c.hl(gx0 - 1, 102, 23, OUTL); c.rect(gx0 - 1, 100, 23, 2, WOOD(-0.5)); c.hl(gx0 - 1, 100, 23, WOOD(0.5))
        # liv med glasdorr
        c.rect(gx0 + 3, 48, 15, 38, WOOD(0.5)); c.frame(gx0 + 2, 47, 17, 40, OUTL)
        c.vl(gx0 + 3, 48, 38, WOOD(1.5)); c.vl(gx0 + 17, 48, 38, WOOD(-0.5))
        c.frame(gx0 + 4, 51, 13, 32, WOOD(-1.5))
        # huv
        c.rect(gx0, 28, 21, 19, WOOD(0)); c.frame(gx0, 28, 21, 19, OUTL)
        c.vl(gx0 + 1, 29, 17, WOOD(1)); c.vl(gx0 + 19, 29, 17, WOOD(-1))
        c.hl(gx0 - 1, 46, 23, OUTL); c.hl(gx0 - 1, 45, 23, WOOD(1))
        # krona
        c.hl(gx0 - 1, 27, 23, OUTL); c.rect(gx0 - 1, 25, 23, 2, WOOD(0.5)); c.hl(gx0 - 1, 25, 23, WOOD(1.5))
        c.art(gx0 + 2, 18, [
            "........g........",
            "........g........",
            ".....ooowooo.....",
            "...oowwwwwwwoo...",
            "..owwwddwddwwwo..",
            ".owwddd.o.dddwwo.",
            "owwdd..ooo..ddwwo",
        ], {'o': OUTL, 'w': WOOD(0.5), 'd': WOOD(-0.5), 'g': GOLD(1)})
        c.p(gx0 + 1, 23, GOLD(1)); c.p(gx0 + 1, 24, GOLD(-1)); c.p(gx0 + 19, 23, GOLD(1)); c.p(gx0 + 19, 24, GOLD(-1))
    c.rect(186, 30, 15, 15, GOLD(-1.5, True))
    clock_face(c, 193, 37, 6, hour=11, minute=11)
    c.p(187, 31, GOLD(1, True)); c.p(199, 31, GOLD(1, True)); c.p(187, 43, GOLD(0, True)); c.p(199, 43, GOLD(0, True))

    # ---------------- glasdisk med fickur
    shadow(c, 236, 106, 34, 3, [WOOD], -1)
    with lit(0.5):
        c.rect(209, 79, 55, 25, WOOD(0)); c.vl(209, 79, 25, WOOD(1))
        c.rect(208, 101, 56, 4, WOOD(-1)); c.hl(208, 101, 56, WOOD(0)); c.hl(208, 104, 56, OUTL)
        c.rect(206, 74, 58, 3, WOOD(1.5)); c.hl(206, 74, 58, WOOD(2.5)); c.hl(207, 75, 24, WOOD(2))
        c.rect(206, 77, 58, 2, WOOD(0.5)); c.hl(206, 78, 58, WOOD(-1)); c.p(206, 74, WOOD(1))
    c.rect(212, 81, 52, 18, PURP(-1.5, True)); c.frame(211, 80, 54, 20, OUTL)
    c.rect(212, 89, 52, 2, PURP(-0.5, True)); c.hl(212, 89, 52, PURP(0, True)); c.rect(212, 97, 52, 2, PURP(-0.5, True))
    for i, wxp in enumerate((216, 224, 232, 240, 248, 256)):
        for (row_y, ok) in ((84, True), (92, i != 3)):
            if not ok:
                # tom plats pa sammeten: ett ur saknas, bara avtrycket kvar
                c.ell(wxp + 1, row_y + 2, 2, 2, PURP(-1, True))
                continue
            c.p(wxp + 1, row_y - 1, GOLD(1, True))
            col = GOLD if (i + row_y) % 3 else IRON
            c.ell(wxp + 1, row_y + 2, 2, 2, col(0.5, True), col(-1, True))
            c.p(wxp + 1, row_y + 2, PARCH(2, True)); c.p(wxp, row_y + 1, col(2.5, True))
    for gxp in (222,):
        for k in range(9):
            for dx_ in (0, 3):
                xx, yy = gxp + k + dx_, 98 - k * 2
                for yy2 in (yy, yy - 1):
                    if 81 <= yy2 < 99 and c.get(xx, yy2) in (PURP(-1.5, True), PURP(-0.5, True), PURP(0, True)):
                        c.p(xx, yy2, hx('3a5f9e'))
    # arsur under glaskupa
    c.rect(246, 72, 13, 2, WOOD(0.5, True)); c.hl(246, 72, 13, WOOD(1.5, True))
    c.art(247, 57, [
        "...ggggg...",
        "..g.....g..",
        ".g.......g.",
        "g.........g",
        "g.........g",
        "g.........g",
        "g.........g",
        "g.........g",
        "g.........g",
        "g.........g",
        "g.........g",
        "g.........g",
        "g.........g",
        "g.........g",
        "g.........g",
    ], {'g': hx('5a8fc7')})
    c.rect(248, 61, 9, 12, WOOD(-2, True)); c.hl(250, 58, 5, WOOD(-2, True)); c.hl(249, 59, 7, WOOD(-2, True)); c.hl(248, 60, 9, WOOD(-2, True))
    c.rect(250, 61, 5, 7, GOLD(0, True)); c.frame(250, 61, 5, 7, GOLD(-1, True)); c.p(252, 64, PARCH(2, True)); c.p(252, 63, PARCH(2, True)); c.p(251, 64, OUTL)
    c.p(249, 60, WHITE(2, True)); c.p(249, 61, WHITE(2, True)); c.p(250, 59, WHITE(2, True))

    # ---------------- hylla med bordsur
    shelf_board(c, 210, 44, 54, tone=1)
    # reseur med handtag
    c.rect(213, 33, 9, 11, GOLD(0, True)); c.frame(213, 33, 9, 11, GOLD(-1.5, True)); c.vl(214, 34, 9, GOLD(1.5, True))
    c.hl(215, 31, 5, GOLD(0, True)); c.p(215, 32, GOLD(-1, True)); c.p(219, 32, GOLD(-1, True))
    c.rect(215, 35, 5, 5, PARCH(2, True)); c.p(217, 37, OUTL); c.p(217, 36, OUTL); c.p(218, 37, OUTL)
    # pukelur
    c.art(225, 34, [
        ".....ooooo.....",
        "...oowwwwwoo...",
        "..owwwwwwwwwo..",
        ".owwwwwwwwwwwo.",
        "owwwwwwwwwwwwwo",
        "owdwwwwwwwwwdwo",
        "odddwwwwwwwdddo",
        "ooooooooooooooo",
        "ob...........do",
        "ooooooooooooooo",
    ], {'o': OUTL, 'w': WOOD(0.5, True), 'd': WOOD(-0.5, True), 'b': WOOD(1.5, True)})
    c.hl(227, 42, 11, WOOD(0, True))
    clock_face(c, 232, 39, 3, hour=4, minute=0, ticks=False)
    # vackarklocka
    c.ell(247, 38, 5, 5, RED(0.5, True), OUTL); clock_face(c, 247, 38, 3, hour=8, minute=3, ticks=False)
    c.ell(243, 32, 2, 1, GOLD(0, True)); c.ell(251, 32, 2, 1, GOLD(0, True)); c.p(242, 31, GOLD(2, True)); c.vl(247, 30, 2, IRON(1, True))
    c.p(243, 43, OUTL); c.p(251, 43, OUTL); c.p(243, 34, RED(1.5, True))
    # litet timglas
    c.art(257, 36, ["wwwww", ".gsg.", ".gsg.", "..s..", ".g.g.", ".gsg.", ".sss.", "wwwww"],
          {'w': WOOD(1, True), 'g': hx('9cc7e8'), 's': GOLD(1, True)})

    # ---------------- taklampa over disken
    c.vl(236, 9, 6, IRON(-0.5, True)); c.p(236, 9, IRON(1, True))
    c.art(230, 15, [
        ".....ggg.....",
        "....hgggd....",
        "..hhgggggdd..",
        ".hggggggggdd.",
        "hggggggggggdd",
        "...yyycyyy...",
        "....yyyyy....",
    ], {'g': GOLD(0, True), 'h': GOLD(1.5, True), 'd': GOLD(-1, True), 'y': F_LIGHT, 'c': F_CORE})

    base = c
    anims = [
        {'id': 'pendulum', 'rect': (188, 52, 11, 30), 'n': 8, 'fps': 8, 'draw': big_pendulum},
        {'id': 'cuckoo', 'rect': (109, 33, 9, 13), 'n': 4, 'fps': 6, 'draw': cuckoo_pendulum},
        {'id': 'school', 'rect': (162, 30, 7, 10), 'n': 6, 'fps': 7, 'draw': school_pendulum},
        {'id': 'lamp', 'rect': (113, 59, 5, 12), 'n': 4, 'fps': 5, 'draw': lamp_draw},
        {'id': 'movement', 'rect': (165, 68, 13, 10), 'n': 4, 'fps': 6, 'draw': movement_draw},
        {'id': 'dome', 'rect': (248, 68, 9, 4), 'n': 4, 'fps': 4, 'draw': dome_draw},
    ]
    meta = {
        "outdoor": False,
        "spots": [
            {"id": "s1", "x": 38, "y": 129, "on": "floor"},
            {"id": "s2", "x": 82, "y": 127, "on": "floor"},
            {"id": "s3", "x": 128, "y": 132, "on": "floor"},
            {"id": "s4", "x": 224, "y": 130, "on": "floor"},
            {"id": "s5", "x": 135, "y": 80, "on": "table"},
            {"id": "s6", "x": 226, "y": 76, "on": "table"},
            {"id": "s7", "x": 38, "y": 36, "on": "wall"},
        ],
        "fixtures": [
            {"id": "door", "x": 25, "y": 36, "w": 27, "h": 62},
            {"id": "window", "x": 55, "y": 26, "w": 50, "h": 60},
            {"id": "clock", "x": 182, "y": 18, "w": 23, "h": 85},
            {"id": "desk", "x": 106, "y": 58, "w": 73, "h": 48},
            {"id": "counter", "x": 206, "y": 74, "w": 58, "h": 31},
        ],
        "lights": [
            {"x": 115, "y": 67, "r": 24, "c": "#ffd98a"},
            {"x": 236, "y": 21, "r": 26, "c": "#f2b134"},
            {"x": 68, "y": 48, "r": 12, "c": "#f2b134"},
        ],
    }
    return finish('clockshop', base, anims, meta)
