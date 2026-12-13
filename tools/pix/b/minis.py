# -*- coding: utf-8 -*-
"""Minifigurer 20x28 (tva rutor, lugn gungning), katten 20x16 och emotes 12x12."""
from eng import *

FY = 26  # fotsula


def base(sp, o):
    """ritar grundfiguren, returnerar (duk, geometri). o = 0/1 (gungning: overkroppen sjunker 1 px)"""
    c = Cv(20, 28)
    S = sp['skin']
    h, hh, lh, bw, hw = sp['h'], sp.get('hh', 9), sp['lh'], sp['bw'], sp.get('hw', 12)
    hy0 = FY + 1 - h + o
    hy1 = hy0 + hh - 1
    by0 = hy1 + 1
    hip = FY - lh + 1
    by1 = hip - 1
    x0 = 10 - hw // 2
    x1 = x0 + hw - 1
    bx0 = 10 - bw // 2
    bx1 = bx0 + bw - 1
    g = dict(x0=x0, x1=x1, hy0=hy0, hy1=hy1, by0=by0, by1=by1, hip=hip, bx0=bx0, bx1=bx1, o=o, er=hy0 + hh - 5)
    top = sp['top']
    # ben / kjol
    lw = 3 if bw >= 8 else 2
    if sp.get('skirt'):
        sk = sp['skirt']
        rows = []
        n = FY - hip
        for i in range(n):
            e = 1 if i >= n // 2 else 0
            rows.append((bx0 - e, bx1 + e))
        m = spans(hip, rows)
        c.fill(m, sk, lit=1, sh=1)
        c.paint(rect(bx0 + 1, FY, bx0 + 2, FY) | rect(bx1 - 2, FY, bx1 - 1, FY), sp['shoe'])
    else:
        L = sp['legs']
        ll = rect(bx0 + (1 if bw >= 10 else 0), hip, bx0 + (1 if bw >= 10 else 0) + lw - 1, FY)
        rl = rect(bx1 - (1 if bw >= 10 else 0) - lw + 1, hip, bx1 - (1 if bw >= 10 else 0), FY)
        c.fill(ll, L, lit=1, sh=1)
        c.fill(rl, L, lit=1, sh=1)
        c.paint(rect(bx0, hip, bx1, hip), L[1])
        c.paint({q for q in ll | rl if q[1] == FY}, sp['shoe'])
        c.paint({(min(x for x, y in ll) - 0, FY - 1 + 1)}, sp['shoe'])
    # kropp + armar
    body = rect(bx0, by0, bx1, by1)
    c.fill(body, top, lit=1, sh=1)
    al = max(2, by1 - by0 - 1)
    sleeve = sp.get('sleeve', top)
    for ax in (bx0 - 1, bx1 + 1):
        c.paint(rect(ax, by0 + 1, ax, by0 + al - 1), sleeve[1] if ax < 10 else sleeve[2])
        c.px(ax, by0 + al, sp.get('hand', S['base']), S['line'])
    # huvud
    rows = []
    for i in range(hh):
        ins = 2 if i in (0, hh - 1) else (1 if i in (1, hh - 2) else 0)
        rows.append((x0 + ins, x1 - ins))
    hm = spans(hy0, rows)
    c.paint(hm, S['base'], S['line'])
    c.paint({q for q in hm if (q[0] + 1, q[1]) not in hm or (q[0], q[1] + 1) not in hm}, S['sh'], S['line'])
    g['hm'] = hm
    er = g['er']
    ec = sp.get('eye', P['n1'])
    for ex in (x0 + 3, x1 - 3):
        c.px(ex, er, ec, S['line'])
        c.px(ex, er + 1, ec, S['line'])
    if sp.get('blush', True):
        c.px(x0 + 2, er + 2, S['blush'], S['line'])
        c.px(x1 - 2, er + 2, S['blush'], S['line'])
    if sp.get('mouth', True):
        c.px(10 - 1, er + 3, S['deep'], S['line'])
        c.px(10, er + 3, S['deep'], S['line'])
    # har
    hr = sp.get('hair')
    if hr:
        hrows = sp.get('hairrows', 3)
        m = {q for q in hm if q[1] < hy0 + hrows} | {(x, y) for (x, y) in hm if y < hy0 + hrows + 2 and (x == x0 or x == x1)}
        c.fill(m, hr, lit=1, sh=1)
    return c, g


def R3(n):
    return M[n]


SPEC = {}


def spec(name, **kw):
    def deco(fn):
        kw['extra'] = fn
        SPEC[name] = kw
        return fn
    return deco


