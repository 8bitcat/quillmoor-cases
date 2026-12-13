# -*- coding: utf-8 -*-
"""Torget. 264 x 136."""
from lib import *
from parts import *

W, Hh = 264, 136
G = 100
LAMPS = ((91, 103), (175, 103))
LHT = 56
FX = 133


def lamp_center(l):
    return (l[0], l[1] - LHT + 7)


def far(c):
    bands(c, 0, W - 1, [(0, N0, 0), (10, N1, 10), (40, N2, 14)], y1=G)
    for (x, y, col) in ((20, 6, F0), (58, 12, F1), (96, 5, F0), (170, 8, F0), (206, 14, F1), (246, 6, F0), (232, 22, N3),
                        (40, 24, N3)):
        c.px(x, y, col)
    # sidohus i silhuett (dimblatt)
    def hus(x0, x1, yt, rh, col, wins=()):
        w = x1 - x0 + 1
        for k in range(rh):
            ins = int((rh - 1 - k) * (w / 2.0) / rh)
            c.hl(x0 + ins, x1 - ins, yt + k, col)
        c.rect(x0, yt + rh, x1, 99, col)
        for (wx, wy, lit) in wins:
            c.rect(wx, wy, wx + 3, wy + 5, G4 if lit else N2)
            if lit:
                c.rect(wx + 1, wy + 1, wx + 2, wy + 4, G3)
    hus(0, 30, 30, 16, N3, ((6, 54, True), (18, 54, False), (6, 70, False), (20, 70, True)))
    hus(31, 62, 40, 12, N3, ((38, 58, False), (50, 58, True), (40, 74, False)))
    hus(63, 82, 34, 14, N3, ((68, 56, True), (74, 72, False)))
    hus(186, 208, 36, 14, N3, ((191, 58, False), (200, 58, True), (194, 74, False)))
    hus(209, 240, 28, 16, N3, ((214, 52, True), (228, 52, False), (216, 70, True), (230, 70, False)))
    hus(241, 263, 40, 12, N3, ((246, 60, False), (255, 60, True)))
    for (x, y) in ((24, 26), (70, 30), (214, 24)):          # skorstenar
        c.rect(x, y, x + 3, y + 8, N3)
    # radhuset
    x0, x1 = 84, 184
    c.rect(x0, 44, x1, 99, N3)
    c.dith(x0, 44, x1, 99, F0, 6)
    c.dith(x0, 44, x0 + 30, 99, F0, 10)
    for k in range(10):                                     # valmat tak
        c.hl(x0 - 2 + k, x1 + 2 - k, 43 - k, N2)
    c.hl(x0 - 2, x1 + 2, 44, N2)
    c.hl(x0 + 8, x1 - 8, 34, N3)
    for x in range(x0 + 10, x1 - 8, 16):                    # takkupor
        if abs(x + 2 - FX) < 20:
            continue
        c.rect(x, 37, x + 4, 42, N3)
        c.px(x + 2, 36, N3)
        c.px(x + 2, 39, G4)
    # klocktornet
    tx0, tx1 = 121, 145
    c.rect(tx0, 12, tx1, 46, N3)
    c.dith(tx0, 12, tx1 - 8, 46, F0, 8)
    c.vl(tx0, 12, 46, F0)
    c.vl(tx1, 12, 46, N2)
    c.hl(tx0 - 1, tx1 + 1, 12, N2)
    c.hl(tx0 - 1, tx1 + 1, 36, N2)
    for k in range(7):
        c.hl(tx0 + k * 2 - 1, tx1 - k * 2 + 1, 11 - k, N2)
    c.vl(FX, 0, 5, N2)
    c.px(FX + 1, 1, N2)
    c.px(FX + 2, 2, N2)
    # urtavlan: varm lysande skiva
    for y in range(15, 34):
        for x in range(tx0 + 3, tx1 - 2):
            d = ((x - FX) ** 2 + (y - 24) ** 2) ** 0.5
            if d <= 8.4:
                c.px(x, y, N1 if d > 7.2 else (G1 if d > 3 else G0))
    for (dx, dy) in ((0, -6), (6, 0), (0, 6), (-6, 0)):
        c.px(FX + dx, 24 + dy, G4)
    for (dx, dy) in ((3, -5), (5, -3), (5, 3), (3, 5), (-3, 5), (-5, 3), (-5, -3), (-3, -5)):
        c.px(FX + dx, 24 + dy, G3)
    c.line(FX, 24, FX - 3, 21, N0)       # timvisare (tio)
    c.line(FX, 24, FX + 2, 19, N0)       # minutvisare
    c.px(FX, 24, N0)
    c.glow(FX, 24, 16, N3, power=0.9, only={N0, N1, N2})
    # fasad: fonsterrad + valvgang
    c.hl(x0, x1, 62, N2)
    c.hl(x0, x1, 63, F0)
    for i, x in enumerate(range(x0 + 6, x1 - 6, 11)):
        lit = i in (1, 4, 7)
        c.rect(x, 49, x + 5, 59, N2)
        c.rect(x + 1, 50, x + 4, 58, G3 if lit else N1)
        if lit:
            c.rect(x + 1, 53, x + 4, 58, G2)
        c.vl(x + 2, 50, 58, N2) if not lit else c.vl(x + 3, 50, 58, G4)
        c.hl(x, x + 5, 48, F0)
    for x in range(x0 + 4, x1 - 8, 14):                     # arkadbagar
        mid = False
        for y in range(70, 100):
            ins = {70: 4, 71: 2, 72: 1}.get(y, 0)
            c.hl(x + ins, x + 10 - ins, y, G4 if mid and y > 76 else N2)
        if mid:
            c.rect(x + 2, 80, x + 8, 99, G3)
            c.rect(x + 4, 84, x + 6, 99, G2)
        c.vl(x - 2, 68, 99, F0)
    # dimma
    c.dith(0, 64, W - 1, 75, F0, 2)
    c.dith(0, 76, W - 1, 88, F0, 4)
    c.dith(0, 89, W - 1, 99, F0, 6)


