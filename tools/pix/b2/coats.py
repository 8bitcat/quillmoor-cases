# -*- coding: utf-8 -*-
"""Portierns rockar (kosmetika). Samma teckning som you.png / mini_you.png: generatorn kors om med en annan
rockpalett, och efterat aterstalls varje pixel som inte horde till rocken eller kepsbandet i originalet."""
import os
from PIL import Image
from eng import *
from face import *
import minis

ORDER = ['wine', 'navy', 'plum', 'amber', 'teal', 'ivory', 'scarlet', 'midnight']

GREEN = dict(ramp=M['green'], collar=(P['gr0'], M['green'][1]), band=(P['gr1'], P['t3']), btn=(P['g2'], P['g3']))
COATS = dict(
    wine=dict(ramp=(hx('a8404a'), hx('7d2a35'), hx('521c2a')), collar=(hx('c65a5c'), hx('7d2a35')),
              band=(hx('a8404a'), hx('521c2a')), btn=(P['g2'], P['g3'])),
    navy=dict(ramp=(P['b2'], P['b3'], hx('1c2b57')), collar=(P['b1'], P['b3']),
              band=(P['b2'], hx('1c2b57')), btn=(P['g2'], P['g3'])),
    plum=dict(ramp=(hx('a85a9a'), hx('7a3a70'), hx('4f2350')), collar=(hx('c77fb8'), hx('7a3a70')),
              band=(hx('a85a9a'), hx('4f2350')), btn=(P['g2'], P['g3'])),
    amber=dict(ramp=(hx('f0c060'), hx('d59a2a'), hx('9c6a18')), collar=(P['g0'], hx('d59a2a')),
               band=(hx('f0c060'), hx('9c6a18')), btn=(P['w2'], P['w3']), mbtn=P['w3']),
    teal=dict(ramp=(P['t1'], P['t2'], P['t3']), collar=(P['t0'], P['t2']),
              band=(P['t1'], hx('14403f')), btn=(P['g0'], P['g2']), mbtn=P['g1'], extra_btn=True),
    ivory=dict(ramp=(P['wh'], P['p0'], P['p1']), collar=(P['w2'], P['w3']),
               band=(P['p0'], P['p2']), btn=(P['g2'], P['g3'])),
    scarlet=dict(ramp=(hx('f0553a'), hx('d03226'), hx('961f28')), collar=(hx('ff8a5c'), hx('d03226')),
                 band=(hx('f0553a'), hx('961f28')), btn=(P['g1'], P['g3']), seam=P['g2'], trim=P['g2']),
    midnight=dict(ramp=(P['n3'], P['n2'], P['n1']), collar=(P['f0'], P['n2']),
                  band=(P['f0'], P['n1']), btn=(P['wh'], P['f3']), mbtn=P['f4']),
)