@spec('you', h=21, lh=5, bw=8, skin=SKIN_PALE, top=M['green'], legs=(P['t2'], P['t3'], P['n2']), shoe=P['n2'], hair=(P['w0'], P['w1'], P['w2']))
def _you(c, g):
    x0, y0 = g['x0'], g['hy0']
    cap = spans(y0 - 1, [(x0 + 2, x0 + 9), (x0, x0 + 11), (x0, x0 + 11)])
    c.fill(cap, M['green'], lit=1, sh=1)
    c.paint(spans(y0 + 2, [(x0 + 3, x0 + 13)]), P['t3'])
    c.px(x0 + 6, y0, P['g2'])
    by = g['by0']
    c.px(10, by, P['wh'])
    c.px(10, by + 1, P['r2'])
    c.paint(pts('%d,%d %d,%d' % (9, by + 3, 11, by + 3)), P['g2'])
    # forstoringsglas
    hx_, hy_ = g['bx1'] + 1, by + 4
    c.stamp(hx_ + 1, hy_ - 5, [".gg.", "gbWg", "gbbg", ".gg.", ".w.."], dict(g=P['g2'], b=P['b0'], W=P['wh'], w=P['w2']))


@spec('ada', h=19, lh=4, bw=6, skin=SKIN_PALE, top=M['cream'], skirt=(P['t2'], P['t3'], P['n2']), shoe=P['w3'], hair=M['chestnut'])
def _ada(c, g):
    x0, y0, by = g['x0'], g['hy0'], g['by0']
    c.fill(rect(8, y0 - 3, 11, y0 - 1), M['chestnut'], lit=1, sh=1)
    c.px(8, y0 - 3, P['w0'])
    # lupp + glasogon
    c.paint({(x0 + 8, y0 + 1), (x0 + 9, y0 + 1)}, P['g2'])
    c.px(x0 + 9, y0, P['b0'])
    er = g['er']
    for q in ((x0 + 2, er + 1), (x0 + 4, er + 1), (x0 + 7, er + 1), (x0 + 9, er + 1), (x0 + 5, er), (x0 + 6, er), (x0 + 3, er - 1), (x0 + 8, er - 1)):
        c.px(q[0], q[1], P['g2'], SKIN_PALE['line'])
    # laderforklade
    ap = rect(g['bx0'] + 1, by + 1, g['bx1'] - 1, FY - 2)
    c.fill(ap, M['leather'], lit=1, sh=1)
    c.px(g['bx0'] + 1, by, P['w2'])
    c.px(g['bx1'] - 1, by, P['w2'])
    c.px(10, by + 3, P['g2'])


