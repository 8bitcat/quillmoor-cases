# -*- coding: utf-8 -*-
"""Rangmärken 32×32 -> assets/ui/rank_1..4.png och lacksigill 32×32 (seal, seal_gold)."""
import math
from PIL import Image, ImageDraw
from px import *
from icons import ICONS

S = 32


def mask_of(fn):
    im = Image.new('L', (S, S), 0)
    fn(ImageDraw.Draw(im))
    p = im.load()
    return {(x, y) for y in range(S) for x in range(S) if p[x, y]}


def disc(cx, cy, r):
    return {(x, y) for y in range(S) for x in range(S) if (x - cx) ** 2 + (y - cy) ** 2 <= r * r}


def T(*cols):
    return tuple(hx(c) for c in cols)


def paint(im, colours):
    p = im.load()
    for (x, y), c in colours.items():
        if 0 <= x < S and 0 <= y < S:
            p[x, y] = c


def stamp(im, rows, ox, oy, shadow=None, extra=None):
    """Lägger ett emblem (teckenkarta) med valfri skugga ett steg ned åt höger."""
    sp = sprite(rows, extra)
    if shadow:
        p = im.load()
        s = sp.load()
        for y in range(sp.height):
            for x in range(sp.width):
                if s[x, y][3] and 0 <= ox + x + 1 < S and 0 <= oy + y + 1 < S:
                    p[ox + x + 1, oy + y + 1] = shadow
    im.paste(sp, (ox, oy), sp)


def swap(rows, table):
    return ''.join(table.get(c, c) for c in rows)


QUILL = ICONS['quill']

# ---------------------------------------------------------------- 1: Lärling, tenn
def rank1():
    im = Image.new('RGBA', (S, S), CLEAR)
    tin = T('d8dedb', '8a9ba6', '64798a')
    field = T('8a9ba6', '64798a', '4b5d67')
    outer = disc(15.5, 16.5, 12.6)
    inner = disc(15.5, 16.5, 9.7)
    loop = disc(15.5, 3.6, 2.6) - disc(15.5, 3.6, 0.9)
    paint(im, bevel(loop, tin, S, S))
    paint(im, bevel(outer, tin, S, S))
    paint(im, bevel(inner, field, S, S, inverted=True))
    # två nitar i kanten
    for x, y in ((5, 16), (26, 16)):
        im.putpixel((x, y), hx('d8dedb'))
        im.putpixel((x, y + 1), hx('4b5d67'))
    stamp(im, swap(QUILL, {'p': 's', 'U': 'K', 'g': 'm'}), 9, 10, shadow=hx('4b5d67'))
    return outline(im)


# ---------------------------------------------------------------- 2: Spanare, brons
LUPP_EYE = """
....YYYYY......
..YYLLLLLY.....
.YL%%%%%%LG....
.L%%WWWW%%G....
YL%WWC&WW%LG...
YL%WWCCWW%LG...
YL%%WWWW%%GO...
.L%%%%%%%%G....
.GL%%%%%%GOO...
..GGGGGGGOLGO..
....OOOOO.OLGO.
...........OLGO
............OGO
.............O.
"""


def shield():
    return mask_of(lambda d: d.polygon([(3, 3), (9, 3), (12, 1), (19, 1), (22, 3), (28, 3), (28, 15),
                                        (26, 21), (22, 26), (16, 30), (15, 30), (9, 26), (5, 21), (3, 15)],
                                       fill=255))