def you(ex, K=GREEN):
    """kopia av chars1.you med rockens farger som parametrar (K=GREEN ger exakt originalet)"""
    c = Cv()
    S = SKIN_PALE
    HR = (P['w0'], P['w1'], P['w2'])
    GN = M['green']
    CT = K['ramp']
    cx = 24
    hm = head(cx, 12, 22, 23, chinw=9, n=2.5)
    c.fill(spans(16, [(11, 36)] * 6 + [(12, 35)] * 3 + [(13, 34)] * 2), HR, lit=1, sh=1)
    body = bust(cx, 16, 37, drop=5, neck=6)
    c.fill(body, CT, lit=1, sh=2)
    c.paint(pts('10,42 9,44 9,46 39,43 39,45'), CT[2])
    col = spans(36, [[(16, 19), (29, 32)], [(15, 20), (28, 33)], [(15, 21), (27, 33)], [(16, 22), (26, 32)], [(18, 22), (26, 30)]])
    c.fill(col, (K['collar'][0], K['collar'][0], K['collar'][1]), lit=0, sh=1)
    if K.get('trim'):
        c.paint(edge(col, 'd'), K['trim'])
    c.paint(pts('22,41 22,42 23,43 26,41 26,42 25,43'), CT[2])
    c.paint(spans(38, [(22, 26), (22, 26), (23, 25), (23, 25), (24, 24)]), P['wh'])
    c.paint(pts('24,40 24,41 24,42'), P['r2'])
    for (x, y) in ((21, 45), (27, 45)):
        c.px(x, y, K['btn'][0])
        c.px(x, y + 1, K['btn'][1])
    if K.get('extra_btn'):
        for (x, y) in ((21, 43), (27, 43)):
            c.px(x, y, K['btn'][0])
    c.paint(line(24, 43, 24, 47), K.get('seam') or CT[2])
    neck(c, S, 21, 27, 33, 38)
    draw_head(c, hm, S)
    ear(c, 11, 22, S)
    ear(c, 35, 23, S, 'r')
    f = dict(skin=S, fx=25, ey=22, iris=P['w2'], brow=P['w2'], nose='button', eyes='big', lip=hx('a3483f'),
             mouths=dict(neutral='smile', talk='talk'), browo=dict(neutral=(0, -1), blink=(0, -1)), sweat=(36, 15), my=30)
    face(c, f, ex)
    c.paint(pts('17,28 18,28'), S['hi'], S['line'])
    fr = spans(14, [(13, 34), (12, 35), [(12, 20), (24, 27), (31, 35)], [(11, 17), (25, 26), (33, 35)], [(11, 15), (34, 36)], [(11, 14), (35, 36)],
                    [(11, 13), (35, 36)], [(12, 13)], [(12, 12)]])
    c.fill(fr, HR, lit=1, sh=1)
    c.cast(fr, hm, S['sh'], dy=1)
    c.paint(pts('13,16 14,15 15,15 12,18 12,19 18,15 25,15'), hx('e0b077'))
    crown = ell(23.5, 9.5, 13, 6.5) & rect(0, 0, 47, 13)
    c.fill(crown, GN, lit=2, sh=2)
    c.paint(pts('13,7 14,6 15,5 16,5 17,4 18,4 20,4 12,9'), hx('86bd6a'))
    c.paint(line(24, 3, 24, 5) | pts('23,3 25,3'), GN[2])
    band = spans(12, [(11, 36), (11, 36)])
    c.paint(band, K['band'][1])
    c.paint(spans(12, [(11, 30)]), K['band'][0])
    peak = spans(13, [(17, 38), (19, 40), (22, 40), (27, 39)])
    c.fill(peak, (P['t3'], P['t3'], P['n2']), lit=0, sh=1)
    c.paint(spans(13, [(18, 36)]), P['t2'])
    c.cast(peak, hm, S['sh'], dy=2)
    c.paint(pts('25,9 26,8 27,7 24,10'), P['g2'])
    c.paint(pts('27,8 28,7 28,6'), P['g0'])
    lens = ell(39.5, 35.5, 4.6, 4.6)
    c.paint(lens, P['g2'])
    c.paint(edge(lens, 'rd'), P['g3'])
    c.paint(edge(lens, 'lu'), P['g1'])
    inner = ell(39.5, 35.5, 3.2, 3.2)
    c.paint(inner, P['b0'])
    c.paint(pts('38,33 37,34 38,34'), P['wh'])
    c.paint(pts('41,37 42,36 41,38 40,38'), P['b1'])
    c.paint(line(37, 40, 35, 44) | line(38, 40, 36, 44), P['w2'])
    c.paint(line(37, 40, 35, 44), P['w1'])
    hand = spans(42, [(33, 37), (32, 38), (32, 38), (32, 38), (33, 37), (33, 36)])
    c.fill(hand, (S['hi'], S['base'], S['sh']), lit=1, sh=1, ol=S['line'])
    c.paint(pts('33,44 34,44 35,44 36,44 33,46 34,46 35,46'), S['sh'], S['line'])
    return c


def strip(K):
    im = Image.new('RGBA', (288, 48), (0, 0, 0, 0))
    for i, ex in enumerate(EXPR):
        im.paste(you(ex, K).image(), (i * 48, 0))
    return im