@spec('bertil', h=23, lh=5, bw=10, skin=SKIN_TAN, top=M['navy'], legs=(P['f0'], P['n3'], P['n2']), shoe=P['w3'], blush=False, mouth=False)
def _bertil(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    # skagg
    beard = spans(er + 1, [(x0, x0 + 11), (x0, x0 + 11), (x0, x0 + 11), (x0 + 1, x0 + 10), (x0 + 1, x0 + 10), (x0 + 2, x0 + 9), (x0 + 3, x0 + 8)])
    c.fill(beard, M['greyd'], lit=1, sh=1)
    c.paint({(x0 + 3, er + 3), (x0 + 5, er + 4), (x0 + 4, er + 6)}, P['f4'])
    c.paint({(x0 + 5, er + 1), (x0 + 6, er + 1)}, hx('e09272'), SKIN_TAN['line'])
    c.paint({(x0 + 8, er + 3), (x0 + 9, er + 3)}, P['w3'])
    c.paint({(x0 + 10, er + 2), (x0 + 10, er + 3)}, P['w2'])
    # sydvast
    hat = spans(y0 - 2, [(x0 + 3, x0 + 8), (x0 + 1, x0 + 10), (x0, x0 + 11), (x0 - 2, x0 + 13), [(x0 - 3, x0 - 1), (x0 + 12, x0 + 14)]])
    c.fill(hat, M['yellow'], lit=1, sh=1)
    c.paint({(x0 + 2, y0 - 1), (x0 + 3, y0 - 2)}, P['g0'])
    for x in range(g['bx0'], g['bx1'] + 1, 2):
        c.px(x, by + 5, P['b1'])


@spec('corvin', h=21, lh=6, bw=6, hw=10, skin=SKIN_PALE, top=M['plum'], legs=(P['n3'], P['n2'], P['n1']), shoe=P['n1'], hair=M['black'], hairrows=2, blush=False)
def _corvin(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    hat = rect(x0 + 1, y0 - 5, x0 + 8, y0)
    c.fill(hat, M['black'], lit=1, sh=1)
    c.paint(rect(x0 + 1, y0 - 1, x0 + 8, y0 - 1), M['plum'][0])
    c.paint(rect(x0 - 1, y0 + 1, x0 + 10, y0 + 1), P['n2'])
    c.px(x0 + 2, y0 - 4, P['f0'])
    c.px(x0 + 2, y0 - 3, P['f0'])
    # monokel + mustasch
    c.px(x0 + 7, er - 1, P['g2'], SKIN_PALE['line'])
    c.px(x0 + 8, er + 2, P['g2'], SKIN_PALE['line'])
    c.paint({(x0 + 3, er + 3), (x0 + 6, er + 3), (x0 + 2, er + 2), (x0 + 7, er + 2)}, P['n1'], SKIN_PALE['line'])
    c.px(10 - 1, by, P['wh'])
    c.px(10, by, P['wh'])
    c.px(10, by + 1, P['r2'])
    # rockskort
    c.paint(rect(g['bx0'], g['hip'], g['bx0'] + 1, g['hip'] + 1) | rect(g['bx1'] - 1, g['hip'], g['bx1'], g['hip'] + 1), M['plum'][2])
    # kapp
    cx_ = g['bx0'] - 3
    c.paint(line(cx_, by + 5, cx_, FY), P['f0'])
    c.px(cx_, by + 4, P['g2'])
    c.px(cx_ + 1, by + 6, P['wh'])
    c.px(g['bx1'] + 1, by + 6, P['wh'])


@spec('dolly', h=19, lh=4, bw=10, skin=SKIN_ROSY, top=M['redc'], skirt=M['redc'], shoe=P['w3'], hair=M['blonde'], hairrows=2)
def _dolly(c, g):
    x0, y0, by = g['x0'], g['hy0'], g['by0']
    for (x, y) in ((x0 - 1, y0 + 3), (x0 - 1, y0 + 5), (x0 + 12, y0 + 3), (x0 + 12, y0 + 5)):
        c.fill(rect(x, y, x + 0, y + 1), M['blonde'], lit=1, sh=0)
    c.paint({(x0, y0 + 2), (x0, y0 + 4), (x0 + 11, y0 + 2), (x0 + 11, y0 + 4)}, P['g2'])
    hat = spans(y0 - 5, [(x0 + 2, x0 + 9), (x0, x0 + 11), (x0, x0 + 11), (x0 + 1, x0 + 10), (x0 + 1, x0 + 10), (x0 + 1, x0 + 10)])
    c.fill(hat, M['white'], lit=1, sh=1)
    c.paint({(x0 + 4, y0 - 4), (x0 + 4, y0 - 3), (x0 + 8, y0 - 4), (x0 + 8, y0 - 3)}, P['f3'])
    ap = rect(g['bx0'] + 2, by + 1, g['bx1'] - 2, FY - 2)
    c.fill(ap, M['linen'], lit=1, sh=1)
    c.px(g['bx0'] + 2, by, P['wh'])
    c.px(g['bx1'] - 2, by, P['wh'])
    c.px(g['bx0'] + 3, by + 3, P['p0'])


@spec('edmund', h=24, lh=6, bw=6, hw=10, hh=10, skin=SKIN_TAN, top=M['navy'], legs=(P['n3'], P['n2'], P['n1']), shoe=P['w4'], hair=M['white'], hairrows=2, blush=False)
def _edmund(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    c.fill(spans(y0 - 2, [(x0 + 4, x0 + 10), (x0 + 2, x0 + 11)]), M['white'], lit=1, sh=1)
    c.px(x0 + 11, y0 - 2, P['wh'])
    c.px(x0 + 11, y0, P['wh'])
    for i, x in enumerate(range(g['bx0'] - 1, g['bx1'] + 2)):
        c.px(x, by, P['r2'] if i % 2 == 0 else P['p0'])
        c.px(x, by + 1, P['r2'] if i % 2 == 0 else P['p0'])
    for i, y in enumerate(range(by + 2, by + 8)):
        c.px(g['bx0'], y, P['r2'] if i % 2 == 0 else P['p0'])
        c.px(g['bx0'] + 1, y, P['r2'] if i % 2 == 0 else P['p0'])
    c.px(g['bx1'], by + 4, P['g2'])
    c.paint({(x0 + 2, er + 3), (x0 + 1, er + 3)}, P['w3'], SKIN_TAN['line'])
    c.paint({(x0, er + 2), (x0, er + 3)}, P['w2'])
    c.paint(rect(g['bx0'], g['hip'], g['bx1'], g['hip'] + 1), P['b3'])


@spec('fenna', h=21, lh=5, bw=8, skin=SKIN_PALE, top=M['green'], skirt=(P['w1'], P['w2'], P['w3']), shoe=P['w4'], hair=M['red'], hand=P['p1'])
def _fenna(c, g):
    x0, y0, by = g['x0'], g['hy0'], g['by0']
    for i in range(6):
        c.px(g['bx0'], by + i, M['red'][1] if i % 2 == 0 else M['red'][2])
        c.px(g['bx0'] - 1 + (1 if i < 1 else 0), by + i, M['red'][0] if i % 2 == 0 else M['red'][1])
    c.px(g['bx0'], by + 5, P['t1'])
    c.paint({(10, by), (10, by + 1), (9, by)}, P['p0'])
    hat = spans(y0 - 2, [(x0 + 3, x0 + 8), (x0 + 2, x0 + 9), (x0 + 2, x0 + 9), (x0 - 3, x0 + 14), (x0 - 2, x0 + 13)])
    c.fill(hat, M['straw'], lit=1, sh=1)
    c.paint(spans(y0, [(x0 + 2, x0 + 9)]), P['t2'])
    c.paint({(x0 + 2, y0 - 1), (x0 + 1, y0), (x0 + 3, y0)}, P['r1'])
    c.px(x0 + 2, y0, P['g2'])
    # lavendel i handen
    hx_ = g['bx1'] + 1
    c.paint(line(hx_ + 1, by + 4, hx_ + 1, by + 1), P['gr0'])
    c.paint({(hx_ + 1, by), (hx_ + 1, by - 1), (hx_ + 2, by)}, P['l0'])


@spec('gus', h=24, lh=7, bw=6, hw=10, hh=10, skin=SKIN_PALE, top=M['dgrey'], sleeve=M['parch'], legs=(P['p3'], P['p4'], P['w4']), shoe=P['n2'], hair=M['brown'])
def _gus(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    cap = spans(y0 - 1, [(x0 + 2, x0 + 8), (x0, x0 + 9), (x0 - 1, x0 + 9)])
    c.fill(cap, M['dgrey'], lit=1, sh=1)
    c.paint(spans(y0 + 2, [(x0 - 2, x0 + 5)]), P['n2'])
    soot = mix(SKIN_PALE['deep'], P['n3'], 0.55)
    c.px(x0 + 7, er + 2, soot, SKIN_PALE['line'])
    c.px(x0 + 2, er + 3, soot, SKIN_PALE['line'])
    c.paint({(9, by), (10, by)}, P['r2'])
    c.px(10, by + 1, P['r2'])
    # tandstang
    px_ = g['bx1'] + 3
    c.paint(line(px_, 4 + g['o'], px_, FY), P['w1'])
    c.paint({(px_, 3 + g['o'])}, P['g3'])
    c.paint({(px_, 2 + g['o']), (px_, 1 + g['o'])}, P['g1'])
    c.px(px_, 2 + g['o'], P['r1'])


@spec('hattie', h=20, lh=4, bw=10, skin=SKIN_PALE, top=M['teal'], skirt=M['teal'], shoe=P['w3'], hair=M['greyd'])
def _hattie(c, g):
    x0, y0, by = g['x0'], g['hy0'], g['by0']
    c.fill(rect(x0 + 6, y0 - 2, x0 + 9, y0 - 1), M['greyd'], lit=1, sh=1)
    c.paint({(x0 + 10, y0 - 2), (x0 + 11, y0 - 3), (x0 + 12, y0 - 4)}, P['wh'])
    c.px(x0 + 12, y0 - 3, P['f3'])
    ap = rect(g['bx0'] + 2, by + 1, g['bx1'] - 2, FY - 2)
    c.fill(ap, M['cream'], lit=1, sh=1)
    c.px(g['bx0'] + 2, by, P['p0'])
    c.px(g['bx1'] - 2, by, P['p0'])
    c.px(10, by + 2, P['g2'])
    c.px(10, by + 3, P['g2'])


@spec('ivo', h=21, lh=5, bw=8, skin=SKIN_ROSY, top=M['blue'], legs=(P['b2'], P['b3'], P['n2']), shoe=P['n1'], hair=M['brown'], mouth=False)
def _ivo(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    cap = spans(y0 - 2, [(x0 + 2, x0 + 9), (x0 + 1, x0 + 10), (x0 + 1, x0 + 10), (x0 + 1, x0 + 10)])
    c.fill(cap, M['blue'], lit=1, sh=1)
    c.paint(spans(y0 + 1, [(x0 + 1, x0 + 10)]), P['r2'])
    c.paint(spans(y0 + 2, [(x0 + 1, x0 + 12)]), P['n2'])
    c.px(x0 + 5, y0 - 1, P['g2'])
    c.paint(spans(er + 3, [(x0 + 3, x0 + 8)]), M['brown'][1], SKIN_ROSY['line'])
    c.paint({(x0 + 2, er + 4), (x0 + 9, er + 4)}, M['brown'][1], SKIN_ROSY['line'])
    c.paint(line(g['bx0'], by, g['bx1'], by + 5), P['w1'])
    bag = rect(g['bx1'], by + 4, g['bx1'] + 4, by + 8)
    c.fill(bag, M['leather'], lit=1, sh=1)
    c.px(g['bx1'] + 2, by + 6, P['g2'])
    c.paint({(g['bx1'] + 1, by + 3), (g['bx1'] + 2, by + 3), (g['bx1'] + 3, by + 3)}, P['wh'])
    c.px(10, by + 2, P['g2'])


@spec('juno', h=17, lh=3, bw=6, skin=SKIN_PALE, top=M['stone'], legs=(P['p3'], P['p4'], P['w4']), shoe=P['w4'], hair=M['black'])
def _juno(c, g):
    x0, y0, by = g['x0'], g['hy0'], g['by0']
    c.paint({(x0 - 1, y0 + 3), (x0 - 1, y0 + 5), (x0 + 12, y0 + 3), (x0 + 12, y0 + 4)}, P['n2'])
    cap = spans(y0 - 3, [(x0 + 3, x0 + 9), (x0 + 1, x0 + 11), (x0, x0 + 12), (x0 - 1, x0 + 13), (x0 - 1, x0 + 13)])
    c.fill(cap, M['tweed'], lit=1, sh=1)
    c.paint({(x0 + 3, y0 - 1), (x0 + 7, y0 - 1), (x0 + 11, y0 - 1), (x0 + 5, y0 - 2)}, P['p4'])
    c.paint(spans(y0 + 2, [(x0 - 3, x0 + 6)]), P['p4'])
    c.paint(rect(g['bx0'] - 1, by, g['bx1'] + 1, by), P['g2'])
    c.px(g['bx0'] + 1, by + 2, P['r2'])
    c.px(g['bx1'], by + 3, P['t1'])
    c.px(10, g['er'] + 3, P['wh'], SKIN_PALE['line'])
    # tidningar under armen
    c.fill(rect(g['bx0'] - 4, by + 1, g['bx0'] - 2, by + 4), M['white'], lit=1, sh=1)
    c.paint({(g['bx0'] - 3, by + 2), (g['bx0'] - 3, by + 4)}, P['f2'])


@spec('mayor', h=18, lh=4, bw=8, skin=SKIN_ROSY, top=M['lila'], skirt=M['lila'], shoe=P['l2'], hair=M['silver'], hand=P['wh'], hairrows=2)
def _mayor(c, g):
    x0, y0, by = g['x0'], g['hy0'], g['by0']
    c.paint({(x0 - 1, y0 + 4), (x0 - 1, y0 + 5), (x0 + 12, y0 + 4), (x0 + 12, y0 + 5)}, P['f4'])
    hat = spans(y0 - 3, [(x0 + 3, x0 + 8), (x0 + 2, x0 + 9), (x0 + 2, x0 + 9), (x0 - 3, x0 + 14), (x0 - 3, x0 + 14), (x0 - 2, x0 + 13)])
    c.fill(hat, M['lila'], lit=1, sh=1)
    c.paint(spans(y0 - 1, [(x0 + 2, x0 + 9)]), P['g2'])
    c.paint({(x0 + 9, y0 - 4), (x0 + 10, y0 - 5), (x0 + 11, y0 - 6), (x0 + 12, y0 - 6), (x0 + 13, y0 - 5), (x0 + 10, y0 - 4)}, P['t1'])
    c.paint({(x0 + 4, y0 - 4), (x0 + 3, y0 - 5), (x0 + 2, y0 - 6), (x0 + 1, y0 - 6), (x0 + 5, y0 - 4)}, P['wh'])
    c.paint({(x0 + 7, y0 - 4), (x0 + 7, y0 - 5), (x0 + 7, y0 - 6)}, P['g2'])
    # kedja + parlor
    c.paint({(g['bx0'] + 1, by), (g['bx0'] + 3, by), (g['bx1'] - 3, by), (g['bx1'] - 1, by)}, P['wh'])
    c.paint({(g['bx0'], by + 1), (g['bx0'] + 1, by + 2), (g['bx0'] + 2, by + 3), (g['bx1'], by + 1), (g['bx1'] - 1, by + 2), (g['bx1'] - 2, by + 3)}, P['g2'])
    c.paint({(g['bx0'] + 3, by + 4), (g['bx0'] + 4, by + 4)}, P['g0'])


@spec('rook', h=22, lh=5, bw=10, skin=SKIN_PALE, top=M['navy'], legs=(P['b3'], P['n2'], P['n1']), shoe=P['n1'], hair=M['black'], hairrows=1, blush=False, mouth=False)
def _rook(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    hat = spans(y0 - 4, [(x0 + 5, x0 + 6), (x0 + 3, x0 + 8), (x0 + 1, x0 + 10), (x0 + 1, x0 + 10), (x0 + 1, x0 + 10), (x0, x0 + 11), (x0 - 1, x0 + 12)])
    c.fill(hat, M['navy'], lit=1, sh=1)
    c.paint({(x0 + 5, y0 - 4), (x0 + 6, y0 - 4)}, P['g2'])
    c.paint({(x0 + 5, y0 - 1), (x0 + 6, y0 - 1), (x0 + 5, y0), (x0 + 6, y0)}, P['g2'])
    c.px(x0 + 5, y0 - 1, P['g0'])
    c.paint(spans(er + 3, [(x0 + 3, x0 + 8)]), P['n1'], SKIN_PALE['line'])
    c.paint({(x0 + 2, er + 4), (x0 + 9, er + 4), (x0 + 3, er + 4), (x0 + 8, er + 4)}, P['n1'], SKIN_PALE['line'])
    for y in (by + 1, by + 3, by + 5):
        c.px(10, y, P['g2'])
    c.paint(rect(g['bx0'], g['by1'] - 1, g['bx1'], g['by1'] - 1), P['n1'])
    c.px(10, g['by1'] - 1, P['g2'])


@spec('sable', h=23, lh=5, bw=6, hw=10, hh=10, skin=SKIN_DARK, top=M['wine'], skirt=(P['t2'], P['t3'], P['n2']), shoe=P['n1'], hair=M['black'], hairrows=3)
def _sable(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    puff = spans(y0 - 2, [(x0 + 2, x0 + 7), (x0, x0 + 9), (x0 - 1, x0 + 10), (x0 - 1, x0 + 10)])
    c.fill(puff, M['black'], lit=1, sh=1)
    c.paint({(x0 + 6, y0 + 2), (x0 + 7, y0), (x0 + 7, y0 - 1), (x0 + 6, y0 + 1)}, P['wh'])
    for q in ((x0 + 2, er + 1), (x0 + 4, er + 1), (x0 + 5, er + 1), (x0 + 7, er + 1)):
        c.px(q[0], q[1], P['g2'], SKIN_DARK['line'])
    c.px(x0 + 3, er, P['wh'], SKIN_DARK['line'])
    c.px(x0 + 6, er, P['wh'], SKIN_DARK['line'])
    # sjal
    c.paint(rect(g['bx0'] - 1, by, g['bx1'] + 1, by + 1), M['wine'][1])
    c.paint({(g['bx0'], by + 2), (g['bx0'] + 1, by + 3), (g['bx1'], by + 2), (g['bx1'] - 1, by + 3), (10, by + 4), (9, by + 4)}, P['g2'])
    c.paint({(9, by), (10, by)}, P['t2'])


@spec('marlow', h=21, lh=5, bw=10, skin=SKIN_TAN, top=M['navy'], legs=(P['n3'], P['n2'], P['n1']), shoe=P['n1'], blush=False, mouth=False)
def _marlow(c, g):
    x0, y0, by, er = g['x0'], g['hy0'], g['by0'], g['er']
    beard = spans(er + 2, [[(x0, x0 + 1), (x0 + 10, x0 + 11)], (x0, x0 + 11), (x0 + 1, x0 + 10), (x0 + 2, x0 + 9)])
    c.fill(beard, M['white'], lit=1, sh=1)
    c.paint({(x0 + 5, er + 3), (x0 + 6, er + 3)}, hx('7a3a34'))
    c.px(x0 + 8, er + 1, P['n1'], SKIN_TAN['line'])
    c.px(x0 + 8, er, SKIN_TAN['base'], SKIN_TAN['line'])
    c.px(x0 + 9, er + 1, P['n1'], SKIN_TAN['line'])
    top = spans(y0 - 2, [(x0 + 1, x0 + 10), (x0 - 1, x0 + 12), (x0, x0 + 11)])
    c.fill(top, M['white'], lit=1, sh=1)
    c.paint(spans(y0 + 1, [(x0, x0 + 11)]), P['n2'])
    c.paint(spans(y0 + 2, [(x0 + 1, x0 + 10)]), P['n1'])
    c.paint({(x0 + 5, y0 + 1), (x0 + 6, y0 + 1)}, P['g2'])
    for y in (by + 2, by + 4):
        c.px(g['bx0'] + 3, y, P['g2'])
        c.px(g['bx1'] - 3, y, P['g2'])
    c.paint({(9, by), (10, by)}, P['p0'])
    c.paint(rect(g['bx0'], g['hip'], g['bx1'], g['hip'] + 1), P['b3'])
    # pipa
    c.paint({(x0 + 2, er + 3), (x0 + 1, er + 3)}, P['n1'])
    c.paint({(x0, er + 2), (x0, er + 3)}, P['n2'])


@spec('nell', h=21, lh=5, bw=10, skin=SKIN_TAN, top=M['cream'], sleeve=(SKIN_TAN['hi'], SKIN_TAN['base'], SKIN_TAN['sh']), skirt=M['wine'], shoe=P['w4'], hair=M['brown'], hairrows=2)
def _nell(c, g):
    x0, y0, by = g['x0'], g['hy0'], g['by0']
    for (x, y) in ((x0 - 1, y0 + 3), (x0 - 1, y0 + 5), (x0 + 12, y0 + 3), (x0 + 12, y0 + 5), (x0 - 1, y0 + 7), (x0 + 12, y0 + 7)):
        c.fill(rect(x, y, x, y + 1), M['brown'], lit=1, sh=0)
    sc = spans(y0 - 1, [(x0 + 2, x0 + 9), (x0, x0 + 11), (x0, x0 + 11)])
    c.fill(sc, M['redc'], lit=1, sh=1)
    c.paint({(x0 + 3, y0), (x0 + 7, y0), (x0 + 5, y0 + 1), (x0 + 9, y0 + 1), (x0 + 1, y0 + 1)}, P['wh'])
    c.paint({(x0 + 4, y0 - 2), (x0 + 7, y0 - 2), (x0 + 3, y0 - 3), (x0 + 8, y0 - 3), (x0 + 5, y0 - 2), (x0 + 6, y0 - 2)}, P['r2'])
    ap = rect(g['bx0'] + 2, by + 1, g['bx1'] - 2, FY - 2)
    c.fill(ap, M['green'], lit=1, sh=1)
    c.px(g['bx0'] + 2, by, P['gr1'])
    c.px(g['bx1'] - 2, by, P['gr1'])
    # apple
    ax = g['bx1'] + 2
    c.fill(rect(ax, by + 3, ax + 1, by + 4), (P['r1'], P['r2'], P['r3']), lit=1, sh=1)
    c.px(ax + 1, by + 2, P['gr0'])


@spec('percy', h=23, lh=7, bw=6, hw=10, skin=SKIN_PALE, top=M['teal'], sleeve=M['linen'], legs=(P['n3'], P['n2'], P['n1']), shoe=P['w3'], hair=M['red'])
def _percy(c, g):
    x0, y0, by = g['x0'], g['hy0'], g['by0']
    for x in range(g['bx0'], g['bx1'] + 1):
        for y in range(by, g['by1'] + 1):
            c.px(x, y, P['t2'] if (x - g['bx0']) % 2 == 0 else P['p0'])
    c.paint({(9, by), (10, by)}, P['r2'])
    hat = spans(y0 - 3, [(x0 + 2, x0 + 7), (x0 + 2, x0 + 7), (x0 + 2, x0 + 7), (x0 - 2, x0 + 11)])
    c.fill(hat, M['straw'], lit=1, sh=1)
    c.paint(spans(y0 - 1, [(x0 + 2, x0 + 7)]), P['r2'])
    c.paint({(x0 + 4, y0 - 1), (x0 + 5, y0 - 1)}, P['b3'])
    c.paint(line(g['bx1'], by, g['bx0'], by + 5), P['w1'])
    # dragspel vid hoften
    acc = rect(g['bx0'] - 4, by + 3, g['bx0'] - 1, by + 7)
    c.fill(acc, M['wine'], lit=1, sh=1)
    c.paint(rect(g['bx0'] - 3, by + 4, g['bx0'] - 3, by + 7), P['p0'])
    c.paint(rect(g['bx0'] - 1, by + 4, g['bx0'] - 1, by + 7), P['p0'])
    c.paint(rect(g['bx0'] - 4, by + 3, g['bx0'] - 1, by + 3), P['g2'])


def mini(name):
    sp = SPEC[name]
    im = Image.new('RGBA', (40, 28), (0, 0, 0, 0))
    for o in (0, 1):
        c, g = base(sp, o)
        sp['extra'](c, g)
        im.paste(c.image(), (o * 20, 0))
    return im


def mini_blot():
    im = Image.new('RGBA', (40, 16), (0, 0, 0, 0))
    K = (P['n3'], P['n2'], P['n1'])
    for fr in (0, 1):
        c = Cv(20, 16)
        tail = pts('13,13 14,13 15,12 16,11 16,10 16,9 15,8') if fr == 0 else pts('13,13 14,13 15,13 16,12 17,11 17,10 17,9')
        c.paint(tail, P['n2'], INK)
        c.paint({max(tail, key=lambda q: -q[1])}, P['n3'], INK)
        body = ell(8.5, 11, 4.6, 3.9) | rect(5, 11, 12, 14)
        c.fill(body, K, lit=1, sh=1, ol=INK)
        head_ = ell(8.5, 5.5, 4.6, 3.4) | pts('4,1 5,1 4,2 5,2 6,2 12,1 13,1 11,2 12,2 13,2 4,3 13,3')
        c.fill(head_, K, lit=1, sh=1, ol=INK)
        c.paint(pts('5,2 12,2'), P['r3'], INK)
        c.paint(pts('6,5 11,5'), P['g1'], INK)
        c.paint(pts('6,6 11,6'), P['g2'], INK)
        c.paint(pts('8,7 9,7'), P['r0'], INK)
        c.paint(pts('3,7 14,7'), P['f1'], INK)
        # vit tass + halsband
        c.paint(pts('6,9 7,9 8,9 9,9 10,9 11,9'), P['t1'], INK)
        c.px(8, 10, P['g2'], INK)
        c.paint(pts('10,13 11,13 10,14 11,14'), P['wh'])
        c.paint(pts('6,14 7,14'), P['n3'], INK)
        im.paste(c.image(), (fr * 20, 0))
    return im


EMOTES = ["exclaim", "question", "sweat", "idea", "heart", "note", "dots", "anger"]
EM = {
    'exclaim': (["..........", "....rR....", "...rRRd...", "...rRRd...", "...rRRd...", "....Rd....", "....Rd....", "..........", "....rR....", "....Rd...."],
                dict(r=P['g1'], R=P['g2'], d=P['g3'])),
    'question': (["..........", "...bBBb...", "..bB..Bd..", "..bd..Bd..", ".....Bd...", "....Bd....", "....Bd....", "..........", "....bB....", "....Bd...."],
                 dict(b=P['b0'], B=P['b1'], d=P['b2'])),
    'sweat': (["..........", "....b.....", "....bb....", "...bBb....", "...bBBb...", "..bWBBb...", "..bWBBd...", "..bBBBd...", "...bdd....", ".........."],
              dict(b=P['b0'], B=P['b1'], d=P['b2'], W=P['wh'])),
    'idea': (["...yyyy...", "..yWYYyg..", ".yWYYYYyg.", ".yYYYYYyg.", ".yYYYYYyg.", "..yYYYyg..", "...yYyg...", "...ffff...", "...fddf...", "....dd...."],
             dict(y=P['g1'], Y=P['g0'], g=P['g2'], W=P['wh'], f=P['f3'], d=P['f1'])),
    'heart': (["..........", "..rr..rr..", ".rWRrrRRd.", ".rRRRRRRd.", ".rRRRRRRd.", "..rRRRRd..", "...rRRd...", "....rd....", "..........", ".........."],
              dict(r=P['r1'], R=P['r2'], d=P['r3'], W=P['r0'])),
    'note': (["..........", "....tttt..", "....tTTTt.", "....t..Td.", "....t..Td.", "....t..Td.", "..ttt.tTd.", ".tTTd.tdd.", ".tTdd.....", "..dd......"],
             dict(t=P['t0'], T=P['t1'], d=P['t2'])),
    'dots': (["..........", "..........", "..........", "..........", ".ww.ww.ww.", ".wd.wd.wd.", "..........", "..........", "..........", ".........."],
             dict(w=P['wh'], d=P['f3'])),
    'anger': (["..........", "..rr..rr..", "..rR..Rd..", ".rrR..Rrr.", ".RRd..dRd.", "..........", ".rrR..Rrr.", ".RRR..RRd.", "..rd..rd..", "..dd..dd.."],
              dict(r=P['r1'], R=P['r2'], d=P['r3'])),
}


def emotes():
    im = Image.new('RGBA', (12 * len(EMOTES), 12), (0, 0, 0, 0))
    for i, n in enumerate(EMOTES):
        c = Cv(12, 12)
        rows, leg = EM[n]
        c.stamp(1, 1, rows, leg)
        im.paste(c.image(), (i * 12, 0))
    return im