def shrink(mask, n=1):
    for _ in range(n):
        mask = {(x, y) for (x, y) in mask
                if all((x + dx, y + dy) in mask for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
    return mask


def rank2():
    im = Image.new('RGBA', (S, S), CLEAR)
    bronze = T('f4cfa8', 'c9925a', '8f5a16')
    field = T('a36b3f', '7a4a2c', '55301f')
    outer = shield()
    inner = shrink(outer, 3)
    paint(im, bevel(outer, bronze, S, S))
    # dubbel kant: en mörk skåra mitt i ramen
    groove = shrink(outer, 1) - shrink(outer, 2)
    paint(im, {k: hx('a36b3f') for k in groove})
    paint(im, bevel(inner, field, S, S, inverted=True))
    stamp(im, LUPP_EYE, 9, 8, shadow=hx('3a2018'))
    return outline(im)


# ---------------------------------------------------------------- 3: Kommissarie, silver
LANTERN = """
....Y....
...YLO...
..YLGGO..
.YLGGGGO.
.BYYWYLB.
.BYWWYLB.
..BWWYB..
..BYWLB..
..YLGGO..
...OOO...
"""

QUILL_S = """
......ppp.
....pppppp
...ppppUpp
..ppppUppp
..pppUppp.
.pppUppp..
.ppUpp....
..Up......
.g........
g.........
"""


def star8(cx, cy, r1, r2, n=8, rot=0.0):
    pts = []
    for i in range(n * 2):
        a = rot + math.pi * i / n
        r = r1 if i % 2 == 0 else r2
        pts.append((cx + r * math.sin(a), cy - r * math.cos(a)))
    return mask_of(lambda d: d.polygon(pts, fill=255))


def rank3():
    im = Image.new('RGBA', (S, S), CLEAR)
    silver = T('fbf7ee', 'b4c0c4', '8a9ba6')
    star = star8(15.5, 15.5, 15.2, 10.6)
    paint(im, bevel(star, silver, S, S))
    # kulor på uddarna
    for i in range(8):
        a = math.pi * i / 4
        x = int(round(15.5 + 13.4 * math.sin(a) - 0.5))
        y = int(round(15.5 - 13.4 * math.cos(a) - 0.5))
        im.putpixel((x, y), hx('fbf7ee'))
    ring = disc(15.5, 15.5, 10.2)
    paint(im, bevel(ring, T('fbf7ee', 'd8dedb', '8a9ba6'), S, S))
    gold = disc(15.5, 15.5, 8.8)
    paint(im, bevel(gold, T('ffd98a', 'f2b134', 'c9861f'), S, S))
    enamel = disc(15.5, 15.5, 7.6)
    paint(im, bevel(enamel, T('5a8fc7', '3a5f9e', '27407a'), S, S, inverted=True))
    stamp(im, LANTERN, 11, 10, shadow=hx('27407a'))
    return outline(im)


# ---------------------------------------------------------------- 4: Mästerdetektiv, guld
def leaf(cx, cy, ang, ln=2.6, wd=1.25):
    ca, sa = math.cos(ang), math.sin(ang)
    out = set()
    for y in range(S):
        for x in range(S):
            dx, dy = x - cx, y - cy
            u = dx * ca + dy * sa
            v = -dx * sa + dy * ca
            if (u / ln) ** 2 + (v / wd) ** 2 <= 1.0:
                out.add((x, y))
    return out


def almond(cx, cy, ang, ln, wd):
    ca, sa = math.cos(ang), math.sin(ang)
    out = set()
    for y in range(S):
        for x in range(S):
            dx, dy = x - cx, y - cy
            u = dx * ca + dy * sa
            v = -dx * sa + dy * ca
            if abs(u) <= ln and abs(v) <= wd * (1 - (u / ln) ** 2) + 0.35:
                out.add((x, y))
    return out


def grow(mask):
    return {(x + dx, y + dy) for (x, y) in mask for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))}


