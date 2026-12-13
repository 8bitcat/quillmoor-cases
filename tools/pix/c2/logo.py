# -*- coding: utf-8 -*-
"""Loggan «QUILLMOOR CASES» 200×56 -> assets/ui/logo.png.
Egna bokstäver: stora versaler byggda av stam, hårstreck och klackserif (22 px höga),
små versaler för CASES (13 px) ritade som teckenkartor. Guld med ljusa toppar och mörk kontur,
en fjäderpenna som ligger under och stryker under med ett bläckstreck."""
import math
from PIL import Image
from px import *

W, H = 200, 56
GOLD = [hx(c) for c in ('fff3c4', 'ffd98a', 'f2b134', 'c9861f', '8f5a16')]
DARK = hx('1b1a2e')
SHADOW = hx('12111f')


# ------------------------------------------------------------------ stora bokstäver (22 höga)
def box(x0, y0, x1, y1):
    return {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}


def ell(cx, cy, rx, ry, p=2.0, ymin=-99, ymax=99):
    out = set()
    for y in range(-4, 30):
        if y < ymin or y > ymax:
            continue
        for x in range(-4, 34):
            if abs((x - cx) / rx) ** p + abs((y - cy) / ry) ** p <= 1.0:
                out.add((x, y))
    return out


def slant(y0, y1, xa, xb, width):
    """Snett streck: vänsterkanten går från xa (vid y0) till xb (vid y1)."""
    out = set()
    for y in range(y0, y1 + 1):
        t = (y - y0) / float(max(1, y1 - y0))
        xl = xa + (xb - xa) * t
        for x in range(int(round(xl)), int(round(xl + width))):
            out.add((x, y))
    return out


def g_O():
    return ell(9.5, 10.5, 10.2, 11.3, 2.3) - ell(9.5, 10.5, 4.4, 8.3, 2.3), 20


def g_Q():
    m, w = g_O()
    tail = slant(14, 24, 8, 18, 4.2)
    tail = {(x, y) for (x, y) in tail if not (y < 17 and (x, y) not in m and x < 12)}
    # svansen börjar inne i ringen och sveper ut nedåt höger med en liten krok
    tail |= {(22, 23), (23, 23), (22, 24), (23, 24), (24, 22), (24, 23), (25, 22)}
    return m | tail, 22


def g_U():
    outer = box(2, 0, 16, 12) | ell(9.0, 12.0, 7.6, 9.6, 2.2, ymin=12)
    inner = box(7, 0, 13, 12) | ell(10.0, 12.0, 3.6, 6.6, 2.2, ymin=12)
    return (outer - inner) | box(0, 0, 8, 1) | box(12, 0, 18, 1), 19


def g_I():
    return box(2, 0, 6, 21) | box(0, 0, 8, 1) | box(0, 20, 8, 21), 9


def g_L():
    m = box(2, 0, 6, 21) | box(0, 0, 8, 1) | box(0, 19, 14, 21)
    m |= box(14, 13, 14, 21) | box(13, 14, 13, 21) | box(12, 16, 12, 21) | box(11, 18, 11, 21)
    return m, 15


def g_M():
    m = box(3, 0, 5, 21) | box(17, 0, 21, 21)
    m |= box(0, 0, 5, 1) | box(0, 20, 8, 21) | box(14, 20, 24, 21) | box(19, 0, 24, 1)
    m |= slant(0, 17, 3, 9.6, 6)
    m |= slant(0, 15, 17, 12, 3)
    m |= {(11, 18), (12, 18), (13, 18), (14, 18), (12, 19), (13, 19)}
    return m, 25


def g_R():
    bowl = box(2, 0, 10, 11) | ell(10.0, 5.5, 7.6, 6.1, 2.2)
    hole = box(7, 3, 10, 8) | ell(10.0, 5.5, 3.3, 3.0, 2.2)
    m = (bowl - hole) | box(2, 0, 6, 21) | box(0, 0, 6, 1) | box(0, 20, 8, 21)
    m |= slant(11, 21, 8, 14.5, 5.4)
    m |= box(15, 20, 21, 21) | {(21, 19), (20, 19)}
    return m, 22


