# -*- coding: utf-8 -*-
"""Minifigurer 20x28 for de fyra nya. Langa (tilda, mirabel) h=24, korta (oskar, bram) h=18."""
from eng import *
from minis import base, FY

SPEC = {}


def spec(name, **kw):
    def deco(fn):
        kw['extra'] = fn
        SPEC[name] = kw
        return fn
    return deco


LB = (P['b0'], P['b1'], P['b2'])


@spec('tilda', h=24, lh=7, bw=6, hw=10, hh=10, skin=SKIN_PALE, top=LB, skirt=LB, shoe=P['w3'], hair=M['blonde'], hairrows=2)
def _tilda(c, g):
    x0, y0, by = g['x0'], g['hy0'], g['by0']
    # flatkrans
    for i, x in enumerate(range(x0, x0 + 10)):
        c.px(x, y0 - 1 if 0 < i < 9 else y0, P['g1'] if i % 2 == 0 else P['g3'])
        if 1 < i < 8:
            c.px(x, y0 - 2, P['g2'] if i % 2 == 0 else P['g1'])
    # forklade med stearin
    ap = rect(g['bx0'] + 1, by + 2, g['bx1'] - 1, FY - 2)
    c.fill(ap, M['parch'], lit=1, sh=1)
    c.px(g['bx0'] + 1, by + 1, P['p1'])
    c.px(g['bx1'] - 1, by + 1, P['p1'])
    c.px(g['bx0'] + 2, by + 4, P['wh'])
    c.px(g['bx1'] - 2, by + 7, P['wh'])
    c.paint({(9, by), (10, by)}, P['wh'])
    # ljusknippe i baltet
    bx = g['bx0'] - 3
    for x, t in ((bx - 1, by + 3), (bx + 1, by + 1)):
        c.paint(rect(x, t, x, by + 8), P['wh'])
        c.px(x, by + 8, P['p1'])
    c.px(bx - 1, by + 2, P['w3'])
    c.px(bx + 1, by, P['w3'])