def rank4():
    im = Image.new('RGBA', (S, S), CLEAR)
    gold = T('fff3c4', 'f2b134', 'c9861f')
    cx, cy = 15.5, 15.5
    # lagerkransen: mandelformade blad på en mörk guldbotten, sju per sida, öppen upptill
    back = disc(cx, cy, 14.0) - disc(cx, cy, 8.0)
    back = {(x, y) for (x, y) in back if not (abs(x - cx) < 2.6 and y < cy)}
    paint(im, {k: hx('8f5a16') for k in back})
    for i, deg in enumerate((168, 146, 122, 98, 74, 50, 27)):
        for side in (-1, 1):
            a = math.radians(deg)
            x = cx + side * 11.5 * math.sin(a)
            y = cy - 11.5 * math.cos(a)
            tang = math.atan2(-math.sin(a), side * math.cos(a))
            lf = almond(x, y, tang - side * 0.5, 3.1, 1.9)
            paint(im, {k: hx('8f5a16') for k in grow(lf)})
            paint(im, bevel(lf, gold, S, S))
    stamp(im, """
.ERRV.
ERRRRV
.RV.RV
""", 13, 28)
    # medaljen
    paint(im, bevel(disc(cx, cy, 9.2), gold, S, S))
    paint(im, {k: hx('c9861f') for k in disc(cx, cy, 8.0) - disc(cx, cy, 7.1)})
    paint(im, bevel(disc(cx, cy, 7.1), T('b8433a', '7d2a35', '5a1f2b'), S, S, inverted=True))
    stamp(im, swap(QUILL_S, {'U': 'S'}), 11, 11, shadow=hx('5a1f2b'))
    # stjärna överst
    stamp(im, """
.YG.
YLGO
.GO.
""", 14, 0)
    return outline(im)


# ---------------------------------------------------------------- lacksigill
def seal(gold=False):
    if gold:
        hi, li, ba, sh, dp = T('fff3c4', 'ffd98a', 'f2b134', 'c9861f', '8f5a16')
        fld = hx('dc9c26')
    else:
        hi, li, ba, sh, dp = T('f29b8a', 'e06a4f', 'b8433a', '7d2a35', '5a1f2b')
        fld = hx('9b3537')
    cx = cy = 15.5

    def rad(a):
        return 13.0 + 0.5 * math.sin(7 * a + 0.6) + 0.35 * math.sin(11 * a + 2.1) + 0.3 * math.sin(4 * a + 4.0)

    blob = {(x, y) for y in range(S) for x in range(S)
            if math.hypot(x - cx, y - cy) <= rad(math.atan2(y - cy, x - cx))}
    im = Image.new('RGBA', (S, S), CLEAR)
    paint(im, bevel(blob, (li, ba, sh), S, S))
    # tjockare skugga nedtill till höger, så att lacket får höjd
    inner1 = shrink(blob, 1)
    for (x, y) in inner1:
        if ((x + 1, y) not in inner1 or (x, y + 1) not in inner1) and (x - cx) + (y - cy) > 4:
            im.putpixel((x, y), sh)
    # blank rand uppe till vänster
    for (x, y) in inner1:
        if ((x - 1, y) not in inner1 or (x, y - 1) not in inner1) and (x - cx) + (y - cy) < -12:
            im.putpixel((x, y), hi)
    press = disc(cx, cy, 9.3)
    paint(im, bevel(press, (li, fld, sh), S, S, inverted=True))
    q = swap(QUILL, {'p': '1', 'U': '2', 'g': '1'})
    stamp(im, q, 9, 9, shadow=sh, extra={'1': li, '2': sh})
    # ljusa toppar på pennans övre vänstra kant
    sp = sprite(q, {'1': li, '2': sh})
    s = sp.load()
    for y in range(sp.height):
        for x in range(sp.width):
            if s[x, y][3] and s[x, y] == li:
                up = y == 0 or not s[x, y - 1][3]
                lf = x == 0 or not s[x - 1, y][3]
                if up and lf:
                    im.putpixel((9 + x, 9 + y), hi)
    return outline(im, col=hx('3a2018') if gold else hx('2b1420'))


def build():
    out = {}
    for n, fn in enumerate((rank1, rank2, rank3, rank4), 1):
        im = fn()
        save(im, UI, 'rank_%d.png' % n)
        out['rank_%d' % n] = im
    for name, g in (('seal', False), ('seal_gold', True)):
        im = seal(g)
        save(im, UI, name + '.png')
        out[name] = im
    return out


if __name__ == '__main__':
    ims = build()
    save(sheet(list(ims.values()), scale=8, cols=6), PREVIEW, 'c2_ranks_seals.png')
    save(sheet(list(ims.values()), scale=2, cols=6, gap=4), PREVIEW, 'c2_ranks_seals_small.png')
    print('rang + sigill klart')
