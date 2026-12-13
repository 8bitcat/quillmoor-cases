# -*- coding: utf-8 -*-
"""Fyrens lamprum."""
from lib import *

W, H = 264, 136
FLOOR = 98
LCX = 132          # linsens mitt
GLASS = [hx('2a7a72'), hx('3fa796'), hx('8fe0c8'), hx('d8dedb')]


def lens_half(y):
    """Linsens halva bredd pa hojden y (bikupeform)."""
    if y < 20:
        return 0
    if y < 30:
        return 9 + (y - 20) * 10 // 10
    if y < 70:
        return 19
    if y < 84:
        return 19 - (y - 70) * 4 // 14
    return 0


def lens_draw(c, t, n):
    """Linsen: prismaringar i glas, massingsram, lysande mitt. Ljuset sveper runt (t)."""
    sweep = -22 + (t * 52) // n          # ljusbandets lage (x relativt mitten)
    for y in range(20, 84):
        hw = lens_half(y)
        for dx in range(-hw, hw + 1):
            x = LCX + dx
            # prismor: vagrata ringar som bryter ljuset, tatare mot kanterna
            ring = (y // 2) % 2
            u = abs(dx) / float(hw + 1)
            base = 1 if ring else 0
            if u < 0.35:
                base += 1
            d = abs(dx - sweep)
            if d <= 2:
                col = F_CORE
            elif d <= 5:
                col = F_LIGHT if ring else hx('fbf7ee')
            elif d <= 8:
                col = GLASS[min(3, base + 1)]
            else:
                col = GLASS[base] if dx < 12 else GLASS[max(0, base - 1)]
            c.p(x, y, col)
    # tjurogat i mitten
    for (r, col) in ((9, F_GOLD), (7, F_LIGHT), (5, F_CORE), (2, hx('fbf7ee'))):
        c.ell(LCX, 50, r, r, col)
    # koncentriska prismaringar runt tjurogat (hela bagar, inte prickar)
    for k, rr in enumerate((11, 14, 17)):
        for a in range(0, 360, 2):
            x = int(round(LCX + rr * math.cos(math.radians(a)))); y = int(round(50 + rr * math.sin(math.radians(a))))
            if abs(x - LCX) < lens_half(y) and 21 < y < 83:
                lit_ = abs(x - LCX - sweep) < 8
                c.p(x, y, F_LIGHT if lit_ else (GLASS[3] if k < 2 else GLASS[2]))
    # massingsram: ribbor och ringar
    for y in range(20, 84):
        hw = lens_half(y)
        c.p(LCX - hw - 1, y, GOLD(0, True)); c.p(LCX + hw + 1, y, GOLD(-1.5, True))
        c.p(LCX - hw, y, GOLD(1.5, True)); c.p(LCX + hw, y, GOLD(-0.5, True))
        for rx in (-10, 10):
            if abs(rx) < hw:
                c.p(LCX + rx, y, GOLD(0 if rx < 0 else -1, True))
    for ry in (20, 30, 70, 83):
        hw = lens_half(min(83, ry))
        c.hl(LCX - hw - 1, ry, 2 * hw + 3, GOLD(0, True)); c.hl(LCX - hw - 1, ry + 1, 2 * hw + 3, GOLD(-1.5, True))
        c.hl(LCX - hw, ry, 6, GOLD(1.5, True))


def sea_draw(c, t, n):
    # manens glitter pa havet i hogra ventilen
    for i, (x, y) in enumerate(((181, 33), (183, 35), (185, 33), (182, 37), (186, 36), (184, 39))):
        on = (i + t) % 3 != 0
        c.p(x, y, FOG5 if on else BLUE(0, True))
        c.p(x + 1, y, FOG3 if on and i % 2 == 0 else BLUE(0, True))


def ship_draw(c, t, n):
    # en skuta med lanterna glider langsamt forbi i vanstra ventilen
    x = 64 + t
    c.hl(x, 34, 5, OUTL); c.hl(x + 1, 35, 3, OUTL); c.vl(x + 2, 29, 5, OUTL); c.p(x + 3, 31, OUTL); c.p(x + 3, 32, OUTL); c.p(x + 4, 32, OUTL)
    c.p(x + 2, 28, F_GOLD)
    c.p(x + 2, 36, hx('8f5a16'))


def lantern_draw(c, t, n):
    lantern(c, 250, 26, chain=3, frame=t)


def porthole(c, cx, cy, kind):
    """Rund ventil i massing med bultar; natt och hav utanfor."""
    R = 11
    c.ell(cx, cy, R, R, GOLD(-0.5, True), OUTL)
    c.ell(cx, cy, R - 1, R - 1, GOLD(0, True))
    for a in range(0, 360, 45):
        x = int(round(cx + (R - 1.5) * math.cos(math.radians(a + 22)))); y = int(round(cy + (R - 1.5) * math.sin(math.radians(a + 22))))
        c.p(x, y, GOLD(-1.5, True)); c.p(x, y - 1, GOLD(1.5, True)) if a in (180, 225) else None
    for a in range(200, 290, 6):
        c.p(int(round(cx + (R - 1) * math.cos(math.radians(a)))), int(round(cy + (R - 1) * math.sin(math.radians(a)))), GOLD(1.5, True))
    r = R - 3
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy <= r * r + 1:
                if dy < -2:
                    col = NIGHT1
                elif dy < 1:
                    col = NIGHT2
                else:
                    col = BLUE(0, True) if dy < 4 else BLUE(-0.5, True)
                c.p(cx + dx, cy + dy, col)
    c.ell(cx, cy, r + 1, r + 1, None, OUTL)
    if kind == 'moon':
        c.ell(cx + 1, cy - 4, 2, 2, FOG5); c.p(cx + 2, cy - 3, FOG4)
        c.p(cx - 4, cy - 5, hx('9cc7e8')); c.p(cx + 5, cy - 2, hx('9cc7e8'))
    else:
        c.p(cx - 3, cy - 5, hx('9cc7e8')); c.p(cx + 4, cy - 6, hx('9cc7e8')); c.p(cx + 1, cy - 3, hx('9cc7e8'))
        c.hl(cx - 6, cy + 3, 4, BLUE(1, True)); c.hl(cx + 1, cy + 5, 4, BLUE(1, True))
    # glasglans
    c.p(cx - 5, cy - 3, hx('5a8fc7')); c.p(cx - 4, cy - 4, hx('5a8fc7')); c.p(cx - 3, cy - 5, hx('5a8fc7')) if kind == 'moon' else None


def oilcan(c, x, yb, big=False):
    """Oljekanna i massing med lang pip och handtag."""
    if big:
        c.rect(x, yb - 9, 9, 9, COPPER(0, True)); c.frame(x, yb - 9, 9, 9, OUTL)
        c.vl(x + 1, yb - 8, 7, COPPER(2, True)); c.vl(x + 7, yb - 8, 7, COPPER(-1, True))
        c.hl(x + 1, yb - 6, 7, COPPER(-1, True)); c.hl(x + 1, yb - 3, 7, COPPER(-1, True))
        c.hl(x + 2, yb - 11, 5, IRON(1, True)); c.p(x + 1, yb - 10, IRON(1, True)); c.p(x + 7, yb - 10, IRON(1, True))
        c.rect(x + 3, yb - 10, 3, 1, COPPER(1, True))
        return
    c.art(x, yb - 9, [
        "........s",
        ".......s.",
        "..gg..s..",
        ".hggdsh..",
        "hggggdh..",
        "hggggd.h.",
        "hggggd.h.",
        "hggggdh..",
        "ddddddd..",
    ], {'g': GOLD(0, True), 'h': GOLD(1.5, True), 'd': GOLD(-1, True), 's': GOLD(0.5, True)})


def build():
    c = Canvas(W, H)
    # ---------------- vagg: vitkalkat tegel overst, nitad jarnplat nertill
    bricks(c, 0, 10, W, 60, PLAS, tone=0.5, bh=5, bw=12, mortar=-0.5)
    py0 = 70
    c.rect(0, py0, W, FLOOR - py0, IRON(0))
    for x in range(-6, W, 30):
        c.rect(x, py0 + 2, 29, FLOOR - py0 - 4, IRON(0.5)); c.hl(x, py0 + 2, 29, IRON(1)); c.vl(x, py0 + 2, FLOOR - py0 - 4, IRON(1))
        c.hl(x, FLOOR - 3, 29, IRON(-0.5)); c.vl(x + 28, py0 + 2, FLOOR - py0 - 4, IRON(-0.5))
        for (rx, ry) in ((x + 2, py0 + 4), (x + 26, py0 + 4), (x + 2, FLOOR - 5), (x + 26, FLOOR - 5), (x + 14, py0 + 4), (x + 14, FLOOR - 5)):
            c.p(rx, ry, IRON(1.5)); c.p(rx, ry + 1, IRON(-1))
    c.rect(0, py0, W, 2, IRON(1)); c.hl(0, py0, W, IRON(1.5)); c.hl(0, py0 + 2, W, IRON(-1))
    # tak: jarnbalk med nitar
    c.rect(0, 0, W, 10, IRON(-0.5)); c.hl(0, 8, W, IRON(0.5)); c.hl(0, 9, W, IRON(-1.5))
    for x in range(5, W, 14):
        c.p(x, 4, IRON(1)); c.p(x, 5, IRON(-1.5))
    floor_planks(c, FLOOR, H, tone=0)
    wall_lights = [(LCX, 50, 120, 3.2, 1.0), (250, 36, 34, 1.3, 1.0)]
    relight(c, (0, 0, W, FLOOR), [PLAS, IRON], wall_lights, amb=-2.0, hi=1)
    relight(c, (0, FLOOR, W, H), [WOOD], [(LCX, 102, 110, 3.3, 0.5)], amb=-0.8)
    # skena i golvet runt linsen
    for a in range(0, 360, 1):
        x = int(round(LCX + 44 * math.cos(math.radians(a)))); y = int(round(106 + 7 * math.sin(math.radians(a))))
        if y >= FLOOR + 1:
            c.p(x, y, IRON(1, True) if a < 180 else IRON(-0.5, True)); c.p(x, y + 1, OUTL)

    # ---------------- livboj i vansterkanten
    c.ell(12, 40, 9, 9, WHITE(1, True), OUTL); c.ell(12, 40, 4, 4, PLAS(-1, True), OUTL)
    for (ax, ay) in ((12, 33), (12, 47), (5, 40), (19, 40)):
        c.rect(ax - 2, ay - 2, 5, 5, RED(0.5, True))
    c.ell(12, 40, 4, 4, PLAS(-1.5, True), OUTL); c.p(7, 34, WHITE(2, True)); c.p(8, 33, WHITE(2, True))
    c.p(12, 29, IRON(1, True))

    # ---------------- jarndorr till balkongen
    dx, dy, dw, dh = 26, 40, 23, 58
    c.rect(dx - 1, dy - 1, dw + 2, dh + 1, IRON(-1.5, True))
    c.rect(dx, dy, dw, dh, TEAL(-0.5, True)); c.vl(dx, dy, dh, TEAL(0.5, True)); c.hl(dx, dy, dw, TEAL(0.5, True)); c.vl(dx + dw - 1, dy, dh, TEAL(-1.5, True))
    for ry in range(dy + 3, dy + dh - 2, 9):
        c.p(dx + 2, ry, TEAL(1.5, True)); c.p(dx + dw - 3, ry, TEAL(1, True)); c.p(dx + 2, ry + 1, TEAL(-1.5, True)); c.p(dx + dw - 3, ry + 1, TEAL(-1.5, True))
    c.hl(dx + 1, dy + 28, dw - 2, TEAL(-1.5, True)); c.hl(dx + 1, dy + 29, dw - 2, TEAL(0.5, True))
    # liten ventil i dorren
    c.ell(dx + 11, dy + 13, 5, 5, GOLD(0, True), OUTL); c.ell(dx + 11, dy + 13, 3, 3, NIGHT1, OUTL); c.hl(dx + 9, dy + 14, 5, NIGHT2); c.hl(dx + 9, dy + 15, 5, BLUE(0, True))
    c.p(dx + 8, dy + 9, GOLD(2, True)); c.p(dx + 10, dy + 12, hx('9cc7e8'))
    # ratt som handtag
    c.ell(dx + 11, dy + 40, 5, 5, None, IRON(1.5, True)); c.hl(dx + 7, dy + 40, 9, IRON(1, True)); c.vl(dx + 11, dy + 36, 9, IRON(1, True)); c.p(dx + 11, dy + 40, GOLD(0, True))
    # gangjarn
    for hy in (dy + 6, dy + 48):
        c.rect(dx - 1, hy, 4, 3, IRON(0.5, True)); c.p(dx, hy + 1, IRON(2, True))
    c.rect(dx - 1, FLOOR - 2, dw + 2, 3, IRON(0, True)); c.hl(dx - 1, FLOOR - 2, dw + 2, IRON(1.5, True))

    # ---------------- ventiler
    porthole(c, 70, 32, 'ship')
    porthole(c, 184, 32, 'moon')
    # barometer mellan ventil och lins
    c.ell(96, 34, 5, 5, GOLD(0, True), OUTL); c.ell(96, 34, 3, 3, PARCH(2, True)); c.line(96, 34, 98, 32, RED(0, True)); c.p(96, 34, OUTL)
    c.p(93, 31, GOLD(2, True)); c.p(96, 28, IRON(1, True)); c.rect(95, 40, 3, 6, WOOD(0.5, True)); c.p(96, 42, WHITE(2, True)); c.p(96, 44, RED(1, True))

    # ---------------- linsen
    # fot: jarntrumma med kuggkrans
    shadow(c, LCX, 104, 30, 3, [WOOD], -1)
    c.rect(106, 99, 53, 4, IRON(-0.5, True)); c.hl(106, 99, 53, IRON(1, True)); c.hl(106, 102, 53, OUTL)
    c.rect(112, 87, 41, 12, IRON(0, True)); c.frame(112, 87, 41, 12, OUTL)
    for x in range(113, 152):
        u = (x - 113) / 38.0
        col = IRON(1.5, True) if u < 0.15 else (IRON(0.5, True) if u < 0.5 else (IRON(-0.5, True) if u < 0.85 else IRON(-1, True)))
        c.vl(x, 88, 10, col)
    for x in range(115, 151, 6):
        c.p(x, 90, IRON(2, True)); c.p(x, 91, IRON(-1.5, True)); c.p(x, 96, IRON(-1.5, True))
    # kuggkrans i massing
    c.rect(110, 84, 45, 3, GOLD(-0.5, True)); c.hl(110, 84, 45, GOLD(1, True)); c.hl(110, 86, 45, GOLD(-1.5, True))
    for x in range(110, 155, 3):
        c.p(x, 83, GOLD(0, True)); c.p(x + 1, 83, GOLD(-1, True))
    # vev
    c.hl(153, 92, 6, IRON(1, True)); c.vl(158, 89, 4, IRON(1, True)); c.rect(157, 87, 3, 2, WOOD(1, True))
    # topp: huv och ventilationskula
    c.art(LCX - 9, 10, [
        ".........g.........",
        "........ggg........",
        "........hgd........",
        ".......hgggd.......",
        ".....hhgggggdd.....",
        "...hhgggggggggdd...",
        ".hhgggggggggggggdd.",
        "hggggggggggggggggdd",
        "hggggggggggggggggdd",
        "ddddddddddddddddddd",
    ], {'g': GOLD(0, True), 'h': GOLD(1.5, True), 'd': GOLD(-1.5, True)})

    # ---------------- kikare pa stativ
    shadow(c, 66, 105, 14, 2, [WOOD], -1)
    c.line(66, 76, 56, 104, WOOD(0.5, True)); c.line(67, 76, 57, 104, WOOD(-0.5, True))
    c.line(67, 76, 78, 104, WOOD(0, True)); c.line(68, 76, 79, 104, WOOD(-1, True))
    c.vl(67, 76, 28, WOOD(0.5, True)); c.vl(68, 80, 24, WOOD(-1, True))
    c.hl(55, 104, 3, OUTL); c.hl(78, 104, 3, OUTL); c.hl(66, 104, 3, OUTL)
    c.rect(65, 73, 5, 3, GOLD(-0.5, True)); c.hl(65, 73, 5, GOLD(1, True))
    # tub: pekar snett upp mot ventilen
    for k in range(26):
        x = 54 + k
        y = 60 + (k * 12) // 25
        thick = 4 if k < 9 else 3
        for j in range(thick):
            col = GOLD(1.5, True) if j == 0 else (GOLD(0, True) if j < thick - 1 else GOLD(-1.5, True))
            c.p(x, y + j - (1 if k < 9 else 0), col)
    for kx in (54, 62, 63, 72):
        y = 60 + ((kx - 54) * 12) // 25
        c.vl(kx, y - 1, 5, GOLD(-1.5, True))
    c.vl(53, 58, 6, hx('9cc7e8')); c.p(53, 59, WHITE(2, True))
    c.rect(80, 71, 2, 4, OUTL)

    # ---------------- sjomanskista
    shadow(c, 95, 105, 14, 2, [WOOD], -1)
    with lit(0.5):
        c.rect(83, 89, 24, 15, WOOD(0)); c.frame(83, 89, 24, 15, OUTL)
        c.rect(84, 90, 22, 3, WOOD(1)); c.hl(84, 90, 22, WOOD(2)); c.hl(84, 93, 22, WOOD(-1.5))
        c.hl(84, 97, 22, WOOD(-0.5)); c.hl(84, 98, 22, WOOD(0.5))
        for bx in (87, 101):
            c.rect(bx, 89, 2, 15, IRON(0)); c.vl(bx, 89, 15, IRON(1.5)); c.p(bx, 92, IRON(-1)); c.p(bx, 100, IRON(-1))
        c.rect(94, 93, 3, 4, GOLD(0)); c.p(94, 93, GOLD(2)); c.p(95, 95, OUTL)
        c.hl(82, 88, 26, WOOD(1.5)); c.hl(82, 87, 26, WOOD(2.5)); c.p(82, 87, OUTL); c.p(107, 87, OUTL)

    # ---------------- arbetsbank med oljekannor
    shadow(c, 186, 106, 24, 3, [WOOD], -1)
    with lit(0.5):
        c.rect(166, 84, 38, 20, WOOD(-1.5))
        for lx in (165, 201):
            c.rect(lx, 84, 4, 21, WOOD(-0.5)); c.vl(lx, 84, 21, WOOD(0.5)); c.vl(lx + 3, 84, 21, WOOD(-1.5)); c.hl(lx, 104, 4, OUTL)
        c.rect(169, 96, 32, 2, WOOD(0)); c.hl(169, 96, 32, WOOD(1))
        c.rect(163, 80, 44, 3, WOOD(1.5)); c.hl(163, 80, 44, WOOD(2.5)); c.rect(163, 83, 44, 1, WOOD(-0.5))
        c.p(163, 80, WOOD(1)); c.p(206, 80, WOOD(1))
    oilcan(c, 165, 80)
    c.art(174, 74, ["rrrr.", "rwrrr", "rrrrr", ".drrd", "..dd.", "..d..", ], {'r': RED(0, True), 'w': RED(1, True), 'd': RED(-1, True)})    # trasa over kanten
    oilcan(c, 171, 96, big=True); oilcan(c, 182, 96, big=True)
    c.rect(192, 90, 7, 6, TEAL(0, True)); c.frame(192, 90, 7, 6, OUTL); c.hl(193, 92, 5, PARCH(1, True)); c.hl(194, 89, 3, IRON(1, True))
    # oljeflack pa golvet under kannan
    c.hl(157, 109, 7, WOOD(-2, True)); c.hl(158, 110, 5, WOOD(-2, True)); c.p(159, 109, WOOD(-0.5, True))
    oilcan(c, 156, 108, big=True)

    # ---------------- spiraltrappans racke
    # halet i golvet
    for (ox, oy) in ell_pts(234, 108, 24, 7):
        c.p(ox, oy, INK)
    for y in range(101, 116):
        xs = [x for (x, yy) in ell_pts(234, 108, 24, 7) if yy == y]
        if xs:
            c.p(min(xs), y, IRON(1, True)); c.p(max(xs), y, IRON(-0.5, True))
    # trappsteg som svanger ner i morkret runt mittstolpen
    c.poly([(234, 105), (213, 106), (215, 109), (234, 107)], IRON(1.5, True))
    c.line(213, 106, 234, 105, IRON(2.5, True))
    c.poly([(234, 108), (217, 111), (225, 113), (234, 109)], IRON(0.5, True))
    c.line(217, 111, 234, 108, IRON(1.5, True))
    c.poly([(234, 110), (229, 114), (238, 114), (236, 110)], IRON(-0.5, True))
    c.line(229, 113, 234, 110, IRON(0.5, True))
    c.poly([(236, 109), (243, 113), (250, 111), (237, 108)], IRON(-1, True))
    c.rect(233, 80, 3, 30, IRON(0, True)); c.vl(233, 80, 30, IRON(1.5, True)); c.vl(235, 80, 30, IRON(-1, True))
    c.rect(232, 77, 5, 3, GOLD(0, True)); c.hl(233, 76, 3, GOLD(1, True)); c.p(233, 77, GOLD(2, True))
    # racke runt bakkanten
    posts = [(210, 104), (216, 101), (224, 100), (234, 99), (244, 100), (252, 101), (258, 104)]
    for (px_, pb) in posts:
        c.vl(px_, 76, pb - 76, IRON(2, True)); c.vl(px_ + 1, 76, pb - 76, IRON(0, True))
    for i in range(len(posts) - 1):
        (x0, _), (x1, _) = posts[i], posts[i + 1]
        yo = [0, -1, -2, -2, -1, 0][i]
        yn = [-1, -2, -2, -1, 0, 0][i]
        c.line(x0, 74 + yo, x1, 74 + yn, GOLD(1.5, True)); c.line(x0, 75 + yo, x1, 75 + yn, GOLD(0, True)); c.line(x0, 76 + yo, x1, 76 + yn, GOLD(-1.5, True))
        c.line(x0, 85 + yo, x1, 85 + yn, IRON(1.5, True))
        c.line(x0, 93 + yo, x1, 93 + yn, IRON(0.5, True))
        # smala mellanstanger
        xm = (x0 + x1) // 2
        c.vl(xm, 77 + (yo + yn) // 2, 16, IRON(0.5, True))
    c.rect(209, 72, 3, 3, GOLD(1, True)); c.p(209, 72, GOLD(2, True)); c.rect(258, 72, 3, 3, GOLD(0, True))
    # tom krok + stormlykta pa vaggen ovanfor trappan
    nail(c, 228, 34)
    c.hl(246, 24, 5, IRON(0, True)); c.p(246, 25, IRON(-1, True)); c.p(245, 24, IRON(1.5, True))

    base = c
    anims = [
        {'id': 'lens', 'rect': (111, 20, 43, 65), 'n': 8, 'fps': 6, 'draw': lens_draw},
        {'id': 'sea', 'rect': (180, 32, 9, 8), 'n': 6, 'fps': 4, 'draw': sea_draw},
        {'id': 'ship', 'rect': (63, 28, 14, 9), 'n': 8, 'fps': 1, 'draw': ship_draw},
        {'id': 'lantern', 'rect': (245, 26, 11, 17), 'n': 2, 'fps': 3, 'draw': lantern_draw},
    ]
    meta = {
        "outdoor": False,
        "spots": [
            {"id": "s1", "x": 38, "y": 128, "on": "floor"},
            {"id": "s2", "x": 68, "y": 132, "on": "floor"},
            {"id": "s3", "x": 132, "y": 132, "on": "floor"},
            {"id": "s4", "x": 186, "y": 131, "on": "floor"},
            {"id": "s5", "x": 95, "y": 88, "on": "table"},
            {"id": "s6", "x": 193, "y": 81, "on": "table"},
            {"id": "s7", "x": 228, "y": 58, "on": "wall"},
        ],
        "fixtures": [
            {"id": "door", "x": 25, "y": 39, "w": 25, "h": 60},
            {"id": "window", "x": 59, "y": 21, "w": 23, "h": 23},
            {"id": "lens", "x": 106, "y": 10, "w": 53, "h": 93},
            {"id": "telescope", "x": 52, "y": 57, "w": 30, "h": 48},
            {"id": "stairs", "x": 208, "y": 72, "w": 54, "h": 44},
        ],
        "lights": [
            {"x": 132, "y": 50, "r": 46, "c": "#ffd98a"},
            {"x": 250, "y": 35, "r": 16, "c": "#f2b134"},
        ],
    }
    return finish('lighthouse', base, anims, meta)
