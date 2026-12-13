# -*- coding: utf-8 -*-
"""Gemensamma hjälpmedel för C2 (troféer, ikoner, rangmärken, effekter, logga, appikon).
Allt ritas pixel för pixel: teckenkartor (en bokstav = en färg) eller rena masker. Inget slumpas."""
import os
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
ASSETS = os.path.join(ROOT, 'assets')
ITEMS = os.path.join(ASSETS, 'items')
UI = os.path.join(ASSETS, 'ui')
ICON = os.path.join(ASSETS, 'icon')
PREVIEW = os.path.join(ASSETS, '_preview')
for d in (ITEMS, UI, ICON, PREVIEW):
    os.makedirs(d, exist_ok=True)


def hx(s):
    s = s.lstrip('#')
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


OUT = hx('1b1a2e')          # konturfärg
BG = hx('262544')           # förhandsbildernas botten
CLEAR = (0, 0, 0, 0)

# Fasta färger (versaler och siffror)
FLAT = {
    'W': 'fbf7ee', 'P': 'e9dcc0', 'S': 'd4c19a', 'Q': 'b59f78', 'U': '8c7654', '_': '5e4c38',
    'Y': 'fff3c4', 'L': 'ffd98a', 'G': 'f2b134', 'O': 'c9861f', 'B': '8f5a16',
    'D': '1b1a2e', 'N': '262544', '6': '343a5e', '#': '12111f',
    'R': 'b8433a', 'E': 'e06a4f', 'V': '7d2a35', 'f': 'f29b8a',
    'T': '3fa796', 'A': '8fe0c8', 'Z': '2a7a72', '0': '1d524f',
    'C': '5a8fc7', 'H': '9cc7e8', 'I': '3a5f9e', '&': '27407a',
    'M': '8a9ba6', 'K': '64798a', 'X': '4b5d67', 'F': 'd8dedb', '7': 'b4c0c4',
    'J': 'a36b3f', '1': 'c9925a', '2': '7a4a2c', '3': '55301f', '%': '3a2018',
    '4': '5c9c4a', '5': '2f6b3e',
    '8': '6b4f8f', '9': 'a384c4', '@': '452f5e',
}
FLAT = {k: hx(v) for k, v in FLAT.items()}

# Material med automatisk fasning (gemener): (ljus, bas, skugga). Ljuset kommer uppifrån vänster.
MAT = {
    'p': ('fbf7ee', 'e9dcc0', 'b59f78'),   # pergament
    'q': ('d4c19a', 'b59f78', '8c7654'),   # dämpat pergament (bakre figurer)
    'g': ('fff3c4', 'f2b134', 'c9861f'),   # guld
    'r': ('e06a4f', 'b8433a', '7d2a35'),   # rött
    't': ('8fe0c8', '3fa796', '2a7a72'),   # teal
    'b': ('9cc7e8', '5a8fc7', '3a5f9e'),   # blått
    'm': ('d8dedb', '8a9ba6', '64798a'),   # tenn/järn
    's': ('fbf7ee', 'b4c0c4', '8a9ba6'),   # silver
    'n': ('c9925a', 'a36b3f', '7a4a2c'),   # trä
    'o': ('f2b134', 'e07b2a', 'a8501f'),   # pumpa/eld
    'k': ('64798a', '343a5e', '262544'),   # svart (katt, järn)
    'v': ('5c9c4a', '2f6b3e', '1d524f'),   # grönt
    'u': ('a384c4', '6b4f8f', '452f5e'),   # lila
    'z': ('c9925a', 'a36b3f', '7a4a2c'),   # brons = trä-toner
}
MAT = {k: tuple(hx(c) for c in v) for k, v in MAT.items()}


def grid(rows):
    """Gör rader lika långa (fyller med '.' till höger)."""
    rows = [r for r in rows.strip('\n').split('\n')] if isinstance(rows, str) else list(rows)
    w = max(len(r) for r in rows)
    return [r.ljust(w, '.') for r in rows]