def mini_you(K):
    sp = dict(minis.SPEC['you'])
    sp['top'] = K['ramp']
    im = Image.new('RGBA', (40, 28), (0, 0, 0, 0))
    for o in (0, 1):
        c, g = minis.base(sp, o)
        x0, y0 = g['x0'], g['hy0']
        cap = spans(y0 - 1, [(x0 + 2, x0 + 9), (x0, x0 + 11), (x0, x0 + 11)])
        c.fill(cap, M['green'], lit=1, sh=1)
        c.paint(spans(y0 + 2, [(x0 + 3, x0 + 13)]), K.get('mband') or K['band'][1])
        c.px(x0 + 6, y0, P['g2'])
        by = g['by0']
        c.px(10, by, P['wh'])
        c.px(10, by + 1, P['r2'])
        c.paint(pts('%d,%d %d,%d' % (9, by + 3, 11, by + 3)), K.get('mbtn') or K['btn'][0])
        hx_, hy_ = g['bx1'] + 1, by + 4
        c.stamp(hx_ + 1, hy_ - 5, [".gg.", "gbWg", "gbbg", ".gg.", ".w.."], dict(g=P['g2'], b=P['b0'], W=P['wh'], w=P['w2']))
        im.paste(c.image(), (o * 20, 0))
    return im


def coat_colours(K):
    """alla farger som rocken och kepsbandet kan ha i den fardiga bilden (fyllnad + kontur)"""
    cs = set(K['ramp']) | set(K['collar']) | set(K['band']) | set(K['btn'])
    for k in ('seam', 'trim', 'mbtn', 'mband'):
        if K.get(k):
            cs.add(K[k])
    return cs | {dk(x) for x in cs}


def guard(new, orig, name):
    """Bara pixlar som i originalet var rock/kepsband (eller deras kontur) far andras, och i portrattet bara
    nedanfor hakan (rocken) eller pa kepsbandets rader. Allt annat aterstalls till originalet.
    Returnerar antal andrade pixlar."""
    assert new.size == orig.size
    okc = coat_colours(GREEN)
    a, b = new.load(), orig.load()
    fh = orig.height
    n = 0
    for y in range(fh):
        for x in range(orig.width):
            if a[x, y] == b[x, y]:
                continue
            assert a[x, y][3] == b[x, y][3], (name, 'alfa', x, y)
            region = (y >= 35 or 11 <= y <= 14) if fh == 48 else True
            if region and b[x, y][:3] in okc:
                n += 1
            else:
                a[x, y] = b[x, y]
    return n


def verify(new, orig, name):
    """silhuetten ar orord och inget utanfor rockens/bandets farger har andrats"""
    assert new.getchannel('A').tobytes() == orig.getchannel('A').tobytes(), name
    okc = coat_colours(GREEN)
    a, b = new.load(), orig.load()
    for y in range(orig.height):
        for x in range(orig.width):
            if a[x, y] != b[x, y]:
                assert b[x, y][:3] in okc, (name, x, y, b[x, y])


def build(out):
    o_p = Image.open(os.path.join(out, 'you.png')).convert('RGBA')
    o_m = Image.open(os.path.join(out, 'mini_you.png')).convert('RGBA')
    assert strip(GREEN).tobytes() == o_p.tobytes(), 'kopian av you() skiljer sig fran you.png'
    assert mini_you(GREEN).tobytes() == o_m.tobytes(), 'kopian av mini you skiljer sig fran mini_you.png'
    ps, ms = {}, {}
    for n in ORDER:
        K = COATS[n]
        p = strip(K)
        m = mini_you(K)
        np_ = guard(p, o_p, n)
        nm = guard(m, o_m, n)
        verify(p, o_p, n)
        verify(m, o_m, n)
        ps[n], ms[n] = p, m
        print('rock %-8s andrade pixlar: portratt %d, mini %d' % (n, np_, nm))
    return ps, ms
