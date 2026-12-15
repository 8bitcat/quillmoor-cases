# -*- coding: utf-8 -*-
"""C3: Marknadsfesten. bunting.png (96x12, somlos i x-led) och event_stamp.png (32x32, talt med stjarna)."""
import math
from PIL import Image
from common import px

hx = px.hx
OUT = px.OUT

# ------------------------------------------------------------------ vimpelrad
BW, BH = 96, 12
FLAGW = 8                      # 7 px vimpel + 1 px mellanrum
TONES = [                      # (ljus, bas, skugga, prick)
    (hx('fff3c4'), hx('f2b134'), hx('c9861f'), hx('8f5a16')),   # guld
    (hx('e06a4f'), hx('b8433a'), hx('7d2a35'), hx('ffd98a')),   # rott
    (hx('8fe0c8'), hx('3fa796'), hx('2a7a72'), hx('fff3c4')),   # teal
]
STRING = hx('e9dcc0'); STRING_D = hx('b59f78')
SAG = [1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 1, 1, 1]   # snorets y, period 24
HALF = [3, 3, 2, 2, 1, 1, 0]   # vimpelns halva bredd rad for rad (7,7,5,5,3,3,1)


def bunting():
    im = Image.new('RGBA', (BW, BH), px.CLEAR)
    p = im.load()
    for i in range(BW // FLAGW):
        li, ba, sh, dot = TONES[i % 3]
        x0 = i * FLAGW
        cx = x0 + 3
        top = SAG[cx % 24] + 1
        for r, hw in enumerate(HALF):
            for x in range(cx - hw, cx + hw + 1):
                y = top + r
                c = ba
                if x == cx - hw:
                    c = li
                elif x == cx + hw and hw > 0:
                    c = sh
                p[x, y] = c
        # vimpeln foljer snoret: fyll upp till snoret dar det hanger hogre an vimpelns overkant
        for x in range(x0, x0 + 7):
            for y in range(SAG[x % 24] + 1, top):
                p[x, y] = li if x == x0 else sh if x == x0 + 6 else ba
        # en liten prick (nit) mitt pa
        p[cx, top + 2] = dot
        # skuggrad nederst pa bredaste delen
        for x in range(cx - 1, cx + 3):
            if p[x, top + 1][3] and x < cx + 3:
                pass
    for x in range(BW):
        y = SAG[x % 24]
        p[x, y] = STRING if (x % 24) not in (0, 23) else STRING_D     # knuten i fastet ar morkare
    # kontur som gar runt i x-led
    src = im.copy().load()
    for y in range(BH):
        for x in range(BW):
            if src[x, y][3]:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                xx, yy = (x + dx) % BW, y + dy
                if 0 <= yy < BH and src[xx, yy][3]:
                    p[x, y] = OUT
                    break
    return im


# ------------------------------------------------------------------ festmarke
TENT = """
.......P.......
......EPR......
.....EPPPR.....
....ERPPPRR....
...PERPPPRRS...
..PPERPPPRRSS..
.EPPERPPPRRSSR.
ERPPERPPPRRSSRV
VVSSVVSQSVVQQVV
.PPPPDDDDDSSSQ.
.PPPPDDGDDSSSQ.
.PPPPDLGODSSQQ.
.PPPSDDDDDSSQQ.
"""

STAR = """
...Y...
...YL..
YYYLLGG
.YLLGG.
..LLG..
.YL.GO.
.Y...O.
"""


def stamp():
    S = 32
    c = 15.5
    outer, inner = set(), set()
    for y in range(S):
        for x in range(S):
            dx, dy = x - c, y - c
            d = math.hypot(dx, dy)
            a = math.atan2(dy, dx)
            if d <= 13.4 + 1.1 * math.cos(12 * a):
                outer.add((x, y))
            if d <= 11.2:
                inner.add((x, y))
    rim = outer - inner
    im = Image.new('RGBA', (S, S), px.CLEAR)
    p = im.load()
    gold = (hx('fff3c4'), hx('f2b134'), hx('c9861f'))
    for (x, y), col in px.bevel(rim, gold, S, S).items():
        p[x, y] = col
    # en tunn mork guldring innanfor kanten haller ihop market
    for (x, y) in rim:
        if math.hypot(x - c, y - c) <= 12.2:
            p[x, y] = hx('8f5a16')
    # natthimmel i teal: ljusare nedtill dar marknadens ljus lyser
    for (x, y) in inner:
        d = math.hypot(x - c, y - c)
        col = hx('1d524f')
        if y >= 21:
            col = hx('2a7a72')
        elif y >= 18 and px.dither(x, y, 0.5):
            col = hx('2a7a72')
        p[x, y] = col
    # marken under taltet
    for (x, y) in inner:
        if y >= 24:
            p[x, y] = hx('8c7654') if y == 24 else hx('5e4c38')
    # smastjarnor pa himlen, placerade for hand
    for (x, y) in ((8, 11), (23, 10), (10, 16), (22, 15), (12, 7), (20, 6)):
        p[x, y] = hx('ffd98a')
    for (x, y) in ((7, 14), (25, 13)):
        p[x, y] = hx('8fe0c8')
    tent = px.outline(px.sprite(TENT), col=hx('12111f'))
    tx, ty = (S - tent.width) // 2, 11
    # sprite har ingen marginal: lagg konturen pa en storre duk
    big = Image.new('RGBA', (tent.width + 2, tent.height + 2), px.CLEAR)
    big.paste(px.sprite(TENT), (1, 1))
    big = px.outline(big, col=hx('12111f'))
    im.paste(big, (tx - 1, ty - 1), big)
    star = Image.new('RGBA', (9, 9), px.CLEAR)
    star.paste(px.sprite(STAR), (1, 1))
    star = px.outline(star, col=hx('12111f'))
    im.paste(star, (S // 2 - 5, 3), star)
    return px.outline(im)


def build():
    b = bunting(); s = stamp()
    px.save(b, px.UI, 'bunting.png')
    px.save(s, px.UI, 'event_stamp.png')
    return b, s