def sprite(rows, extra=None):
    """Teckenkarta -> RGBA-bild. Gemener fasas automatiskt, versaler är fasta färger."""
    g = grid(rows)
    h, w = len(g), len(g[0])
    flat = dict(FLAT)
    if extra:
        flat.update({k: hx(v) if isinstance(v, str) else v for k, v in extra.items()})
    im = Image.new('RGBA', (w, h), CLEAR)
    px = im.load()

    def edge(x, y):
        if x < 0 or y < 0 or x >= w or y >= h:
            return True
        return g[y][x] in '.D#'

    for y in range(h):
        for x in range(w):
            c = g[y][x]
            if c == '.':
                continue
            if c in flat:
                px[x, y] = flat[c]
            elif c in MAT:
                li, ba, sh = MAT[c]
                lit = edge(x, y - 1) or edge(x - 1, y)
                dark = edge(x, y + 1) or edge(x + 1, y)
                if lit and not dark:
                    px[x, y] = li
                elif dark and not lit:
                    px[x, y] = sh
                else:
                    px[x, y] = ba
            else:
                raise ValueError('okänt tecken %r' % c)
    return im


def outline(im, col=OUT, diag=False):
    """Lägger en 1 px kontur runt allt som inte är genomskinligt."""
    w, h = im.size
    src = im.load()
    out = im.copy()
    o = out.load()
    nb = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    if diag:
        nb += [(1, 1), (-1, 1), (1, -1), (-1, -1)]
    for y in range(h):
        for x in range(w):
            if src[x, y][3]:
                continue
            for dx, dy in nb:
                xx, yy = x + dx, y + dy
                if 0 <= xx < w and 0 <= yy < h and src[xx, yy][3]:
                    o[x, y] = col
                    break
    return out


def place(im, size, valign='center', dy=0, dx=0):
    """Lägger bilden mitt i en size×size-ruta (valign 'bottom' = står på hyllan)."""
    W = H = size
    if isinstance(size, tuple):
        W, H = size
    out = Image.new('RGBA', (W, H), CLEAR)
    x = (W - im.width) // 2 + dx
    y = (H - im.height) // 2 + dy if valign == 'center' else H - 1 - im.height + dy
    out.paste(im, (x, y), im)
    return out


def icon16(rows, valign='center', dy=0, dx=0, size=16, extra=None):
    return outline(place(sprite(rows, extra), size, valign, dy, dx))


def hard_alpha(im):
    """Alfa blir 0 eller 255."""
    im = im.convert('RGBA')
    p = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = p[x, y]
            p[x, y] = (r, g, b, 255) if a >= 128 else CLEAR
    return im


def save(im, folder, name):
    path = os.path.join(folder, name)
    im.save(path)
    return path


def sheet(images, scale=8, cols=8, bg=BG, gap=2, labels=None):
    """Översiktsbild: bilderna i ett rutnät, förstorade med närmaste granne."""
    images = list(images)
    cw = max(i.width for i in images) + gap
    ch = max(i.height for i in images) + gap
    rows = (len(images) + cols - 1) // cols
    sh = Image.new('RGBA', (cols * cw + gap, rows * ch + gap), bg)
    for n, im in enumerate(images):
        x = gap + (n % cols) * cw + (cw - gap - im.width) // 2
        y = gap + (n // cols) * ch + (ch - gap - im.height)
        sh.paste(im, (x, y), im if im.mode == 'RGBA' else None)
    return sh.resize((sh.width * scale, sh.height * scale), Image.NEAREST)


BAYER4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def dither(x, y, level):
    """Rastrering: level 0..1 -> True/False enligt 4×4 Bayer."""
    return level * 16 > BAYER4[y & 3][x & 3] + 0.5


def bevel(mask, tones, w, h, inverted=False):
    """mask: mängd av (x,y). tones: (ljus, bas, skugga). Ger dict (x,y)->färg."""
    li, ba, sh = tones
    if inverted:
        li, sh = sh, li
    out = {}
    for (x, y) in mask:
        lit = (x, y - 1) not in mask or (x - 1, y) not in mask
        dark = (x, y + 1) not in mask or (x + 1, y) not in mask
        out[(x, y)] = li if (lit and not dark) else sh if (dark and not lit) else ba
    return out