BIG = {'Q': g_Q, 'U': g_U, 'I': g_I, 'L': g_L, 'M': g_M, 'O': g_O, 'R': g_R}

# ------------------------------------------------------------------ små bokstäver (13 höga)
SMALL = {
    'C': """
...XXXXXX.
.XXXXXXXXX
.XXX...XXX
XXX.....XX
XXX.......
XXX.......
XXX.......
XXX.......
XXX.......
XXX.....XX
.XXX...XXX
.XXXXXXXXX
...XXXXXX.
""",
    'A': """
....XXXX....
....XXXX....
...XXXXXX...
...XX.XXX...
...XX.XXX...
..XX...XXX..
..XX...XXX..
..XXXXXXXX..
.XXXXXXXXXX.
.XX.....XXX.
.XX.....XXX.
XXXX...XXXXX
XXXX...XXXXX
""",
    'S': """
..XXXXXX..
.XXXXXXXXX
XXX....XXX
XXX.....XX
XXXX......
.XXXXXX...
..XXXXXXX.
....XXXXXX
......XXXX
XX.....XXX
XXX....XXX
XXXXXXXXX.
..XXXXXX..
""",
    'E': """
XXXXXXXXXX
XXXXXXXXXX
.XXX....XX
.XXX.....X
.XXX..X...
.XXXXXX...
.XXXXXX...
.XXX..X...
.XXX......
.XXX.....X
.XXX....XX
XXXXXXXXXX
XXXXXXXXXX
""",
}


def small(ch):
    g = grid(SMALL[ch])
    return {(x, y) for y, r in enumerate(g) for x, c in enumerate(r) if c == 'X'}, len(g[0])


# ------------------------------------------------------------------ guldet
def gild(im, mask, y0, height):
    """Fyller en bokstavsmask med guld: fyra band uppifrån och ned med rastrerad övergång,
    ljus topp, mörk underkant, ljusare vänsterkant och mörkare högerkant."""
    p = im.load()
    b1, b2, b3 = y0 + height * 0.36, y0 + height * 0.62, y0 + height * 0.84
    for (x, y) in mask:
        if y < b1:
            t = 1
        elif y < b2:
            t = 2 if (y - b1 >= 1 or (x + y) % 2 == 0) else 1
        elif y < b3:
            t = 2 if (y - b2 < 1 and (x + y) % 2 == 0) else (3 if y - b2 >= 1 or True else 2)
            t = 2 if (y - b2 < 1 and (x + y) % 2 == 0) else 3 if y - b2 >= 3 else 2
        else:
            t = 3
        up = (x, y - 1) not in mask
        dn = (x, y + 1) not in mask
        lf = (x - 1, y) not in mask
        rt = (x + 1, y) not in mask
        if up:
            t = 0
        elif dn:
            t = 4
        elif lf:
            t = max(0, t - 1)
        elif rt:
            t = min(4, t + 1)
        if 0 <= x < W and 0 <= y < H:
            p[x, y] = GOLD[t]


def text_masks():
    """Ger [(mask i bildkoordinater, y0, höjd)] för båda raderna."""
    out = []
    word, gap = 'QUILLMOOR', 2
    glyphs = [BIG[c]() for c in word]
    total = sum(w for _, w in glyphs) + gap * (len(word) - 1)
    x = (W - total) // 2 + 1
    y = 2
    for m, w in glyphs:
        out.append(({(px_ + x, py_ + y) for (px_, py_) in m}, y, 22))
        x += w + gap
    word, gap = 'CASES', 5
    glyphs = [small(c) for c in word]
    total = sum(w for _, w in glyphs) + gap * (len(word) - 1)
    x = (W - total) // 2
    y = 28
    span = (x, x + total)
    for m, w in glyphs:
        out.append(({(px_ + x, py_ + y) for (px_, py_) in m}, y, 13))
        x += w + gap
    return out, span


