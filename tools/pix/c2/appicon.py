# -*- coding: utf-8 -*-
"""Appikonen: ritas i 64×64 och skalas ×16 till 1024×1024 (RGB, ingen alfa, täcker hela ytan).
Motiv: ett förstoringsglas över en glimmande guldklocka på kullersten, en varm lykta uppe till
vänster och dimblå natt bakom. Diagonalen lykta -> lins -> handtag bär bilden."""
import math
from PIL import Image
from px import *

N = 64
C = {k: hx(v) for k, v in dict(
    n0='12111f', n1='1b1a2e', n2='262544', n3='343a5e', f1='4b5d67', f2='64798a', f3='8a9ba6', f4='b4c0c4',
    f5='d8dedb', w0='fbf7ee', g0='fff3c4', g1='ffd98a', g2='f2b134', g3='c9861f', g4='8f5a16',
    t1='c9925a', t2='a36b3f', t3='7a4a2c', t4='55301f', t5='3a2018', p4='8c7654', p5='5e4c38',
    b1='9cc7e8', b2='5a8fc7', b3='3a5f9e', b4='27407a', r1='b8433a').items()}

LX, LY, LR_OUT, LR_IN = 34.5, 35.5, 21.0, 17.6     # linsen
WX, WY, WR = 35.0, 37.5, 11.0                      # klockan
TILT = math.radians(30)                            # kronan pekar snett upp åt höger
LANT = (10, 10)                                    # lyktans ljuspunkt
HOR = 17                                           # där gatan börjar