def awning(c, x0, x1, y0, cols, lit=True):
    """Randigt marknadstak, frontvy. cols=(farg, farg_skugga, vit, vit_skugga)."""
    a, a2, b, b2 = cols
    h = 15
    for y in range(y0, y0 + h):
        for x in range(x0, x1 + 1):
            st = ((x - x0) // 7) % 2
            low = (y - y0) >= 10
            col = (a2 if low else a) if st == 0 else (b2 if low else b)
            if y == y0:
                col = b if st else R0 if a == R1 else T0
            if (x - x0) % 7 == 6 and low:
                col = a2 if st == 0 else b2
            c.px(x, y, col)
    # uddar
    for x in range(x0, x1 + 1):
        st = ((x - x0) // 7) % 2
        rel = (x - x0) % 7
        col = a2 if st == 0 else b2
        c.px(x, y0 + h, col)
        if 1 <= rel <= 5:
            c.px(x, y0 + h + 1, col)
        if 2 <= rel <= 4:
            c.px(x, y0 + h + 2, N1 if False else col)
    c.hl(x0, x1, y0 - 1, N0)
    c.vl(x0 - 1, y0, y0 + h, N0)
    c.vl(x1 + 1, y0, y0 + h, N0)


def fruit_row(c, x, y, n, kind):
    """Rad med frukter (3x3 px) i en korg/lada."""
    pal = {'apple': (R1, R0, R2), 'orange': (G2, G1, G3), 'pear': (GR1, H('9bb85a'), GR0), 'plum': (L1, L0, L2)}[kind]
    for i in range(n):
        fx = x + i * 4
        c.rect(fx, y, fx + 2, y + 2, pal[0])
        c.px(fx, y, pal[1])
        c.px(fx + 2, y + 2, pal[2])
        c.px(fx + 1, y - 1, W3 if kind != 'orange' else GR0)


def stall(c, x0, x1, cols, goods_left, back=(N1, N2)):
    # bakvagg (tyg)
    c.rect(x0 + 2, 54, x1 - 2, 99, back[0])
    for x in range(x0 + 8, x1 - 4, 9):
        c.vl(x, 58, 84, back[1])
    c.rect(x0 + 2, 54, x1 - 2, 60, N0)
    # stolpar
    for px_ in (x0, x1 - 2):
        c.rect(px_, 40, px_ + 2, 101, W3)
        c.vl(px_, 40, 101, W2)
        c.vl(px_ + 2, 40, 101, W4)
    awning(c, x0 - 3, x1 + 3, 38, cols)
    # disk
    c.rect(x0 - 1, 84, x1 + 1, 86, W1)
    c.hl(x0 - 1, x1 + 1, 84, W0)
    c.hl(x0 - 1, x1 + 1, 87, N0)
    c.rect(x0 + 1, 88, x1 - 1, 101, W2)
    for x in range(x0 + 1, x1, 8):
        c.vl(x, 88, 101, W3)
        c.vl(x + 1, 88, 101, W1)
    c.hl(x0 + 1, x1 - 1, 88, W3)
    c.hl(x0 + 1, x1 - 1, 101, W4)
    c.hl(x0 + 1, x1 - 1, 102, N0)
    # varor
    gx = x0 + 3 if goods_left else x1 - 33
    for bi, kind in enumerate(('apple', 'orange')):
        bx = gx + bi * 16
        c.rect(bx, 78, bx + 13, 83, PA3)                 # korg
        c.hl(bx, bx + 13, 78, PA2)
        for xx in range(bx, bx + 14, 2):
            c.px(xx, 80, PA4)
            c.px(xx + 1, 82, PA4)
        c.vl(bx + 13, 78, 83, PA4)
        fruit_row(c, bx + 1, 75, 3, kind)
        fruit_row(c, bx + 3, 72, 2, kind)
    # hangande knippen (lok/orter) pa varusidan + liten vag
    hx = x0 + 6 if goods_left else x1 - 30
    for i in range(3):
        xx = hx + i * 9
        c.vl(xx, 57, 60, PA4)
        for (dx, dy, col) in ((0, 61, PA2), (-1, 62, PA2), (0, 62, PA1), (1, 62, PA3), (-1, 63, PA3), (0, 63, PA2),
                              (1, 63, PA4), (0, 64, PA3), (-1, 65, PA2), (0, 65, PA2), (1, 65, PA4), (0, 66, PA3)):
            c.px(xx + dx, dy, col if i != 1 else {PA1: R0, PA2: R1, PA3: R2, PA4: R2}[col])


def fruit_crate(c, x, y, kind, w=17):
    crate(c, x, y, w, 10, lit=1)
    fruit_row(c, x + 1, y - 2, (w - 1) // 4, kind)
    fruit_row(c, x + 3, y - 5, (w - 5) // 4, kind)


def fountain(c, f):
    # ovre skal + pelare
    c.rect(FX - 3, 68, FX + 3, 88, F1)
    c.vl(FX - 3, 68, 88, F3)
    c.vl(FX - 2, 68, 88, F2)
    c.vl(FX + 2, 68, 88, F0)
    c.vl(FX + 3, 68, 88, N3)
    for y in (72, 80):
        c.hl(FX - 4, FX + 4, y, F0)
        c.px(FX - 4, y, F2)
    for (y, hw, col) in ((62, 13, F3), (63, 15, F2), (64, 15, F1), (65, 13, F0), (66, 10, F0), (67, 6, N3)):
        c.hl(FX - hw, FX + hw, y, col)
    c.hl(FX - 11, FX + 11, 63, B2)            # vatten i skalen
    c.hl(FX - 9, FX + 6, 63, B1)
    c.px(FX - 15, 63, F3)
    c.px(FX + 15, 64, N3)
    c.hl(FX + 8, FX + 13, 65, N3)
    # topp: liten fisk-/knoppfigur
    c.rect(FX - 1, 55, FX + 1, 61, F1)
    c.vl(FX - 1, 55, 61, F3)
    c.vl(FX + 1, 55, 61, F0)
    c.rect(FX - 2, 51, FX + 2, 54, F1)
    c.hl(FX - 1, FX + 1, 50, F2)
    c.px(FX - 2, 51, F3)
    c.px(FX - 1, 50, F3)
    c.vl(FX + 2, 52, 54, F0)
    # nedre bassang
    for (y, hw, col) in ((87, 22, F3), (88, 25, F2), (89, 26, F1), (90, 26, F2)):
        c.hl(FX - hw, FX + hw, y, col)
    c.hl(FX - 21, FX + 21, 88, B3)
    c.hl(FX - 23, FX + 23, 89, B2)
    c.rect(FX - 3, 86, FX + 3, 88, F1)
    c.vl(FX - 3, 86, 88, F3)
    c.vl(FX + 3, 86, 88, N3)
    for y in range(91, 105):
        for x in range(FX - 26, FX + 27):
            rel = (x - (FX - 26)) / 52.0
            sh = F2 if rel < 0.12 else (F1 if rel < 0.55 else (F0 if rel < 0.88 else N3))
            if y == 91:
                sh = F0 if rel < 0.88 else N3
            if (x - FX) % 13 == 6 and 93 <= y <= 102:
                sh = N3
            if y in (93, 102) and abs((x - FX) % 13 - 6) > 1:
                sh = F0 if rel < 0.55 else N3
            c.px(x, y, sh)
    c.hl(FX - 28, FX + 28, 105, F2)
    c.rect(FX - 29, 106, FX + 29, 108, F0)
    c.hl(FX - 29, FX + 29, 106, F1)
    c.hl(FX - 29, FX + 29, 109, N0)
    c.rect(FX + 20, 106, FX + 29, 108, N3)
    # varmt lyktsken pa bassangens kanter
    for x in list(range(FX - 26, FX - 20)) + list(range(FX + 21, FX + 27)):
        for y in range(92, 104):
            if bay(x, y) < 6:
                c.px(x, y, PA2)
    # ---- vatten (animerat) ----
    streams = (-13, -7, 7, 13)
    for si, dx in enumerate(streams):
        x = FX + dx
        for y in range(64, 89):
            ph = (y - f * 2 + si * 3) % 6
            col = B0 if ph < 3 else (WH0 if ph == 3 else B1)
            if y < 66:
                col = B0
            c.px(x, y, col)
        # stank i bassangen
        sp = [((-1, 0), (1, 0), (0, -1)), ((-2, 0), (2, 0), (0, 0)), ((-2, -1), (2, -1), (0, 0)),
              ((-1, 0), (1, 0), (0, 0))][(f + si) % 4]
        for (ax, ay) in sp:
            c.px(x + ax, 88 + ay, WH0)
    # ringar pa vattenytan
    for k in range(-20, 21):
        if (k + f * 2) % 8 == 0 and abs(k) not in (7, 13):
            c.px(FX + k, 89, B0)
        if (k + f * 2 + 4) % 8 == 0 and abs(k) < 19 and abs(k) not in (7, 13):
            c.px(FX + k, 88, B1)
    # liten strale ur toppen
    top = [((0, -1), (0, -2), (-1, -3), (1, -3)), ((0, -1), (0, -2), (0, -3), (-2, -3), (2, -3)),
           ((0, -1), (0, -2), (-1, -3), (1, -3), (-2, -2), (2, -2)), ((0, -1), (0, -2), (-2, -2), (2, -2))][f % 4]
    for (ax, ay) in top:
        c.px(FX + ax, 50 + ay, B0)
    for si, dx in enumerate((-3, 3)):
        for y in range(50, 63):
            if (y - f * 2 + si * 2) % 5 < 2:
                c.px(FX + dx + (1 if dx > 0 and y > 56 else (-1 if dx < 0 and y > 56 else 0)), y, B0)


def render(st=None):
    st = st or {}
    c = Cv(W, Hh, N0)
    far(c)
    # mark
    Lg = Light()
    for l in LAMPS:
        Lg.add(l[0], l[1] + 5, 46, 20, 3.4)
    Lg.add(40, 106, 44, 10, 1.4)
    Lg.add(224, 106, 44, 10, 1.4)
    Lg.cold_fn = lambda x, y: max(0.0, 1.6 - (y - G) / 36.0 * 1.5)

    def refl(x, y):
        d = y - G
        v = 0.0
        for l in LAMPS:
            v = max(v, max(0.0, 1 - abs(x - l[0]) / 5.0) * max(0.0, 1 - d / 28.0))
        return v
    cobbles(c, Lg, G, Hh - 1, FX, h0=2.4, grow=0.5, ratio=1.5, refl=refl)
    # stand
    stall(c, 8, 74, (R1, R2, PA0, PA2), goods_left=True)
    stall(c, 192, 256, (T1, T2, PA0, PA2), goods_left=False)
    # liten hanglykta under vanstra standets tak
    c.vl(40, 54, 58, N0)
    c.rect(38, 59, 42, 64, G2)
    c.rect(39, 60, 41, 63, G1)
    c.px(40, 62, G0)
    c.hl(37, 43, 58, N0)
    c.hl(38, 42, 65, N0)
    c.vl(37, 59, 64, N0)
    c.vl(43, 59, 64, N0)
    c.glow(40, 61, 10, W3, power=0.9, only={N1, N2})
    # balansvag i hogra standet
    c.vl(238, 54, 60, N0)
    c.hl(231, 245, 61, G3)
    c.px(238, 61, G1)
    for xx in (231, 245):
        c.vl(xx, 62, 66, N3)
        c.hl(xx - 3, xx + 3, 67, G3)
        c.hl(xx - 2, xx + 2, 68, G4)
    # fruktlador pa marken
    fruit_crate(c, 60, 108, 'pear', 17)
    fruit_crate(c, 232, 110, 'plum', 17)
    fruit_crate(c, 240, 99, 'apple', 17) if False else None
    for l in LAMPS:
        street_lamp(c, l[0], l[1], LHT, flame=st.get('flame', 0))
    fountain(c, st.get('water', 0))
    # lada som bord-plats bredvid hogra lyktan
    crate(c, 163, 95, 24, 16, lit=1)
    c.hl(163, 186, 111, N0)
    return c


def build():
    base = render({'water': 0, 'flame': 0})
    save(base.im, 'square.png')
    anims = []
    fr = [render({'water': f}).crop(FX - 24, 45, 48, 46) for f in range(6)]
    save(strip(fr), 'square_fountain.png')
    anims.append({"file": "scenes/square_fountain.png", "x": FX - 24, "y": 45, "fw": 48, "fh": 46, "n": 6, "fps": 8})
    lx, ly = lamp_center(LAMPS[0])
    fr = [render({'flame': f}).crop(lx - 3, ly - 5, 7, 10) for f in range(4)]
    save(strip(fr), 'square_flame.png')
    for l in LAMPS:
        cx, cy = lamp_center(l)
        anims.append({"file": "scenes/square_flame.png", "x": cx - 3, "y": cy - 5, "fw": 7, "fh": 10, "n": 4, "fps": 7})
    entry = {
        "file": "scenes/square.png", "w": W, "h": Hh, "outdoor": True,
        "spots": [{"id": "s1", "x": 36, "y": 128, "on": "floor"},
                  {"id": "s2", "x": 98, "y": 130, "on": "floor"},
                  {"id": "s3", "x": 140, "y": 133, "on": "floor"},
                  {"id": "s4", "x": 208, "y": 128, "on": "floor"},
                  {"id": "s5", "x": 58, "y": 84, "on": "table"},
                  {"id": "s6", "x": 175, "y": 95, "on": "table"},
                  {"id": "s7", "x": 208, "y": 82, "on": "wall"}],
        "fixtures": [{"id": "clock", "x": 121, "y": 12, "w": 25, "h": 26},
                     {"id": "door", "x": 126, "y": 70, "w": 12, "h": 16},
                     {"id": "window", "x": 100, "y": 48, "w": 8, "h": 13},
                     {"id": "counter", "x": 7, "y": 84, "w": 69, "h": 18},
                     {"id": "lamp", "x": 85, "y": 46, "w": 12, "h": 57},
                     {"id": "crate", "x": 163, "y": 95, "w": 24, "h": 17}],
        "lights": [{"x": lamp_center(LAMPS[0])[0], "y": lamp_center(LAMPS[0])[1], "r": 30, "c": "#f2b134"},
                   {"x": lamp_center(LAMPS[1])[0], "y": lamp_center(LAMPS[1])[1], "r": 30, "c": "#f2b134"},
                   {"x": FX, "y": 24, "r": 14, "c": "#ffd98a"}],
        "anims": anims,
    }
    return entry, base