# ------------------------------------------------------------------ fjäderpennan
def quill(im):
    """Fjäderpennan: spetsen nere till vänster, skaftet i en mjuk båge under CASES
    och fanet som breder ut sig till höger om ordet."""
    p = im.load()
    x0, x1 = 62, 197
    cream = [hx(c) for c in ('fbf7ee', 'e9dcc0', 'd4c19a')]
    cool = [hx(c) for c in ('e6e0d4', 'b4c0c4', '8a9ba6')]
    V0 = 0.40  # här börjar fanet

    def shaft_y(x):
        t = max(0.0, (x - x0) / float(x1 - x0))
        return 52.0 - 22.5 * t ** 2.2

    for x in range(x0, x1 + 1):
        t = (x - x0) / float(x1 - x0)
        sy = int(round(shaft_y(x)))
        if t < V0:
            continue
        s_ = (t - V0) / (1 - V0)
        env = min(1.0, (s_ / 0.38) ** 0.75) * (1 - s_ ** 5)
        up = 7.6 * env
        lo = 3.6 * min(1.0, (s_ / 0.3) ** 0.8) * (1 - s_ ** 3)
        # hack i överkanten, där strålarna har släppt
        for (hc, hw, hd) in ((0.42, 0.05, 3.4), (0.66, 0.045, 3.0), (0.85, 0.04, 2.2)):
            d = s_ - hc
            if 0 <= d < hw:
                up = max(1.0, up - hd * (1 - d / hw))
        d = s_ - 0.55
        if 0 <= d < 0.05:
            lo = max(0.8, lo - 2.0 * (1 - d / 0.05))
        ytop = int(round(sy - up))
        ybot = int(round(sy + lo))
        for y in range(ytop, ybot + 1):
            if y < sy:
                h = sy - y
                barb = (x + h) % 5 == 0      # strålarna lutar bakåt mot toppen
                c = cream[0] if y == ytop else cream[2] if (barb and h > 1) else cream[1] if h <= 2 else cream[0]
            elif y == sy:
                continue
            else:
                h = y - sy
                barb = (x - h) % 5 == 0
                c = cool[2] if y == ybot else cool[1] if barb else cool[0]
            p[x, y] = c
    # skaftet i guld, från spetsen till strax före fjäderns topp
    for x in range(x0 - 3, x1 - 3):
        y = int(round(shaft_y(x)))
        t = (x - x0) / float(x1 - x0)
        if t < V0:
            p[x, y] = hx('ffd98a')
            p[x, y + 1] = hx('c9861f')
        else:
            p[x, y] = hx('c9861f')
    # spetsen: snedskuren och mörk längst ut
    nx, ny = x0 - 3, int(round(shaft_y(x0)))
    for (dx, dy, c) in ((-1, 0, 'f2b134'), (-1, 1, 'c9861f'), (-2, 1, '8f5a16'), (-3, 1, '8f5a16'),
                        (-2, 2, '8f5a16'), (-3, 2, '5e4c38'), (-4, 2, '5e4c38'), (-5, 2, '3a2018')):
        p[nx + dx, ny + dy] = hx(c)
    return (nx - 5, ny + 2)


def flourish(im, tip):
    """Bläckstrecket som pennan just har dragit: en guldlinje från spetsen åt vänster
    som slutar i en snirkel (spiral) under ordets början."""
    p = im.load()
    tx, ty = tip
    ty = min(ty, 53)
    xe = 21

    def dot(x, y, c):
        if 0 <= x < W and 0 <= y < H - 1:
            p[x, y] = hx(c)

    n = tx - xe
    for x in range(tx, xe - 1, -1):
        t = (tx - x) / float(n)
        y = int(round(ty - 1.6 * math.sin(math.pi * t)))
        dot(x, y, 'ffd98a')
        if 0.1 < t:
            dot(x, y + 1, 'f2b134' if t < 0.8 else 'c9861f')
        if 0.3 < t < 0.75:
            dot(x, y - 1, 'fff3c4')
    # kroken i vänsteränden, satt pixel för pixel
    for (x, y) in ((20, 53), (19, 53), (18, 52), (17, 52), (16, 51), (15, 50), (14, 49), (14, 48), (14, 47),
                   (15, 46), (16, 45), (17, 45), (18, 46), (18, 47), (17, 48)):
        dot(x, y, 'ffd98a' if y > 46 else 'fff3c4')
    for (x, y) in ((19, 54), (18, 53), (17, 53), (16, 52), (15, 51)):
        dot(x, y, 'c9861f')


