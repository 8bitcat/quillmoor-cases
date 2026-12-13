# -*- coding: utf-8 -*-
"""Guldglimten (4 rutor à 9×9) och de sömlösa texturerna 32×32 (cork, parchment, wood, night)."""
import math
from PIL import Image
from px import *

GLINT = ["""
.........
.........
.........
....L....
...LWL...
....L....
.........
.........
.........
""", """
.........
....L....
....Y....
...LYL...
.LYYWYYL.
...LYL...
....Y....
....L....
.........
""", """
....L....
....Y....
....Y....
...LWL...
LYYWWWYYL
...LWL...
....Y....
....Y....
....L....
""", """
....G....
.........
..L...L..
...L.L...
G...Y...G
...L.L...
..L...L..
.........
....G....
"""]


def glint():
    im = Image.new('RGBA', (36, 9), CLEAR)
    for i, rows in enumerate(GLINT):
        sp = sprite(rows)
        im.paste(sp, (i * 9, 0), sp)
    return im


T = 32


def put(im, x, y, c):
    im.putpixel((x % T, y % T), c)


# Formade fläckar (dx, dy). Placeras i ett bestämt mönster, aldrig slumpat.
SHAPES = [
    [(0, 0)],
    [(0, 0), (1, 0)],
    [(0, 0), (0, 1)],
    [(0, 0), (1, 0), (1, 1)],
    [(0, 0), (1, 1)],
    [(0, 0), (1, 0), (2, 0)],
    [(1, 0), (0, 1), (1, 1)],
    [(0, 0), (1, 0), (0, 1), (1, 1)],
]


def cork():
    """Kork: varm brun botten med korn i tre toner. Kornen ligger på ett snett gitter
    (steg 13 och 21 i en 32-ruta), så att de sprids jämnt och går runt kanterna."""
    base, dark, deep, lite = hx('c9925a'), hx('a36b3f'), hx('7a4a2c'), hx('dba77c')
    im = Image.new('RGBA', (T, T), base)
    # 8×8 celler à 4 px; varje korn förskjuts inom sin cell enligt en fast tabell
    for cy in range(8):
        for cx in range(8):
            i = cy * 8 + cx
            ox = (cx * 3 + cy * 2 + (cx * cy) % 3) % 4
            oy = (cx + cy * 3 + (cx ^ cy)) % 4
            kind = (cx * 2 + cy * 5 + cx * cy) % 8
            sh = SHAPES[(cx * 5 + cy * 3 + (cx * cy) % 5) % len(SHAPES)]
            col = dark if kind in (0, 1, 3, 4, 6) else lite if kind in (2, 5) else deep
            if col == deep:
                sh = SHAPES[i % 3]
            x, y = cx * 4 + ox, cy * 4 + oy
            for dx, dy in sh:
                put(im, x + dx, y + dy, col)
            if col == deep:
                put(im, x - 1, y - 1, lite)
    return im