@spec('mirabel', h=24, lh=7, bw=6, hw=10, hh=10, skin=SKIN_TAN, top=M['lila'], skirt=M['wine'], shoe=P['n1'], hair=M['chestnut'], hairrows=1, blush=False)
def _mirabel(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    CH = M['chestnut']
    # langa lockar
    for i in range(7):
        c.px(x0 - 1, y0 + 3 + i, CH[1] if i % 2 == 0 else CH[2])
        c.px(x0 + 10, y0 + 3 + i, CH[1] if i % 2 else CH[2])
    c.paint({(x0, y0 + 3), (x0, y0 + 4), (x0 + 9, y0 + 3), (x0 + 9, y0 + 4)}, CH[1])
    # sjalett med mynt
    sc = spans(y0 - 1, [(x0 + 2, x0 + 7), (x0, x0 + 9), (x0, x0 + 9)])
    c.fill(sc, M['teal'], lit=1, sh=1)
    for x in (x0 + 1, x0 + 3, x0 + 5, x0 + 7):
        c.px(x, y0 + 2, P['g2'], SKIN_TAN['line'])
    c.paint({(x0 + 10, y0 + 1), (x0 + 11, y0 + 2)}, P['t2'])
    # orhangen
    c.px(x0, er + 2, P['g1'])
    c.px(x0 + 9, er + 2, P['g2'])
    # sjal med fransar
    c.paint(rect(g['bx0'] - 1, by, g['bx1'] + 1, by + 1), M['lila'][0])
    c.paint({(9, by), (10, by)}, SKIN_TAN['sh'])
    c.paint({(g['bx0'], by + 4), (g['bx0'] + 2, by + 4), (g['bx1'] - 1, by + 4), (10, by + 2)}, P['g2'])
    # pipskaft
    c.paint({(x0 + 7, er + 3), (x0 + 8, er + 4), (x0 + 9, er + 4), (x0 + 10, er + 5), (x0 + 11, er + 5)}, P['p0'])
    c.px(x0 + 12, er + 5, P['w2'])
    c.px(x0 + 12, er + 4, P['r1'])


@spec('oskar', h=18, lh=4, bw=10, skin=SKIN_ROSY, top=M['wine'], sleeve=M['cream'], legs=(P['p3'], P['p4'], P['w4']), shoe=P['w4'], hair=M['greyd'], hairrows=1, blush=False, mouth=False)
def _oskar(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    G = M['greyd']
    # rufsigt har: tofsar
    c.paint({(x0 + 1, y0 - 1), (x0 + 3, y0 - 1), (x0 + 4, y0 - 2), (x0 + 6, y0 - 1), (x0 + 8, y0 - 2), (x0 + 9, y0 - 1), (x0 + 10, y0 - 1)}, G[0])
    c.paint({(x0 + 2, y0 - 1), (x0 + 5, y0 - 1), (x0 + 7, y0 - 1)}, G[1])
    c.paint({(x0 - 1, y0 + 1), (x0 - 1, y0 + 3), (x0 + 12, y0 + 1), (x0 + 12, y0 + 3), (x0 - 2, y0 + 2), (x0 + 13, y0 + 2)}, G[1])
    # polisonger
    c.paint({(x0, er), (x0, er + 1), (x0, er + 2), (x0 + 1, er + 2), (x0 + 1, er + 3)}, G[0], SKIN_ROSY['line'])
    c.paint({(x0 + 11, er), (x0 + 11, er + 1), (x0 + 11, er + 2), (x0 + 10, er + 2), (x0 + 10, er + 3)}, G[2], SKIN_ROSY['line'])
    # glasogon pa nastippen
    for q in ((x0 + 2, er + 2), (x0 + 3, er + 2), (x0 + 4, er + 2), (x0 + 7, er + 2), (x0 + 8, er + 2), (x0 + 9, er + 2)):
        c.px(q[0], q[1], P['n3'], SKIN_ROSY['line'])
    c.paint({(x0 + 5, er + 2), (x0 + 6, er + 2)}, hx('e09272'), SKIN_ROSY['line'])
    c.paint({(x0 + 5, er + 3), (x0 + 6, er + 3)}, SKIN_ROSY['deep'], SKIN_ROSY['line'])
    # skjorta + fluga + knappar
    c.paint({(9, by), (10, by), (9, by + 1), (10, by + 1)}, P['wh'])
    c.paint({(9, by), (10, by)}, P['g2'])
    c.px(10, by + 3, P['g1'])
    # paraply under armen
    ux = g['bx0'] - 3
    c.paint(line(ux + 1, by + 2, ux, FY - 1), P['t2'])
    c.paint(line(ux + 2, by + 3, ux + 1, FY - 2), P['t1'])
    c.paint({(ux + 1, by + 1), (ux + 1, by), (ux, by - 1), (ux - 1, by)}, P['w1'])


@spec('bram', h=18, lh=4, bw=10, skin=SKIN_ROSY, top=M['green'], sleeve=M['cream'], legs=(P['w1'], P['w2'], P['w3']), shoe=P['w4'], hair=M['red'], hairrows=2, mouth=False)
def _bram(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    RD = M['red']
    # krulligt har
    c.paint({(x0 + 2, y0 - 1), (x0 + 4, y0 - 1), (x0 + 5, y0 - 1), (x0 + 7, y0 - 1), (x0 + 9, y0 - 1)}, RD[0])
    c.paint({(x0 + 3, y0 - 1), (x0 + 6, y0 - 1), (x0 + 8, y0 - 1)}, RD[1])
    c.paint({(x0 - 1, y0 + 2), (x0 - 1, y0 + 4), (x0 + 12, y0 + 2), (x0 + 12, y0 + 4)}, RD[1])
    # skagg
    beard = spans(er + 2, [[(x0, x0 + 1), (x0 + 10, x0 + 11)], (x0, x0 + 11), (x0 + 1, x0 + 10), (x0 + 2, x0 + 9)])
    c.fill(beard, RD, lit=1, sh=1)
    c.paint({(x0 + 5, er + 3), (x0 + 6, er + 3)}, P['wh'])
    c.paint({(x0 + 3, er + 4), (x0 + 7, er + 5)}, hx('f7ab6c'))
    # rutig vast med lapp
    for x in range(g['bx0'], g['bx1'] + 1):
        for y in range(by + 1, g['by1'] + 1):
            if (x - g['bx0']) % 3 == 1 or (y - by) % 3 == 0:
                c.px(x, y, P['gr0'])
    c.paint(rect(g['bx0'] + 1, g['by1'] - 2, g['bx0'] + 2, g['by1'] - 1), P['b1'])
    c.paint(rect(g['bx1'] - 2, by + 2, g['bx1'] - 1, by + 2), P['r1'])
    # marionett pa axeln: bla luva, trahuvud, rod drakt
    mx = g['bx1'] + 2
    c.px(mx, by - 3, P['b1'])
    c.px(mx + 1, by - 4, P['g2'])
    c.px(mx + 1, by - 3, P['b2'])
    c.paint({(mx, by - 2), (mx + 1, by - 2), (mx, by - 1), (mx + 1, by - 1)}, P['w0'])
    c.px(mx + 1, by - 1, P['w1'])
    c.paint({(mx, by), (mx + 1, by), (mx, by + 1), (mx + 1, by + 1)}, P['r1'])
    c.px(mx + 1, by + 1, P['r2'])
    c.px(mx + 1, by + 2, P['w1'])


def mini(name):
    sp = SPEC[name]
    im = Image.new('RGBA', (40, 28), (0, 0, 0, 0))
    for o in (0, 1):
        c, g = base(sp, o)
        sp['extra'](c, g)
        im.paste(c.image(), (o * 20, 0))
    return im
