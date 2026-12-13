# -*- coding: utf-8 -*-
"""Quillmoor Cases - del B (figurer). Liten pixelmotor: masker (mangder av pixlar),
tonade fyllningar med ljus uppifran vanster och fargad mork kontur."""
from PIL import Image, ImageDraw


def hx(s):
    s = s.lstrip('#')
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


NAVY = hx('1b1a2e')
INK = hx('12111f')


def mix(a, b, t):
    return tuple(int(round(a[i] * (1 - t) + b[i] * t)) for i in range(3))


def dk(c, t=0.74):
    """mork, fargad konturton av en fyllnadsfarg"""
    return mix(c, NAVY, t)


# ---------------------------------------------------------------- palett
P = {k: hx(v) for k, v in dict(
    n0='12111f', n1='1b1a2e', n2='262544', n3='343a5e',
    f0='4b5d67', f1='64798a', f2='8a9ba6', f3='b4c0c4', f4='d8dedb',
    p0='e9dcc0', p1='d4c19a', p2='b59f78', p3='8c7654', p4='5e4c38',
    w0='c9925a', w1='a36b3f', w2='7a4a2c', w3='55301f', w4='3a2018',
    g0='fff3c4', g1='ffd98a', g2='f2b134', g3='c9861f', g4='8f5a16',
    t0='8fe0c8', t1='3fa796', t2='2a7a72', t3='1d524f', gr1='2f6b3e', gr0='5c9c4a',
    r0='f29b8a', r1='e06a4f', r2='b8433a', r3='7d2a35',
    b0='9cc7e8', b1='5a8fc7', b2='3a5f9e', b3='27407a',
    l0='a384c4', l1='6b4f8f', l2='452f5e',
    s0='f4cfa8', s1='dba77c', s2='b07a55', s3='7d5238', s4='54362a',
    wh='fbf7ee', w_='e6e0d4',
).items()}


def R(*names):
    return tuple(P[n] if isinstance(n, str) else n for n in names)


# hud: hi, base, sh, deep, line, blush
SKIN_PALE = dict(hi=hx('fde7cc'), base=P['s0'], sh=P['s1'], deep=P['s2'], line=P['s3'], blush=P['r0'])
SKIN_ROSY = dict(hi=hx('fde7cc'), base=P['s0'], sh=hx('e3a585'), deep=P['s2'], line=P['s3'], blush=hx('ee8f84'))
SKIN_TAN = dict(hi=P['s0'], base=P['s1'], sh=P['s2'], deep=P['s3'], line=P['s4'], blush=hx('d98568'))
SKIN_DARK = dict(hi=hx('b9805a'), base=hx('955f41'), sh=hx('744631'), deep=P['s4'], line=P['w4'], blush=hx('b0604c'))

# material: (ljus, bas, skugga)
M = dict(
    chestnut=R('w1', 'w2', 'w3'), brown=(hx('8a5a36'), hx('64401f'), hx('43291a')),
    black=R('n3', 'n2', 'n1'), grey=R('f4', 'f3', 'f2'), greyd=R('f3', 'f2', 'f1'),
    white=R('wh', 'w_', 'f3'), silver=(P['wh'], P['f4'], P['f2']),
    blonde=R('g1', 'g2', 'g3'), red=(hx('ee8a4a'), hx('cc5a30'), hx('8f3526')),
    yellow=R('g1', 'g2', 'g3'), leather=R('w0', 'w1', 'w2'), dleather=R('w1', 'w2', 'w3'),
    cream=R('wh', 'p0', 'p1'), parch=R('p0', 'p1', 'p2'), linen=R('wh', 'w_', 'f3'),
    green=R('gr0', 'gr1', 't3'), teal=R('t1', 't2', 't3'), navy=R('b2', 'b3', 'n2'),
    blue=R('b1', 'b2', 'b3'), plum=(hx('9a4a80'), hx('6e2f58'), hx('471f42')),
    lila=R('l0', 'l1', 'l2'), wine=R('r2', 'r3', hx('521c2a')), redc=R('r1', 'r2', 'r3'),
    brass=R('g0', 'g2', 'g3'), gold=R('g0', 'g2', 'g4'), straw=(P['g0'], P['g1'], hx('d9a54a')),
    wood=R('w0', 'w1', 'w2'), stone=R('f2', 'f1', 'f0'), dgrey=R('f1', 'f0', 'n3'),
    khaki=R('p1', 'p2', 'p3'), tweed=R('p2', 'p3', 'p4'),
)


# ---------------------------------------------------------------- masker
def ell(cx, cy, rx, ry):
    out = set()
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                out.add((x, y))
    return out