def parchment():
    """Pergament: ljus botten, korta fibrer i två toner och ett par svaga veck."""
    base, dark, lite, dk2 = hx('e9dcc0'), hx('dfd0b0'), hx('f1e7d0'), hx('d4c19a')
    im = Image.new('RGBA', (T, T), base)
    for i in range(40):
        x = (i * 19 + (i // 6) * 5) % T
        y = (i * 11 + (i // 4) * 7) % T
        ln = 2 + (i * 5) % 4
        col = dark if i % 3 else lite
        for k in range(ln):
            put(im, x + k, y + (1 if (k == ln - 1 and i % 4 == 0) else 0), col)
    # några få mörkare fibrer
    for i in range(6):
        x = (i * 23 + 4) % T
        y = (i * 9 + 13) % T
        put(im, x, y, dk2)
        put(im, x + 1, y, dk2)
    return im


def wood():
    """Mörk träpanel: två stående brädor (14 + 18 px) med skåra, ådring som går runt i höjdled
    och en kvist på den breda brädan."""
    body, lite, dark, groove, hi = hx('55301f'), hx('7a4a2c'), hx('3a2018'), hx('1b1a2e'), hx('a36b3f')
    im = Image.new('RGBA', (T, T), body)
    boards = [(0, 14), (14, 18)]
    kx, ky = 23, 11  # kvisten
    for bx, bw in boards:
        for y in range(T):
            put(im, bx, y, groove)
            put(im, bx + 1, y, lite)
            put(im, bx + bw - 1, y, dark)
        # ådring: lodräta linjer som svänger mjukt och är periodiska i y
        lines = [(4, 1, 0.0, dark), (8, 1, 1.7, lite), (11, 1, 3.1, dark)] if bw == 14 else \
                [(4, 1, 0.6, dark), (7, 2, 2.2, dark), (12, 2, 4.0, lite), (15, 1, 5.1, dark)]
        for (lx, amp, ph, col) in lines:
            for y in range(T):
                x = bx + lx + int(round(amp * math.sin(2 * math.pi * y / T + ph)))
                # ådringen böjer undan för kvisten
                if bw == 18:
                    dy = y - ky
                    if abs(dy) < 7:
                        push = (7 - abs(dy)) * 0.45
                        if x < kx and kx - x < 6:
                            x = int(round(x - push * (1 - (kx - x) / 6.0)))
                        elif x >= kx and x - kx < 6:
                            x = int(round(x + push * (1 - (x - kx) / 6.0)))
                x = max(bx + 2, min(bx + bw - 2, x))
                # ådringen är bruten på bestämda ställen, inte heldragen
                if (y + lx * 3) % 16 in (0, 1, 9):
                    continue
                put(im, x, y, col)
    # kvist: mörk kärna med ring
    for (dx, dy, c) in ((0, 0, groove), (1, 0, groove), (0, 1, groove), (1, 1, dark),
                        (-1, 0, dark), (-1, 1, dark), (2, 0, dark), (2, 1, dark),
                        (0, -1, dark), (1, -1, dark), (0, 2, dark), (1, 2, dark),
                        (-1, -1, lite), (0, -2, lite), (1, -2, lite), (2, -1, lite)):
        put(im, kx + dx, ky + dy, c)
    # två spikhuvuden upptill på varje bräda (ljus prick med skugga)
    for bx, bw in boards:
        put(im, bx + bw // 2, 28, hi)
        put(im, bx + bw // 2, 29, dark)
    return im


def night():
    """Nattblå tapet: rutnät av romber (16 px) med en liten fyruddig stjärna i varje mitt
    och en prick i varje korsning. Lågmäld, så att text och knappar syns ovanpå."""
    base, line, star, dark = hx('262544'), hx('2e2f55'), hx('343a5e'), hx('1f1e38')
    im = Image.new('RGBA', (T, T), base)
    for y in range(T):
        for x in range(T):
            a = (x + y) % 16
            b = (x - y) % 16
            if a == 0 or b == 0:
                im.putpixel((x, y), line)
            # skugglinje under varje rombkant ger en präglad känsla
            elif (x + y - 1) % 16 == 0 or (x - y + 1) % 16 == 0:
                im.putpixel((x, y), dark)
    for cx, cy in ((8, 0), (24, 0), (0, 8), (16, 8), (8, 16), (24, 16), (0, 24), (16, 24)):
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (0, -2), (0, 2), (2, 0), (-2, 0)):
            put(im, cx + dx, cy + dy, star)
        put(im, cx, cy, hx('4b5d67'))
    for cx, cy in ((0, 0), (16, 0), (8, 8), (24, 8), (0, 16), (16, 16), (8, 24), (24, 24)):
        put(im, cx, cy, star)
    return im


def tiled(im, n=3):
    out = Image.new('RGBA', (im.width * n, im.height * n))
    for j in range(n):
        for i in range(n):
            out.paste(im, (i * im.width, j * im.height))
    return out


def build():
    out = {'glint': glint(), 'cork': cork(), 'parchment': parchment(), 'wood': wood(), 'night': night()}
    for k, im in out.items():
        save(im, UI, k + '.png')
    return out


if __name__ == '__main__':
    ims = build()
    save(sheet([ims['glint']], scale=12, cols=1), PREVIEW, 'c2_glint.png')
    tiles = [tiled(ims[k]) for k in ('cork', 'parchment', 'wood', 'night')]
    save(sheet(tiles, scale=4, cols=2, gap=4), PREVIEW, 'c2_textures_3x3.png')
    print('fx klart')