def ornaments(im, span):
    """En liten romb på var sida om CASES."""
    p = im.load()
    y = 34
    for edge in (span[0] - 7, span[1] + 6):
        for (dx, dy, c) in ((0, -2, 'fff3c4'), (-1, -1, 'ffd98a'), (0, -1, 'ffd98a'), (1, -1, 'f2b134'),
                            (-2, 0, 'ffd98a'), (-1, 0, 'f2b134'), (0, 0, 'f2b134'), (1, 0, 'f2b134'), (2, 0, 'c9861f'),
                            (-1, 1, 'f2b134'), (0, 1, 'c9861f'), (1, 1, 'c9861f'), (0, 2, '8f5a16')):
            p[edge + dx, y + dy] = hx(c)


def build():
    im = Image.new('RGBA', (W, H), CLEAR)
    tip = quill(im)
    flourish(im, tip)
    masks, span = text_masks()
    ornaments(im, span)
    for m, y0, h in masks:
        gild(im, m, y0, h)
    im = outline(im, DARK, diag=True)
    # skugga: en rad under konturen
    p = im.load()
    add = []
    for y in range(1, H):
        for x in range(W):
            if p[x, y][3] == 0 and p[x, y - 1] == DARK:
                add.append((x, y))
    for k in add:
        p[k] = SHADOW
    # en glimt på Q:ets övre vänstra rundning
    gx, gy = 13, 4
    for (dx, dy, c) in ((0, 0, 'fbf7ee'), (1, 0, 'fbf7ee'), (-1, 0, 'fbf7ee'), (0, 1, 'fbf7ee'), (0, -1, 'fbf7ee'),
                        (2, 0, 'fff3c4'), (-2, 0, 'fff3c4'), (0, 2, 'fff3c4'), (0, -2, 'fff3c4'),
                        (3, 0, 'ffd98a'), (-3, 0, 'ffd98a'), (0, 3, 'ffd98a'), (0, -3, 'ffd98a')):
        if 0 <= gy + dy < H:
            p[gx + dx, gy + dy] = hx(c)
    save(im, UI, 'logo.png')
    return im


def preview(im):
    from fx import night, tiled
    bg = Image.new('RGBA', (W + 16, H + 16), hx('262544'))
    # natthimmel: två blå band
    for y in range(bg.height):
        for x in range(bg.width):
            bg.putpixel((x, y), hx('1b1a2e') if y < 24 else hx('262544') if y < 50 else hx('343a5e'))
    bg.paste(im, (8, 8), im)
    save(bg.resize((bg.width * 5, bg.height * 5), Image.NEAREST), PREVIEW, 'c2_logo.png')
    crop = bg.crop((0, 30, 110, 72))
    save(crop.resize((crop.width * 10, crop.height * 10), Image.NEAREST), PREVIEW, 'c2_logo_crop.png')
    # liten: som den syns i spelet ×1 och ×2
    small_ = Image.new('RGBA', (W * 2 + 24 + W, H * 2 + 16), hx('262544'))
    small_.paste(im.resize((W * 2, H * 2), Image.NEAREST), (8, 8), im.resize((W * 2, H * 2), Image.NEAREST))
    small_.paste(im, (W * 2 + 16, 8), im)
    save(small_, PREVIEW, 'c2_logo_small.png')


if __name__ == '__main__':
    im = build()
    preview(im)
    print('logga klar', im.size)