def rect(x0, y0, x1, y1):
    return {(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}


def poly(pts):
    O = 24
    im = Image.new('L', (48 + 2 * O, 64 + 2 * O), 0)
    ImageDraw.Draw(im).polygon([(x + O, y + O) for x, y in pts], fill=255)
    px = im.load()
    return {(x - O, y - O) for y in range(im.height) for x in range(im.width) if px[x, y]}


def spans(y0, rows):
    """rader av (x0,x1) inklusive; None = tom rad; rad kan vara lista av spann"""
    out = set()
    for i, r in enumerate(rows):
        if r is None:
            continue
        if isinstance(r[0], int):
            r = [r]
        for a, b in r:
            for x in range(a, b + 1):
                out.add((x, y0 + i))
    return out


def line(x0, y0, x1, y1):
    out = set()
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    e = dx + dy
    while True:
        out.add((x0, y0))
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * e
        if e2 >= dy:
            e += dy
            x0 += sx
        if e2 <= dx:
            e += dx
            y0 += sy
    return out


def pts(s):
    """'x,y x,y ...' -> mangd"""
    return {tuple(int(v) for v in t.split(',')) for t in s.split()}


def shift(m, dx, dy):
    return {(x + dx, y + dy) for x, y in m}


def edge(m, dirs='lrud'):
    d = {'l': (-1, 0), 'r': (1, 0), 'u': (0, -1), 'd': (0, 1)}
    return {(x, y) for x, y in m if any((x + d[k][0], y + d[k][1]) not in m for k in dirs)}


def grow(m):
    out = set(m)
    for x, y in m:
        out |= {(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)}
    return out


def mirror(m, cx2):
    """spegla kring x = cx2/2"""
    return {(cx2 - x, y) for x, y in m}


def head(cx, top, w, h, chinw=8, n=2.3, crown=0.42):
    """huvudform: rund hjassa, kakparti som superellips ner mot en haka med bredden chinw"""
    rows = []
    for i in range(h):
        t = (i + 0.5) / h
        if t < crown:
            half = (w / 2) * (1 - ((crown - t) / crown) ** 2) ** 0.5
        else:
            u = (t - crown) / (1 - crown)
            half = chinw / 2 + (w / 2 - chinw / 2) * (1 - u ** n) ** (1 / n)
        rows.append((int(round(cx - half)), int(round(cx + half)) - 1))
    return spans(top, rows)


# ---------------------------------------------------------------- duk
class Cv:
    def __init__(s, w=48, h=48):
        s.w, s.h = w, h
        s.p = {}
        s.o = {}
        s.noline = set()

    def ok(s, x, y):
        return 0 <= x < s.w and 0 <= y < s.h

    def px(s, x, y, c, ol=None):
        if s.ok(x, y):
            s.p[(x, y)] = c
            if ol:
                s.o[(x, y)] = ol
            else:
                s.o.pop((x, y), None)

    def paint(s, m, c, ol=None, only=None):
        for (x, y) in m:
            if only is not None and (x, y) not in only:
                continue
            s.px(x, y, c, ol)

    def over(s, m, c, ol=None):
        """mala bara dar det redan finns nagot"""
        for xy in m:
            if xy in s.p:
                s.px(xy[0], xy[1], c, ol)

    def erase(s, m):
        for xy in m:
            s.p.pop(xy, None)
            s.o.pop(xy, None)

    def fill(s, m, ramp, lit=1, sh=1, ol=None):
        """ramp = (ljus, bas, skugga). Ljus mot vanster/overkant, skugga hoger/underkant."""
        hi, base, sd = ramp[0], ramp[1], ramp[2]
        for (x, y) in m:
            dl = dt = dr = db = 9
            for k in range(1, 5):
                if dl == 9 and (x - k, y) not in m: dl = k - 1
                if dt == 9 and (x, y - k) not in m: dt = k - 1
                if dr == 9 and (x + k, y) not in m: dr = k - 1
                if db == 9 and (x, y + k) not in m: db = k - 1
            c = base
            if dr < sh or db < sh:
                c = sd
            elif dl < lit or dt < lit:
                c = hi
            s.px(x, y, c, ol)

    def stamp(s, x, y, rows, leg, ol=None):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in '. ':
                    continue
                s.px(x + i, y + j, leg[ch], ol)

    def cast(s, caster, target, col, dy=1, dx=0):
        """slagskugga: caster forskjuten nedat pa target"""
        for k in range(1, dy + 1):
            for (x, y) in caster:
                q = (x + dx, y + k)
                if q in target and q not in caster:
                    s.px(q[0], q[1], col, s.o.get(q))

    def image(s, outline=True):
        im = Image.new('RGBA', (s.w, s.h), (0, 0, 0, 0))
        px = im.load()
        for (x, y), c in s.p.items():
            if s.ok(x, y):
                px[x, y] = c + (255,)
        if outline:
            for y in range(s.h):
                for x in range(s.w):
                    if (x, y) in s.p or (x, y) in s.noline:
                        continue
                    best = None
                    for q in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)):
                        if q in s.p and q not in s.noline:
                            oc = s.o.get(q) or dk(s.p[q])
                            if best is None or sum(oc) < sum(best):
                                best = oc
                    if best:
                        px[x, y] = best + (255,)
        return im
