# -*- coding: utf-8 -*-
"""Quillmoor Cases - C1 (foremal 24x24): palett och rit-motor.

Varje foremal ar ett handritat teckenrutnat. Ett tecken = en pixel = en palettfarg.
Motorn centrerar rutnatet i 24x24 (staende mot underkanten) och lagger en
fargad mork kontur runt (mork ton av grannpixeln, aldrig svart).
"""
from PIL import Image

LEGEND = {
    # natt / kontur
    '0': '#12111f', '1': '#1b1a2e', '2': '#262544', '3': '#343a5e',
    # dimma / sten / metall
    's': '#4b5d67', 't': '#64798a', 'u': '#8a9ba6', 'v': '#b4c0c4', 'w': '#d8dedb',
    # pergament
    'P': '#e9dcc0', 'p': '#d4c19a', 'q': '#b59f78', 'r': '#8c7654', 'R': '#5e4c38',
    # tra
    'A': '#c9925a', 'a': '#a36b3f', 'b': '#7a4a2c', 'c': '#55301f', 'd': '#3a2018',
    # guld / ljus
    'Y': '#fff3c4', 'y': '#ffd98a', 'g': '#f2b134', 'G': '#c9861f', 'h': '#8f5a16',
    # teal / gron
    'E': '#8fe0c8', 'e': '#3fa796', 'f': '#2a7a72', 'F': '#1d524f', 'n': '#2f6b3e', 'N': '#5c9c4a',
    # rott / vin
    'o': '#e06a4f', 'O': '#b8433a', 'x': '#7d2a35', 'X': '#f29b8a',
    # blatt
    'L': '#9cc7e8', 'l': '#5a8fc7', 'k': '#3a5f9e', 'K': '#27407a',
    # lila
    'M': '#a384c4', 'm': '#6b4f8f', 'i': '#452f5e',
    # hud
    'H': '#f4cfa8', 'j': '#dba77c', 'J': '#b07a55', 'z': '#7d5238', 'Z': '#54362a',
    # vitt
    'W': '#fbf7ee', 'V': '#e6e0d4',
    # enstaka tillagg: pumpaorange
    'Q': '#ee8a2c', 'D': '#c4601f',
    # kastanj (auburn)
    'U': '#a04a2a',
}
OUTLINE = (0x1b, 0x1a, 0x2e)
SIZE = 24


def hx(s):
    s = s.lstrip('#')
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


RGB = {k: hx(v) for k, v in LEGEND.items()}


def parse(src):
    rows = [r.strip() for r in src.strip('\n').split('\n')]
    rows = [r for r in rows if r]
    w = max(len(r) for r in rows)
    return [r.ljust(w, '.') for r in rows]


def render(src, name='?', valign='bottom', mix=0.30, free=None):
    """Rutnat -> 24x24 RGBA med fargad kontur.
    '.' = genomskinligt, '#' = uttalad konturpixel (ger ingen egen kontur),
    '_' = genomskinligt men far ALDRIG kontur (haller hal oppna).
    """
    rows = parse(src)
    h = len(rows); w = len(rows[0])
    if w > SIZE - 2 or h > SIZE - 2:
        raise ValueError('%s: %dx%d ryms inte (max 22x22)' % (name, w, h))
    ox = (SIZE - w) // 2
    oy = SIZE - 1 - h if valign == 'bottom' else (SIZE - h) // 2
    px = {}; keep = set(); hard = set(); loose = {}
    free = free or {}
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            p = (x + ox, y + oy)
            if ch == '.':
                continue
            if ch == '_':
                keep.add(p); continue
            if ch in free:      # los pixel utan kontur (dammkorn, stank)
                loose[p] = RGB[free[ch]]; keep.add(p); continue
            if ch == '#':
                px[p] = OUTLINE; hard.add(p); continue
            if ch not in RGB:
                raise ValueError('%s: okant tecken %r rad %d' % (name, ch, y))
            px[p] = RGB[ch]
    img = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    out = {}
    for y in range(SIZE):
        for x in range(SIZE):
            if (x, y) in px or (x, y) in keep:
                continue
            nb = [px[q] for q in ((x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1))
                  if q in px and q not in hard]
            if nb:
                c = [sum(v[i] for v in nb) / len(nb) for i in range(3)]
                out[(x, y)] = tuple(int(round(c[i] * mix + OUTLINE[i] * (1 - mix))) for i in range(3))
    for p, c in list(px.items()) + list(out.items()) + list(loose.items()):
        img.putpixel(p, c + (255,))
    return img