def stones(y0, heights, wpat, pal, shift=0, grow=0.22):
    """Kullersten i rader. Varje sten får sin palett efter sin mittpunkt (pal(cx, cy) ->
    (fog, skugga, bas, ljus, glans)), rundade hörn, ljus kant uppe/vänster och mörk nere/höger.
    wpat: bredder som upprepas, förskjutna rad för rad, så att det inte blir ett tegelförband."""
    out = {}
    y = y0
    for r, h in enumerate(heights):
        scale = 1.0 + (h - heights[0]) * grow
        ws = [max(4, int(round(w * scale))) for w in wpat]
        x = -ws[0] + ((r * 5 + shift) % ws[0]) - (ws[1] // 2 if r % 2 else 0)
        i = r * 2
        while x < N + 2:
            w = ws[i % len(ws)]
            i += 1
            fog, sh, ba, li, gl = pal(x + w / 2.0, y + h / 2.0)
            iw, ih = w - 1, h - 1
            cut = 2 if (iw >= 8 and ih >= 6) else 1 if (iw >= 4 and ih >= 3) else 0
            for ly in range(h):
                for lx in range(w):
                    xx, yy = x + lx, y + ly
                    if not (0 <= xx < N and 0 <= yy < N):
                        continue
                    if lx >= iw or ly >= ih:
                        out[(xx, yy)] = fog
                        continue
                    ex, ey = min(lx, iw - 1 - lx), min(ly, ih - 1 - ly)
                    if ex + ey < cut:
                        c = fog
                    elif ly == ih - 1 or lx == iw - 1 or (ex + ey == cut and (ly > ih // 2 or lx > iw // 2) and cut):
                        c = sh
                    elif ly == 0 or lx == 0 or (ex + ey == cut and cut):
                        c = li
                    elif cut == 2 and ly == 2 and 2 <= lx <= 3:
                        c = gl          # liten glansdager på de stora stenarna
                    else:
                        c = ba
                    out[(xx, yy)] = c
            x += w
        y += h
    return out


def build64():
    im = Image.new('RGB', (N, N), C['n2'][:3])
    p = im.load()

    def put(x, y, c):
        if 0 <= x < N and 0 <= y < N:
            p[x, y] = c[:3]

    # ---------------------------------------------------------------- himmel: tre blå band, rastrerad skarv
    for y in range(HOR):
        for x in range(N):
            if y < 4:
                c = C['n1']
            elif y == 4:
                c = C['n2'] if (x + y) % 2 == 0 else C['n1']
            elif y < 9:
                c = C['n2']
            elif y == 9:
                c = C['n3'] if (x + y) % 2 == 0 else C['n2']
            elif y < 13:
                c = C['n3']
            elif y == 13:
                c = C['f1'] if (x + y) % 2 == 0 else C['n3']
            else:
                c = C['f1']                      # dimbanken vid horisonten
            put(x, y, c)
    # dimstråk: långa, formade streck
    for (x0, x1, y, col) in ((22, 38, 11, 'f1'), (30, 44, 15, 'f2'), (16, 27, 14, 'f2'), (0, 8, 12, 'f1')):
        for x in range(x0, x1 + 1):
            put(x, y, C[col])
    # hus i silhuett uppe till höger: gavel, skorsten, två tända fönster
    for x in range(40, N):
        if x <= 51:
            top = 9 - (x - 40) if x <= 45 else 4 + (x - 46)
        else:
            top = 11 - (x - 52) if x <= 57 else 6
        top = max(3, top)
        for y in range(top, HOR):
            put(x, y, C['n0'] if y == top else C['n1'])
    for y in range(1, 6):
        for x in (48, 49):
            put(x, y, C['n1'])
        put(47, 1, C['n1']); put(50, 1, C['n1'])
    for (wx, wy) in ((44, 9), (59, 9)):
        for dy in range(4):
            for dx in range(3):
                put(wx + dx, wy + dy, C['g1'] if (dx, dy) == (0, 0) else C['g2'] if dy < 3 else C['g3'])
        put(wx + 1, wy + 1, C['t4']); put(wx + 1, wy + 2, C['t4'])  # fönsterpost

    # ---------------------------------------------------------------- kullersten utanför linsen
    def pal_out(cx, cy):
        d = math.hypot(cx - 9, (cy - 21) * 1.5)
        if d < 9:
            return (C['t5'], C['p5'], C['p4'], hx('b59f78'), hx('d4c19a'))     # lyktans ljuspöl
        if d < 15:
            return (C['n1'], hx('4a4354'), hx('6b6068'), C['p4'], C['p4'])
        if cy < 22:
            return (C['n2'], C['n3'], C['f1'], C['f2'], C['f2'])               # bortre stenar i dimman
        if cy < 30:
            return (C['n1'], C['n2'], C['n3'], C['f1'], C['f1'])
        return (C['n0'], C['n2'], C['n3'], C['f1'], C['f2'])

    for k, c in stones(HOR, [3, 4, 4, 5, 6, 7, 8, 9, 10], [5, 6, 4, 6, 5, 7], pal_out).items():
        put(k[0], k[1], c)

    # ---------------------------------------------------------------- lyktan med rastrerad glöd
    lx, ly = LANT
    for y in range(0, HOR + 2):
        for x in range(0, 24):
            d = math.hypot(x - lx, y - ly)
            if d < 6.6:
                if (x + y) % 2 == 0:
                    put(x, y, C['g3'])
            elif d < 9.6:
                if x % 2 == 0 and y % 2 == 0:
                    put(x, y, C['g3'])
            elif d < 12.2:
                if x % 4 == 0 and y % 4 == 0 or x % 4 == 2 and y % 4 == 2:
                    put(x, y, C['g4'])
    for x in range(0, lx + 1):                       # armen från väggen
        put(x, 1, C['n0'])
    for (x, y) in ((0, 2), (1, 2), (0, 3), (lx, 2)):
        put(x, y, C['n0'])
    lant = grid("""
.....#.....
....###....
...#####...
..#######..
.#########.
..#LLLGG#..
..#LYYLG#..
..#LYWYG#..
..#LYWYG#..
..#LYYLG#..
..#GLLGO#..
.#########.
...#####...
....###....
""")
    lmap = {'#': C['n0'], 'L': C['g1'], 'Y': C['g0'], 'W': C['w0'], 'G': C['g2'], 'O': C['g3']}
    for j, row in enumerate(lant):
        for i, ch in enumerate(row):
            if ch != '.':
                put(lx - 5 + i, ly - 7 + j, lmap[ch])

    # ---------------------------------------------------------------- inne i linsen: förstorade, ljusare stenar
    def pal_in(cx, cy):
        return (C['n2'], C['f1'], C['f2'], C['f3'], C['f4'])

    inside = stones(7, [10, 10, 11, 11, 12], [14, 12, 15, 13], pal_in, shift=3, grow=0.5)

    def in_lens(x, y):
        return math.hypot(x - LX, y - LY) <= LR_IN + 0.5

    for (x, y), c in inside.items():
        if in_lens(x, y):
            put(x, y, c)

    ca, sa = math.cos(TILT), math.sin(TILT)

    def rot(u, v):          # klockans egna koordinater (u höger, v ned) -> bild
        return (WX + u * ca - v * sa, WY + u * sa + v * ca)

    # klockans skugga på stenarna (ned åt höger), hel ton
    for y in range(N):
        for x in range(N):
            if in_lens(x, y) and math.hypot(x - (WX + 2.0), y - (WY + 2.6)) < WR + 0.6:
                put(x, y, C['n2'])
    # bygel
    bx, by = rot(0, -WR - 3.6)
    for y in range(N):
        for x in range(N):
            if not in_lens(x, y):
                continue
            d = math.hypot(x - bx, y - by)
            if 1.3 <= d <= 3.6:
                put(x, y, C['t5'])
            if 2.0 <= d <= 2.9:
                put(x, y, C['g1'] if (x - bx) + (y - by) < 0.5 else C['g3'])
    # krona: räfflad knopp på en kort hals
    for y in range(N):
        for x in range(N):
            if not in_lens(x, y):
                continue
            dx, dy = x - WX, y - WY
            u = dx * ca + dy * sa
            v = -dx * sa + dy * ca
            if -3.3 <= u <= 3.3 and -WR - 3.3 <= v <= -WR + 1:
                edge = abs(u) > 2.3 or v < -WR - 2.4
                put(x, y, C['t5'] if edge else (C['g0'] if u < -0.8 else C['g2'] if u < 1.0 else C['g3']))
    # boetten
    for y in range(N):
        for x in range(N):
            dx, dy = x - WX, y - WY
            d = math.hypot(dx, dy)
            if d > WR + 0.6:
                continue
            lit = -(dx + dy) / (d + 0.001) * 0.7071      # +1 uppe till vänster, -1 nere till höger
            if d > WR - 0.4:
                c = C['t5']
            elif d > WR - 2.5:
                c = C['g0'] if lit > 0.8 else C['g1'] if lit > 0.25 else C['g2'] if lit > -0.45 else C['g3']
            elif d > WR - 3.4:
                c = C['g4'] if lit > -0.3 else C['g3']    # skåran innanför boettkanten
            else:
                c = C['g0']                                # urtavlan
                if lit < -0.3 and d > WR - 4.9:
                    c = C['g1']                            # skugga i urtavlans nedre högra kant
            put(x, y, c)
    # timmarkeringar: fyra kraftiga, åtta små
    for h in range(12):
        a = TILT + 2 * math.pi * h / 12
        rr = WR - 5.2
        x = int(round(WX + rr * math.sin(a)))
        y = int(round(WY - rr * math.cos(a)))
        if h % 3 == 0:
            put(x, y, C['t4'])
            put(int(round(WX + (rr - 1.1) * math.sin(a))), int(round(WY - (rr - 1.1) * math.cos(a))), C['t4'])
        else:
            put(x, y, hx('d4c19a'))

    def hand(ang, length, col):
        a = TILT + ang
        for i in range(0, int(length * 3) + 1):
            t = i / 3.0
            put(int(round(WX + t * math.sin(a))), int(round(WY - t * math.cos(a))), col)

    hand(math.radians(-62), 3.4, C['n1'])
    hand(math.radians(58), 5.0, C['n1'])
    put(int(round(WX)), int(round(WY)), C['r1'])

    # ---------------------------------------------------------------- linsens glas: två rena reflexer
    for y in range(N):
        for x in range(N):
            dx, dy = x - LX, y - LY
            d = math.hypot(dx, dy)
            if d > LR_IN:
                continue
            ang = math.degrees(math.atan2(dy, dx))      # -135 = uppe till vänster
            if 14.8 <= d <= 16.3 and -178 <= ang <= -150:
                put(x, y, C['w0'] if d < 15.5 else C['f5'])
            if 15.0 <= d <= 16.2 and -144 <= ang <= -138:
                put(x, y, C['w0'])
            if 15.0 <= d <= 16.2 and 22 <= ang <= 60:
                put(x, y, C['b1'])

    # ---------------------------------------------------------------- handtaget
    for y in range(N):
        for x in range(N):
            dx, dy = x - LX, y - LY
            u = (dx + dy) * 0.7071       # längs handtaget
            v = (dx - dy) * 0.7071       # tvärs, + = upp åt höger
            if u < LR_OUT - 1:
                continue
            if u < LR_OUT + 5.2:         # mässingshylsa med en ring
                if abs(v) <= 3.7:
                    c = C['n1'] if abs(v) > 2.8 or u > LR_OUT + 4.4 else \
                        C['g0'] if v > 1.3 else C['g2'] if v > -1.0 else C['g3']
                    if LR_OUT + 1.8 < u < LR_OUT + 2.8 and abs(v) <= 2.8:
                        c = C['g4']
                    put(x, y, c)
            elif abs(v) <= 4.7:
                c = C['n1'] if abs(v) > 3.8 else \
                    C['t2'] if v > 2.6 else C['t1'] if v > 1.2 else C['t2'] if v > -1.2 else C['t3'] if v > -2.8 else C['t4']
                put(x, y, c)

    # ---------------------------------------------------------------- linsens ring (mässing)
    for y in range(N):
        for x in range(N):
            dx, dy = x - LX, y - LY
            d = math.hypot(dx, dy)
            if not (LR_IN - 0.9 <= d <= LR_OUT + 0.9):
                continue
            lit = -(dx + dy) / (d + 0.001) * 0.7071
            if d > LR_OUT or d < LR_IN:
                c = C['n1']
            elif d > LR_OUT - 1.15:     # ytterkant
                c = C['g0'] if lit > 0.82 else C['g1'] if lit > 0.3 else C['g2'] if lit > -0.45 else C['g3']
            elif d > LR_IN + 1.1:       # mitten
                c = C['g1'] if lit > 0.9 else C['g2'] if lit > -0.1 else C['g3']
            else:                       # innerkant: skugga uppe till vänster, ljus nere till höger
                c = C['g4'] if lit > 0.2 else C['g3'] if lit > -0.7 else C['g1']
            put(x, y, c)

    # ---------------------------------------------------------------- glimten på boettens kant
    gx, gy = int(round(WX - 8)), int(round(WY - 8))
    for (dx, dy, c) in ((4, 0, 'g1'), (-4, 0, 'g1'), (0, 4, 'g1'), (0, -4, 'g1'),
                        (3, 0, 'g0'), (-3, 0, 'g0'), (0, 3, 'g0'), (0, -3, 'g0'),
                        (2, 0, 'w0'), (-2, 0, 'w0'), (0, 2, 'w0'), (0, -2, 'w0'),
                        (1, 1, 'g0'), (-1, 1, 'g0'), (1, -1, 'g0'), (-1, -1, 'g0'),
                        (0, 0, 'w0'), (1, 0, 'w0'), (-1, 0, 'w0'), (0, 1, 'w0'), (0, -1, 'w0')):
        put(gx + dx, gy + dy, C[c])
    sx, sy = int(WX + 8), int(WY + 6)
    for (dx, dy) in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2)):
        put(sx + dx, sy + dy, C['w0'] if abs(dx) + abs(dy) < 2 else C['g0'])
    return im


def build():
    im = build64()
    im.save(os.path.join(ICON, 'appicon-64.png'))
    big = im.resize((1024, 1024), Image.NEAREST).convert('RGB')
    big.save(os.path.join(ICON, 'appicon-1024.png'))
    return im, big


def rounded_paste(dst, src, ox, oy, r_frac=0.2237):
    """Klistrar in ikonen som iOS visar den, med rundade hörn (bara för förhandsbilden)."""
    w = src.width
    r = w * r_frac
    sp = src.load()
    for y in range(w):
        for x in range(w):
            dx = max(r - x - 0.5, x + 0.5 - (w - r), 0)
            dy = max(r - y - 0.5, y + 0.5 - (w - r), 0)
            if dx * dx + dy * dy <= r * r:
                dst.putpixel((ox + x, oy + y), sp[x, y])


if __name__ == '__main__':
    im, big = build()
    save(im.resize((640, 640), Image.NEAREST), PREVIEW, 'c2_appicon_x10.png')
    # som i App Store: 120 och 60 px, rundade hörn, på ljus och mörk botten
    strip = Image.new('RGB', (120 + 60 + 120 + 60 + 100, 150), (242, 242, 247))
    for x in range(strip.width // 2, strip.width):
        for y in range(strip.height):
            strip.putpixel((x, y), (28, 28, 30))
    s120 = big.resize((120, 120), Image.LANCZOS)
    s60 = big.resize((60, 60), Image.LANCZOS)
    for ox in (15, strip.width // 2 + 15):
        rounded_paste(strip, s120, ox, 15)
        rounded_paste(strip, s60, ox + 140, 15)
    save(strip.resize((strip.width * 2, strip.height * 2), Image.NEAREST), PREVIEW, 'c2_appicon_small.png')
    s60.save(os.path.join(PREVIEW, 'c2_appicon_60.png'))
    s120.save(os.path.join(PREVIEW, 'c2_appicon_120.png'))
    print('appikon klar', big.size, big.mode)
